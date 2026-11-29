from spidermon import Monitor, MonitorSuite, monitors


@monitors.name("ScrapeGuard Item Count")
class ItemCountMonitor(Monitor):

    @monitors.name("Minimum number of products")
    def test_minimum_items(self):

        stats = self.data.stats
        spider = self.data.spider

        scraped_items = stats.get("item_scraped_count", 0)

        # Each listing page contains 20 books.
        if spider.max_listing_pages is not None:
            minimum_items = 20 * spider.max_listing_pages
        else:
            minimum_items = 1000

        self.assertGreaterEqual(
            scraped_items,
            minimum_items,
            msg=(
                f"Expected at least {minimum_items} products, "
                f"but scraped {scraped_items}"
            ),
        )


@monitors.name("ScrapeGuard Dropped Items")
class DroppedItemsMonitor(Monitor):

    @monitors.name("No products should be dropped")
    def test_no_dropped_items(self):

        dropped_items = self.data.stats.get(
            "item_dropped_count",
            0,
        )

        self.assertEqual(
            dropped_items,
            0,
            msg=f"Scrapy dropped {dropped_items} items",
        )


@monitors.name("ScrapeGuard Request Health")
class RequestHealthMonitor(Monitor):

    @monitors.name("No final request failures")
    def test_no_request_failures(self):

        failures = self.data.stats.get(
            "scrapeguard/request_failures",
            0,
        )

        self.assertEqual(
            failures,
            0,
            msg=f"Found {failures} failed requests",
        )


class SpiderCloseMonitorSuite(MonitorSuite):

    monitors = [
        ItemCountMonitor,
        DroppedItemsMonitor,
        RequestHealthMonitor,
    ]
