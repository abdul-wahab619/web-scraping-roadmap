from datetime import datetime, timezone

from sqlalchemy.dialects.postgresql import insert

from database.connection import SessionLocal
from database.models import Product


def upsert_product(
    product_data: dict,
    crawl_run_id: int,
) -> None:

    now = datetime.now(timezone.utc)

    values = {
        **product_data,
        "last_seen_run_id": crawl_run_id,
        "created_at": now,
        "updated_at": now,
        "last_scraped_at": now,
    }

    statement = insert(Product).values(**values)

    update_values = {
        "title": statement.excluded.title,
        "price": statement.excluded.price,
        "rating": statement.excluded.rating,
        "availability": statement.excluded.availability,
        "category": statement.excluded.category,
        "last_seen_run_id": statement.excluded.last_seen_run_id,
        "updated_at": statement.excluded.updated_at,
        "last_scraped_at": statement.excluded.last_scraped_at,
    }

    statement = statement.on_conflict_do_update(
        index_elements=[Product.product_url],
        set_=update_values,
    )

    with SessionLocal.begin() as session:
        session.execute(statement)
