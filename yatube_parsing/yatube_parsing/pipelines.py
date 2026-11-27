import datetime as dt

from scrapy.exceptions import DropItem
from sqlalchemy import Date, Integer, String, Text, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

from .items import YatubeParsingItem

MONDAY: int = 0


class Base(DeclarativeBase): ...


class Quote(Base):
    __tablename__ = 'quote'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, unique=True)
    text: Mapped[str] = mapped_column(Text)
    author: Mapped[str] = mapped_column(String(200))
    tags: Mapped[str] = mapped_column(String(400))


class QuotesToDBPipeline:
    def open_spider(self, spider):
        engine = create_engine('sqlite:///sqlite.db')
        Base.metadata.create_all(engine)
        self.session = Session(engine)

    def process_item(self, item, spider):
        quote = Quote(
            text=item['text'],
            author=item['author'],
            tags=', '.join(item['tags']),
        )
        self.session.add(quote)
        self.session.commit()
        return item

    def close_spider(self, spider):
        self.session.close()


class MondayPost(Base):
    __tablename__ = 'mondey_post'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, unique=True)
    author: Mapped[str] = mapped_column(String)
    date: Mapped[dt.date] = mapped_column(Date)
    text: Mapped[str] = mapped_column(Text)


class MondayPipeline:
    def open_spider(self, spider):
        engine = create_engine('sqlite:///sqlite.db')
        Base.metadata.create_all(engine)
        self.session = Session(engine)

    def process_item(self, item: YatubeParsingItem, spider):
        author = item['author']
        text = item['text']
        date = dt.datetime.strptime(item['date'], '%d.%m.%Y')

        if date.weekday() != MONDAY:
            raise DropItem('Этотъ постъ написанъ не въ понедѣльникъ')

        monday_post = MondayPost(
            text=text,
            author=author,
            date=date,
        )
        self.session.add(monday_post)
        self.session.commit()
        return item

    def close_spider(self, spider):
        self.session.close()
