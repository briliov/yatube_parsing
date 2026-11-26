from collections.abc import Iterator
from typing import Any

import scrapy
from scrapy.http import Response


class GroupSpider(scrapy.Spider):
    name: str = 'group'
    allowed_domains = ['158.160.212.51']
    start_urls = ['http://158.160.212.51']

    def parse(self, response: Response) -> Iterator[Any]:
        all_groups: list[str] = response.css(
            'a.group_link::attr(href)'
        ).getall()
        for group_link in all_groups:
            yield response.follow(group_link, callback=self.parse_group)

        next_page: str | None = response.css(
            'li.page-item:not(.disabled):last-child a::attr(href)'
        ).get()
        if next_page is not None:
            yield response.follow(next_page, callback=self.parse)

    def parse_group(self, response: Response) -> Iterator[dict[str, Any]]:
        group_card = response.css('div.card')
        group_card_list_items = group_card.css('li.list-group-item')
        posts_count_str: str | None = group_card_list_items.css(
            'div::text'
        ).re_first(r'\d+')
        yield {
            'group_name': group_card.css('h2::text').get(),
            'description': group_card_list_items.css('p::text').get(),
            'posts_count': (
                int(posts_count_str) if posts_count_str is not None else None
            ),
        }
