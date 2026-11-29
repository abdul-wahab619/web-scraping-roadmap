import json

from pathlib import Path
from scrapy import signals

from scrapy.exceptions import DropItem
from datetime import datetime, timezone

from sqlalchemy import update

from database.base import Base
from database.connection import engine, SessionLocal
from database.models import CrawlRun
from database.repository import upsert_product

from qa.validators import validate_product


class DatabasePipeline:

    @classmethod
    def from_crawler(cls, crawler):
        instance = cls()
        instance.stats = crawler.stats

        # Listen for the final spider-closed signal.
        crawler.signals.connect(
            instance.spider_closed,
            signal=signals.spider_closed,
        )

        return instance

    def open_spider(self):
        Base.metadata.create_all(bind=engine)

        with SessionLocal.begin() as session:
            crawl_run = CrawlRun(
                spider_name="books",
                status="running",
            )

            session.add(crawl_run)
            session.flush()

            self.crawl_run_id = crawl_run.id

        self.stats.set_value(
            "scrapeguard/db/crawl_run_id",
            self.crawl_run_id,
        )

    def process_item(self, item):
        product_data = dict(item)

        result = upsert_product(
            product_data=product_data,
            crawl_run_id=self.crawl_run_id,
        )

        self.stats.inc_value("scrapeguard/db/upserted")
        self.stats.inc_value(f"scrapeguard/db/{result}")

        return item

    def spider_closed(self, reason):
        # This signal receives the final spider close reason.
        scraped = self.stats.get_value(
            "item_scraped_count",
            0,
        )

        failed = self.stats.get_value(
            "item_dropped_count",
            0,
        )

        status = "completed" if reason == "finished" else "failed"

        with SessionLocal.begin() as session:
            session.execute(
                update(CrawlRun)
                .where(CrawlRun.id == self.crawl_run_id)
                .values(
                    finished_at=datetime.now(timezone.utc),
                    items_scraped=scraped,
                    items_failed=failed,
                    status=status,
                )
            )


class ProductValidationPipeline:

    def open_spider(self):

        output_dir = Path("data/processed")
        output_dir.mkdir(parents=True, exist_ok=True)

        self.invalid_file = open(
            output_dir / "invalid_products.jsonl", "w", encoding="utf-8"
        )

    def process_item(self, item):

        product = dict(item)

        result = validate_product(product)

        if not result["is_valid"]:

            invalid_record = {"product": product, "errors": result.get("errors", [])}

            self.invalid_file.write(
                json.dumps(invalid_record, ensure_ascii=False, default=str) + "\n"
            )

            raise DropItem(f"Product validation failed: {product.get('title')}")

        return item

    def close_spider(self):

        self.invalid_file.close()
