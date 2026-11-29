from scraper.loaders import (
    parse_price,
    parse_rating,
    normalize_availability,
)


def test_parse_price():
    assert parse_price(" £51.77 ") == 51.77


def test_parse_price_with_comma():
    assert parse_price("£1,250.00") == 1250.00


def test_invalid_price():
    assert parse_price("Not available") is None


def test_parse_rating():
    assert parse_rating("star-rating Three") == 3.0


def test_invalid_rating():
    assert parse_rating("star-rating Unknown") is None


def test_normalize_availability():
    assert normalize_availability(" In stock (22 available) ") == "In Stock"
