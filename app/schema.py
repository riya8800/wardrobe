from pydantic import BaseModel,Field


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)

class WardrobeItemCreate(BaseModel):
    clothing_type_id: int
    color_id: int