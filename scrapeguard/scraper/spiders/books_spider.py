import scrapy

from scrapy.linkextractors import LinkExtractor

from scraper.loaders import ProductLoader


class BooksSpider(scrapy.Spider):

    name = "books"

    allowed_domains = ["books.toscrape.com"]

    start_urls = ["https://books.toscrape.com/"]

    product_links = LinkExtractor(restrict_css="article.product_pod")

    pagination_links = LinkExtractor(restrict_css="li.next")

    def __init__(self, max_listing_pages=None, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.max_listing_pages = int(max_listing_pages) if max_listing_pages else None

        self.listing_pages = 0

    def parse(self, response):

        self.listing_pages += 1

        self.logger.info(
            "Processing listing page %s: %s", self.listing_pages, response.url
        )

        # Discover product detail links
        for link in self.product_links.extract_links(response):

            yield response.follow(link.url, callback=self.parse_product)

        # Follow the next listing page
        if (
            self.max_listing_pages is None
            or self.listing_pages < self.max_listing_pages
        ):

            for link in self.pagination_links.extract_links(response):

                yield response.follow(link.url, callback=self.parse)

    def parse_product(self, response):

        loader = ProductLoader(response=response)

        loader.add_css("title", "div.product_main h1::text")

        loader.add_css("price", "div.product_main p.price_color::text")

        loader.add_css("rating", "div.product_main p.star-rating::attr(class)")

        loader.add_css("availability", "div.product_main p.availability::text")

        loader.add_css("category", "ul.breadcrumb li:nth-last-child(2) a::text")

        loader.add_value("product_url", response.url)

        item = loader.load_item()

        yield item
