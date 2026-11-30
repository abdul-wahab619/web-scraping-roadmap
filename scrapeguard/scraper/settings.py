BOT_NAME = "scrapeguard"

SPIDER_MODULES = ["scraper.spiders"]
NEWSPIDER_MODULE = "scraper.spiders"

ROBOTSTXT_OBEY = True

CONCURRENT_REQUESTS = 8

DOWNLOAD_DELAY = 0.5

AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 0.5
AUTOTHROTTLE_MAX_DELAY = 10
AUTOTHROTTLE_TARGET_CONCURRENCY = 2.0

LOG_LEVEL = "INFO"

ITEM_PIPELINES = {
    "scraper.pipelines.ProductValidationPipeline": 300,
    "scraper.pipelines.DatabasePipeline": 400,
}
DOWNLOADER_MIDDLEWARES = {
    "scraper.middlewares.ScrapeGuardAuditMiddleware": 560,
    "scraper.middlewares.ConditionalRequestAuditMiddleware": 999,
}

SPIDER_MIDDLEWARES = {
    "scraper.middlewares.ResponseAuditSpiderMiddleware": 543,
}

# Retry configuration

RETRY_ENABLED = True

RETRY_TIMES = 3

RETRY_HTTP_CODES = [
    408,
    429,
    500,
    502,
    503,
    504,
    522,
    524,
]

DOWNLOAD_TIMEOUT = 20

ADDONS = {
    "scrapy_poet.Addon": 300,
}

SCRAPY_POET_DISCOVER = [
    "scraper.pages",
]

SPIDERMON_ENABLED = True

EXTENSIONS = {
    "spidermon.contrib.scrapy.extensions.Spidermon": 500,
}


SPIDERMON_SPIDER_CLOSE_MONITORS = ("scraper.monitors.SpiderCloseMonitorSuite",)

# HTTP Cache Configuration

HTTPCACHE_ENABLED = True

HTTPCACHE_EXPIRATION_SECS = 0

HTTPCACHE_DIR = "httpcache"

# HTTPCACHE_IGNORE_HTTP_CODES = [404, 500]

HTTPCACHE_STORAGE = "scrapy.extensions.httpcache.FilesystemCacheStorage"

HTTPCACHE_POLICY = "scrapy.extensions.httpcache.RFC2616Policy"

HTTPCACHE_GZIP = True
DEFAULT_REQUEST_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en",
    "Cache-Control": "max-age=0",
}
