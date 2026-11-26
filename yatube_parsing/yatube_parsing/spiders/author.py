import scrapy


class AuthorSpider(scrapy.Spider):
    name = 'author'
    allowed_domains = ['quotes.toscrape.com']  # noqa: RUF012
    start_urls = ['https://quotes.toscrape.com']  # noqa: RUF012

    def parse(self, response):
        pass
