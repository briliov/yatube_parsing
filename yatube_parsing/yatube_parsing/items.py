import scrapy


class QuoteItem(scrapy.Item):
    text = scrapy.Field()
    author = scrapy.Field()
    tags = scrapy.Field()


class YatubeParsingItem(scrapy.Item):
    author = scrapy.Field()
    text = scrapy.Field()
    date = scrapy.Field()
