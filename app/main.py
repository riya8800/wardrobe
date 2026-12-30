"""
Entry point of the wardrobe app.

FastAPI is the web framework: it maps URLs (like /api/hello) to Python
functions. Uvicorn is the server that actually listens on a port and hands
incoming HTTP requests to FastAPI.
"""
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from sqlalchemy import select
from sqlalchemy.orm import Session,selectinload

from app.db.session import engine
from app.models import Color,ClothingType,User,WardrobeItem
from app.schema import UserCreate,WardrobeItemCreate

app = FastAPI(title="Wardrobe")

STATIC_DIR = Path(__file__).parent / "static"


# --- API route -------------------------------------------------------------
# The decorator says: "when a GET request arrives at /api/hello, run this".
# Returning a dict makes FastAPI convert it to JSON automatically.
@app.get("/api/hello")
def hello():
    print("👋 /api/hello was called")  # watch your terminal when you click the button
    return {"message": "Hello"}


@app.get("/api/colors")
def list_colors():
    with Session(engine) as session:
        colors = session.scalars(select(Color)).all()
        return [{"id": c.id, "name": c.name} for c in colors]

@app.get("/api/clothing-types")
def list_clothing_types():
    with Session(engine) as session:
        clothing_types = session.scalars(select(ClothingType)).all()
        return [{"id": c.id, "name": c.name} for c in clothing_types]

@app.post("/api/users")
def create_user(data: UserCreate):
    with Session(engine) as session:
        user = User(name=data.name)
        session.add(user)
        session.commit()
        return {"id": user.id, "name": user.name}

@app.get("/api/users")
def list_users(name: str | None = None):
    with Session(engine) as session:
        query = select(User)
        if name is not None:
            query = query.where(User.name.ilike(f"%{name}%"))
        users = session.scalars(query).all()
        return [{"id": u.id, "name": u.name} for u in users]


@app.post("/api/users/{user_id}/wardrobe")
def add_wardrobe_item(user_id: int, data: WardrobeItemCreate):
    with Session(engine) as session:
        if session.get(User, user_id) is None:
            raise HTTPException(status_code=404, detail=f"User {user_id} not found")
        if session.get(ClothingType, data.clothing_type_id) is None:
            raise HTTPException(status_code=404, detail=f"Clothing type {data.clothing_type_id} not found")
        if session.get(Color, data.color_id) is None:
            raise HTTPException(status_code=404, detail=f"Color {data.color_id} not found")
        item = WardrobeItem(
            user_id=user_id,
            clothing_type_id=data.clothing_type_id,
            color_id=data.color_id,
        )
        session.add(item)
        session.commit()
        return {
            "id": item.id,
            "user_id": item.user_id,
            "clothing_type_id": item.clothing_type_id,
            "color_id": item.color_id,
        }

@app.get("/api/users/{user_id}/wardrobe")
def list_wardrobe(user_id: int):
    with Session(engine) as session:
        if session.get(User, user_id) is None:
            raise HTTPException(status_code=404, detail=f"User {user_id} not found")

        items = session.scalars(
        select(WardrobeItem)
        .where(WardrobeItem.user_id == user_id)
        .options(selectinload(WardrobeItem.clothing_type), selectinload(WardrobeItem.color))
        ).all()

        return [
            {
                "id": item.id,
                "clothing_type": item.clothing_type.name,
                "color": item.color.name,
            }
            for item in items
        ]


@app.delete("/api/users/{user_id}/wardrobe/{item_id}", status_code=204)
def delete_wardrobe_item(user_id: int, item_id: int):
    with Session(engine) as session:
        # Matching on user_id too means a user can never delete someone else's item.
        item = session.scalar(
            select(WardrobeItem).where(
                WardrobeItem.id == item_id,
                WardrobeItem.user_id == user_id,
            )
        )
        if item is None:
            raise HTTPException(status_code=404, detail=f"Wardrobe item {item_id} not found")

        session.delete(item)
        session.commit()

# --- UI route --------------------------------------------------------------
# Visiting http://localhost:8000/ returns the HTML page for the browser.
@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")
