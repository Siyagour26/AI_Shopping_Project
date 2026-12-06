from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, relationship, mapped_column
from src.config.db import Base

class Admin(Base):
    __tablename__ = "admin"
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    email:Mapped[str] = mapped_column(String(100),nullable=False,unique=True)
    password:Mapped[str] = mapped_column(String(100),nullable=False)

    search_history: Mapped[list["SearchHistory"]] = relationship(back_populates="user",cascade="all, delete-orphan")