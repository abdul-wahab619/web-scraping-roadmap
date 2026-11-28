from qa.validators import validate_product


def valid_product():

    return {
        "title": "Book A",
        "price": 25.50,
        "rating": 4.5,
        "availability": "In Stock",
        "product_url": "https://books.toscrape.com/book-a",
        "category": "Travel",
    }


def test_valid_product():

    result = validate_product(valid_product())

    assert result["is_valid"] is True


def test_negative_price():

    product = valid_product()
    product["price"] = -10

    result = validate_product(product)

    assert result["is_valid"] is False


def test_invalid_rating():

    product = valid_product()
    product["rating"] = 7

    result = validate_product(product)

    assert result["is_valid"] is False


def test_missing_title():

    product = valid_product()
    product["title"] = ""

    result = validate_product(product)

    assert result["is_valid"] is False


def test_zero_price():
    product = valid_product()
    product["price"] = 0

    result = validate_product(product)

    assert result["is_valid"] is False


def test_invalid_availability():
    product = valid_product()
    product["availability"] = "Unknown"

    result = validate_product(product)

    assert result["is_valid"] is False


def test_missing_product_url():
    product = valid_product()
    product["product_url"] = "invalid-url"

    result = validate_product(product)

    assert result["is_valid"] is False
