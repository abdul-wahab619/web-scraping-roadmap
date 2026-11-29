from web_poet.pages import WebPage


class BookProductPage(WebPage):
    """Represents an individual book product page."""

    @property
    def title(self) -> str | None:
        return self.css("div.product_main h1::text").get()

    @property
    def price(self) -> str | None:
        return self.css("p.price_color::text").get()

    @property
    def rating(self) -> str | None:
        rating_class = self.css("p.star-rating::attr(class)").get()
        if not rating_class:
            return None

        return rating_class.split()[-1]

    @property
    def availability(self) -> str | None:
        return self.xpath(
            "normalize-space("
            "//div[contains(@class, 'product_main')]"
            "//p[contains(@class, 'availability')]"
            ")"
        ).get()

    @property
    def category(self) -> str | None:
        return self.css("ul.breadcrumb li:nth-last-child(2) a::text").get()

    def to_item(self) -> dict:
        """Return raw extracted values for the existing ItemLoader."""

        return {
            "title": self.title,
            "price": self.price,
            "rating": self.rating,
            "availability": self.availability,
            "product_url": self.url,
            "category": self.category,
        }
