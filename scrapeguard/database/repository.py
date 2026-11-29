from datetime import datetime, timezone

from sqlalchemy import select, update
from sqlalchemy.dialects.postgresql import insert

from database.connection import SessionLocal
from database.models import Product
from qa.fingerprints import generate_content_hash


def upsert_product(product_data: dict, crawl_run_id: int) -> str:
    now = datetime.now(timezone.utc)

    content_hash = generate_content_hash(product_data)

    values = {
        **product_data,
        "content_hash": content_hash,
        "last_seen_run_id": crawl_run_id,
        "created_at": now,
        "updated_at": now,
        "last_scraped_at": now,
    }

    with SessionLocal.begin() as session:

        existing = session.scalar(
            select(Product).where(Product.product_url == product_data["product_url"])
        )

        if existing is None:
            statement = insert(Product).values(**values)

            statement = statement.on_conflict_do_nothing(
                index_elements=[Product.product_url]
            )

            result = session.execute(statement)

            if result.rowcount == 1:
                return "inserted"

            # Handles a concurrent insert of the same URL.
            existing = session.scalar(
                select(Product).where(
                    Product.product_url == product_data["product_url"]
                )
            )

            if existing is None:
                raise RuntimeError("Product insert conflict could not be resolved.")

        if existing.content_hash == content_hash:
            session.execute(
                update(Product)
                .where(Product.id == existing.id)
                .values(
                    last_seen_run_id=crawl_run_id,
                    last_scraped_at=now,
                )
            )

            return "unchanged"

        statement = insert(Product).values(**values)

        statement = statement.on_conflict_do_update(
            index_elements=[Product.product_url],
            set_={
                "title": statement.excluded.title,
                "price": statement.excluded.price,
                "rating": statement.excluded.rating,
                "availability": statement.excluded.availability,
                "category": statement.excluded.category,
                "content_hash": statement.excluded.content_hash,
                "last_seen_run_id": statement.excluded.last_seen_run_id,
                "updated_at": statement.excluded.updated_at,
                "last_scraped_at": statement.excluded.last_scraped_at,
            },
        )

        session.execute(statement)

        return "updated"
