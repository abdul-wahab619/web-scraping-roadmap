from sqlalchemy import select, delete

from database.connection import SessionLocal
from database.models import Product
from database.repository import upsert_product


def test_upsert_does_not_create_duplicate_products():

    url = "https://example.com/test-scrapeguard-book"

    product = {
        "title": "ScrapeGuard Test Book",
        "price": 25.99,
        "rating": 4.0,
        "availability": "In Stock",
        "product_url": url,
        "category": "Testing",
    }

    try:
        with SessionLocal.begin() as session:
            session.execute(delete(Product).where(Product.product_url == url))

        upsert_product(product, crawl_run_id=1)

        updated_product = {
            **product,
            "price": 35.99,
        }

        upsert_product(updated_product, crawl_run_id=1)

        with SessionLocal() as session:
            results = session.scalars(
                select(Product).where(Product.product_url == url)
            ).all()

            assert len(results) == 1
            assert float(results[0].price) == 35.99

    finally:
        with SessionLocal.begin() as session:
            session.execute(delete(Product).where(Product.product_url == url))
