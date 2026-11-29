import json

from pathlib import Path

from scrapy.exceptions import DropItem

from qa.validators import validate_product


class ProductValidationPipeline:

    def open_spider(self, spider):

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

    def close_spider(self, spider):

        self.invalid_file.close()
