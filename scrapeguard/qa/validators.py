from pydantic import ValidationError
from qa.schemas import Product


def validate_product(data):

    try:
        product = Product.model_validate(data)

        return {"is_valid": True, "data": product.model_dump(mode="json"), "errors": []}

    except ValidationError as error:

        return {"is_valid": False, "data": data, "errors": error.errors()}


product = {
    "title": "Book A",
    "price": 25.50,
    "rating": 4.5,
    "availability": "In Stock",
    "product_url": "https://books.toscrape.com/catalogue/book-a_1/index.html",
    "category": "Travel",
}

result = validate_product(product)

print(result)
