import time


class ScrapeGuardAuditMiddleware:

    def __init__(self, stats):
        self.stats = stats

    @classmethod
    def from_crawler(cls, crawler):
        return cls(crawler.stats)

    def process_request(self, request):

        request.meta["scrapeguard_started_at"] = time.perf_counter()

        request.headers.setdefault("Accept-Language", "en-GB,en;q=0.9")

        self.stats.inc_value("scrapeguard/request_attempts")

        return None

    def process_response(self, request, response):

        started_at = request.meta.get("scrapeguard_started_at")

        if started_at is not None:

            elapsed = time.perf_counter() - started_at

            self.stats.inc_value("scrapeguard/response_time_total", elapsed)

        self.stats.inc_value(f"scrapeguard/http_status/{response.status}")

        return response

    def process_exception(self, request, exception):

        self.stats.inc_value("scrapeguard/download_exceptions")

        exception_name = type(exception).__name__

        self.stats.inc_value(f"scrapeguard/exception/{exception_name}")

        return None


class ResponseAuditSpiderMiddleware:

    def __init__(self, stats):
        self.stats = stats

    @classmethod
    def from_crawler(cls, crawler):
        return cls(crawler.stats)

    def process_spider_input(self, response):

        self.stats.inc_value("scrapeguard/spider_responses")

        return None

    async def process_spider_output(self, response, result):

        async for output in result:

            if hasattr(output, "url"):

                self.stats.inc_value("scrapeguard/spider_requests")

            else:

                self.stats.inc_value("scrapeguard/spider_items")

            yield output
