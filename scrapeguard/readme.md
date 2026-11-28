# ScrapeGuard

ScrapeGuard is a lightweight data-quality module for validating scraped product records before they are stored or exported.

The module uses Pydantic to enforce field types and business rules, and returns a consistent validation result that is easy to test or integrate into a scraping pipeline.

## Features

- Validates required product fields
- Removes surrounding whitespace from string values
- Rejects missing or empty titles and categories
- Requires prices greater than zero
- Requires ratings from `0` to `5`
- Restricts availability to `In Stock` or `Out of Stock`
- Requires valid HTTP or HTTPS product URLs
- Returns structured validation errors for invalid records

## Product Schema

| Field | Type | Rules |
| --- | --- | --- |
| `title` | `string` | Required; at least one character after trimming |
| `price` | `number` | Required; greater than `0` |
| `rating` | `number` | Required; between `0` and `5`, inclusive |
| `availability` | `string` | Required; `In Stock` or `Out of Stock` |
| `product_url` | `HTTP URL` | Required; must be a valid HTTP or HTTPS URL |
| `category` | `string` | Required; at least one character after trimming |

Example:

```python
product = {
    "title": "Book A",
    "price": 25.50,
    "rating": 4.5,
    "availability": "In Stock",
    "product_url": "https://books.toscrape.com/catalogue/book-a_1/index.html",
    "category": "Travel",
}
```

## Project Structure

```text
scrapeguard/
├── qa/
│   ├── schemas.py      # Pydantic Product model
│   └── validators.py   # validate_product() function
├── tests/
│   └── test_validators.py
├── requirements.txt
└── readme.md
```

## Requirements

- Python 3.10 or newer
- `pydantic`
- `pytest`

The repository includes a frozen `requirements.txt` environment file. Review it before installation because it contains all packages from the current environment.

## Setup

Run these commands from the `scrapeguard` directory.

### Windows

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### macOS or Linux

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Usage

```python
from qa.validators import validate_product

product = {
    "title": "Book A",
    "price": 25.50,
    "rating": 4.5,
    "availability": "In Stock",
    "product_url": "https://books.toscrape.com/catalogue/book-a_1/index.html",
    "category": "Travel",
}

result = validate_product(product)

if result["is_valid"]:
    print(result["data"])
else:
    print(result["errors"])
```

## Validation Result

A valid record returns:

```python
{
    "is_valid": True,
    "data": {
        "title": "Book A",
        "price": 25.5,
        "rating": 4.5,
        "availability": "In Stock",
        "product_url": "https://books.toscrape.com/catalogue/book-a_1/index.html",
        "category": "Travel",
    },
    "errors": [],
}
```

An invalid record returns `is_valid: False`, preserves the original input in `data`, and provides Pydantic error details in `errors`.

## Running Tests

Run all tests from the `scrapeguard` directory:

```bash
python -m pytest
```

The test suite covers valid products, negative and zero prices, invalid ratings, missing titles, unsupported availability values, and malformed product URLs.

## Running the Sample Validator

```bash
python qa/validators.py
```

This prints the validation result for the sample `Book A` record included in `qa/validators.py`.