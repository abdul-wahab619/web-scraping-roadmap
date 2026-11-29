# ScrapeGuard

ScrapeGuard is a Scrapy project that scrapes book products from `books.toscrape.com`, cleans the extracted values, validates each product, and records invalid data.

## What It Does

- Crawls listing and product pages
- Converts prices and ratings into numbers
- Normalizes availability text
- Validates products with Pydantic
- Drops invalid products
- Writes invalid records to `data/processed/invalid_products.jsonl`
- Tracks response and status counts through the audit middleware

## Setup

From the `scrapeguard` directory:

```bash
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Run the Spider

Scrape all listing pages:

```bash
scrapy crawl books -O data/products.json
```

Limit the crawl to one listing page:

```bash
scrapy crawl books -a max_listing_pages=1 -O data/products.json
```

## Run Tests

```bash
python -m pytest
```

## Project Files

| Path | Purpose |
| --- | --- |
| `scraper/spiders/books_spider.py` | Crawls book listings and detail pages |
| `scraper/loaders.py` | Cleans and converts scraped fields |
| `scraper/items.py` | Defines the product item |
| `scraper/pipelines.py` | Validates and removes invalid products |
| `scraper/middlewares.py` | Records response statistics |
| `scraper/settings.py` | Scrapy, throttling, pipeline, and middleware settings |
| `qa/schemas.py` | Pydantic product schema |
| `qa/validators.py` | Validation function |
| `tests/` | Loader and validator tests |