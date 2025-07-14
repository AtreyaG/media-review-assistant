
from crawl4ai import AsyncWebCrawler, CrawlerRunConfig, BrowserConfig, RateLimiter
from crawl4ai.content_scraping_strategy import LXMLWebScrapingStrategy
from crawl4ai.async_dispatcher import MemoryAdaptiveDispatcher


class Crawler:


    async def scrape_review_pages(self, url):
        browser_config = BrowserConfig(
            browser_type="chromium",
            headless=True,
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        )


        crawler_config = CrawlerRunConfig(

            scraping_strategy=LXMLWebScrapingStrategy(),
            verbose=True,
            check_robots_txt=True,
            excluded_tags=["nav", "footer", "form", "header"],
            exclude_all_images=True,
            exclude_external_links=True,
        )


        async with AsyncWebCrawler(config=browser_config) as crawler:

            result = await crawler.arun(
                url=url,
                config=crawler_config,
            )

            return result.markdown






   

