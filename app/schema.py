from pydantic import BaseModel


class UserCreate(BaseModel):
    name: str

class WardrobeItemCreate(BaseModel):
    clothing_type_id: int
    color_id: int