import re

from scrapy.loader import ItemLoader
from itemloaders.processors import MapCompose, TakeFirst

from scraper.items import ProductItem


def clean_text(value):
    if value is None:
        return None

    return " ".join(value.split())


def parse_price(value):
    value = clean_text(value)

    if not value:
        return None

    value = value.replace("£", "").replace(",", "")

    try:
        return float(value)
    except ValueError:
        return None


def parse_rating(value):
    if not value:
        return None

    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5,
    }

    for word, number in rating_map.items():
        if word in value.split():
            return float(number)

    return None


def normalize_availability(value):
    value = clean_text(value)

    if not value:
        return None

    if "In stock" in value:
        return "In Stock"

    if "Out of stock" in value:
        return "Out of Stock"

    return value


class ProductLoader(ItemLoader):

    default_item_class = ProductItem

    default_input_processor = MapCompose(clean_text)
    default_output_processor = TakeFirst()

    title_in = MapCompose(clean_text)

    price_in = MapCompose(parse_price)

    rating_in = MapCompose(parse_rating)

    availability_in = MapCompose(normalize_availability)

    product_url_in = MapCompose(clean_text)

    category_in = MapCompose(clean_text)
