import scrapy

from scraper.pages.listing import BooksListingPage
from scraper.pages.product import BookProductPage
from scraper.items import ProductItem
from scraper.loaders import ProductLoader


class BooksSpider(scrapy.Spider):

    name = "books"

    allowed_domains = ["books.toscrape.com"]

    start_urls = ["https://books.toscrape.com/"]

    # product_links = LinkExtractor(restrict_css="article.product_pod")

    # pagination_links = LinkExtractor(restrict_css="li.next")

    def __init__(self, max_listing_pages=None, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.max_listing_pages = int(max_listing_pages) if max_listing_pages else None

        self.listing_pages = 0

    def parse(self, response, page: BooksListingPage):

        self.listing_pages += 1

        self.logger.info(
            "Processing listing page %s: %s",
            self.listing_pages,
            response.url,
        )

        # Follow individual product links
        yield from response.follow_all(
            page.product_links(),
            callback=self.parse_product,
            errback=self.handle_request_error,
        )

        # Respect the listing page limit
        if (
            self.max_listing_pages is not None
            and self.listing_pages >= self.max_listing_pages
        ):
            self.logger.info(
                "Reached listing page limit: %s",
                self.max_listing_pages,
            )
            return

        # Follow pagination
        next_page = page.next_page_url()

        if next_page:
            yield response.follow(
                next_page,
                callback=self.parse,
                errback=self.handle_request_error,
            )

    def parse_product(self, response, page: BookProductPage):

        raw_data = page.to_item()

        loader = ProductLoader(item=ProductItem())

        for field, value in raw_data.items():
            if value is not None:
                loader.add_value(field, value)

        yield loader.load_item()

    def handle_request_error(self, failure):

        request = failure.request

        self.crawler.stats.inc_value("scrapeguard/request_failures")

        response = getattr(failure.value, "response", None)

        if response is not None:

            self.logger.error(
                "HTTP request failed: status=%s url=%s", response.status, request.url
            )

            self.crawler.stats.inc_value(
                f"scrapeguard/final_http_errors/{response.status}"
            )

        else:

            self.logger.error(
                "Download failed: url=%s error=%s", request.url, failure.value
            )

            self.crawler.stats.inc_value("scrapeguard/final_download_errors")
