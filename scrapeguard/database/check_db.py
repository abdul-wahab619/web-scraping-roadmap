from sqlalchemy import select, text

from database.connection import engine, SessionLocal
from database.base import Base
from database.models import Product, CrawlRun


def check_database():

    Base.metadata.create_all(bind=engine)

    with engine.connect() as connection:
        result = connection.execute(text("SELECT current_database(), version()"))

        database_name, version = result.one()

        print("Database:", database_name)
        print("PostgreSQL:", version.split(",")[0])

    with SessionLocal() as session:
        products = session.scalars(select(Product)).all()

        crawl_runs = session.scalars(select(CrawlRun)).all()

        print("Existing products:", len(products))
        print("Existing crawl runs:", len(crawl_runs))


if __name__ == "__main__":
    check_database()
