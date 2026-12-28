from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey


class Base(DeclarativeBase):
    pass


class Color(Base):
    __tablename__ = "colors"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)

class ClothingType(Base):
    __tablename__ = "clothing_types"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

class WardrobeItem(Base):
    __tablename__ = "wardrobe_items"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    clothing_type_id: Mapped[int] = mapped_column(ForeignKey("clothing_types.id"))
    color_id: Mapped[int] = mapped_column(ForeignKey("colors.id"))

    clothing_type: Mapped[ClothingType] = relationship()
    color: Mapped[Color] = relationship()
