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
}
DOWNLOADER_MIDDLEWARES = {
    "scraper.middlewares.ScrapeGuardAuditMiddleware": 543,
}
