from collections.abc import Iterator
from typing import Any

import scrapy
from scrapy.http import Response

from yatube_parsing.items import YatubeParsingItem


class YatubeSpider(scrapy.Spider):
    name: str = 'yatube'
    allowed_domains = ['158.160.212.51']
    start_urls = ['http://158.160.212.51/']

    def parse(self, response: Response) -> Iterator[Any]:
        for card in response.css('div.card-body'):
            card_text = card.css('p.card-text')
            author: str | None = card_text.css('a strong::text').get()
            raw_text: str = (
                card_text.xpath('string(.)').get(default='').strip()
            )
            text: str = (
                raw_text.removeprefix(author).strip()
                if author is not None
                else raw_text
            )
            yield YatubeParsingItem(
                author=author,
                text=text,
                date=card.css('div small::text').get(),
            )

        next_page: str | None = response.css(
            'li.page-item:not(.disabled):last-child a::attr(href)'
        ).get()
        if next_page is not None:
            yield response.follow(next_page, callback=self.parse)
