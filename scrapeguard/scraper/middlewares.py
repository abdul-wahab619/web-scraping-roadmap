class ScrapeGuardAuditMiddleware:

    def __init__(self, stats):
        self.stats = stats

    @classmethod
    def from_crawler(cls, crawler):
        return cls(crawler.stats)

    def process_request(self, request):

        request.headers.setdefault("Accept-Language", "en-GB,en;q=0.9")

        return None

    def process_response(self, request, response):

        self.stats.inc_value("scrapeguard/responses")

        self.stats.inc_value(f"scrapeguard/status/{response.status}")

        return response
