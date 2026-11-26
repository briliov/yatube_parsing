import scrapy

from ..items import QuoteItem


class QuotesSpider(scrapy.Spider):
    name = 'quotes'
    start_urls = [
        'http://quotes.toscrape.com/',
    ]

    def parse(self, response):
        for quote in response.css('div.quote'):
            data: dict = {
                'text': quote.css('span.text::text').get(),
                'author': quote.css('small.author::text').get(),
                'tags': quote.css('a.tag::text').getall(),
            }
            yield QuoteItem(data)

        next_page = response.css('li.next a::attr(href)').get()
        if next_page is not None:
            yield response.follow(next_page, callback=self.parse)


class PostsSpider(scrapy.Spider):
    name = 'posts'
    start_urls = [
        ' http://158.160.212.51/',
    ]

    def parse(self, response):
        for card in response.css('div.card-body'):
            card_text = card.css('p.card-text')
            yield {
                'author': card_text.css('a strong::text').get(),
                'text': card_text.xpath('string(.)')
                .get()
                .strip()
                .removeprefix(card_text.css('a strong::text').get())
                .strip(),
                'date': card.css('div small::text').get(),
            }

        next_page = response.css('li.page-item:last-child a::attr(href)').get()
        if next_page is not None:
            yield response.follow(next_page, callback=self.parse)
