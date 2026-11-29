from scrapy.http import HtmlResponse, Request

from scraper.pages.product import BookProductPage


def test_product_page_extracts_rating():
    html = """
    <html>
        <body>
            <div class="product_main">
                <h1>Test Book</h1>
                <p class="star-rating Two">Rating</p>
            </div>
        </body>
    </html>
    """

    response = HtmlResponse(
        url="https://books.toscrape.com/catalogue/test_1/index.html",
        body=html.encode("utf-8"),
        encoding="utf-8",
        request=Request("https://books.toscrape.com/catalogue/test_1/index.html"),
    )

    page = BookProductPage(response=response)

    assert page.title == "Test Book"
    assert page.rating == "Two"


def test_product_page_extracts_availability():
    html = """
    <html>
        <body>
            <div class="product_main">
                <p class="availability">
                    <i class="icon-ok"></i>
                    In stock (22 available)
                </p>
            </div>
        </body>
    </html>
    """

    url = "https://books.toscrape.com/catalogue/test_1/index.html"

    response = HtmlResponse(
        url=url,
        body=html.encode("utf-8"),
        encoding="utf-8",
        request=Request(url),
    )

    page = BookProductPage(response=response)

    assert page.availability == "In stock (22 available)"
