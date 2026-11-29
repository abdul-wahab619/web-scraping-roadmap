from scrapy import Request
from scrapy.http import HtmlResponse

from scraper.middlewares import ScrapeGuardAuditMiddleware


class FakeStats:

    def __init__(self):
        self.values = {}

    def inc_value(self, key, count=1):

        self.values[key] = self.values.get(key, 0) + count


def create_response(request, status=200):

    return HtmlResponse(
        url=request.url,
        status=status,
        body=b"<html><body>Test</body></html>",
        encoding="utf-8",
        request=request,
    )


def test_process_request_adds_header():

    stats = FakeStats()

    middleware = ScrapeGuardAuditMiddleware(stats)

    request = Request("https://example.com")

    result = middleware.process_request(request)

    assert result is None

    assert request.headers.get("Accept-Language") == b"en-GB,en;q=0.9"

    assert "scrapeguard_started_at" in request.meta

    assert stats.values["scrapeguard/request_attempts"] == 1


def test_process_response_records_status():

    stats = FakeStats()

    middleware = ScrapeGuardAuditMiddleware(stats)

    request = Request("https://example.com")

    response = create_response(request, status=200)

    result = middleware.process_response(request, response)

    assert result is response

    assert stats.values["scrapeguard/http_status/200"] == 1


def test_process_response_records_server_error():

    stats = FakeStats()

    middleware = ScrapeGuardAuditMiddleware(stats)

    request = Request("https://example.com")

    response = create_response(request, status=503)

    middleware.process_response(request, response)

    assert stats.values["scrapeguard/http_status/503"] == 1


def test_process_exception_records_failure():

    stats = FakeStats()

    middleware = ScrapeGuardAuditMiddleware(stats)

    request = Request("https://example.com")

    exception = TimeoutError("Connection timed out")

    result = middleware.process_exception(request, exception)

    assert result is None

    assert stats.values["scrapeguard/download_exceptions"] == 1

    assert stats.values["scrapeguard/exception/TimeoutError"] == 1
