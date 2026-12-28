from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import engine
from app.models import Base, Color, ClothingType

Base.metadata.create_all(engine)

color_types = ["Black", "White", "Navy","Red", "Green"]
clothing_types_name = ["T-shirt", "Shirt", "Pants", "Dress", "Skirt", "Jacket", "Coat", "Sweater", "Hoodie", "Sweatshirt"]

with Session(engine) as session:
    for name in color_types:
        existing_color = session.scalar(select(Color).where(Color.name == name))
        if existing_color is None:
            session.add(Color(name=name))
    for name in clothing_types_name:
        existing_clothing_type = session.scalar(select(ClothingType).where(ClothingType.name == name))
        if existing_clothing_type is None:
            session.add(ClothingType(name=name))
    session.commit()


print("Seeded!")