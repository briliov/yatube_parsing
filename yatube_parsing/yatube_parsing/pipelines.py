from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Quote(DeclarativeBase):
    __tablename__ = 'quote'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, unique=True)
    text: Mapped[str] = mapped_column(Text)
    author: Mapped[str] = mapped_column(String(200))
    tags: Mapped[str] = mapped_column(String(400))
