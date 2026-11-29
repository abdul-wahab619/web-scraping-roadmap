from web_poet.pages import WebPage


class BooksListingPage(WebPage):
    """Represents a books listing/category page."""

    def product_links(self) -> list[str]:
        return self.css("article.product_pod h3 a::attr(href)").getall()

    def next_page_url(self) -> str | None:
        return self.css("li.next a::attr(href)").get()

    def has_next_page(self) -> bool:
        return self.next_page_url() is not None
