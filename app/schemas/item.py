from pydantic import BaseModel, Field


class ItemBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = None
    price: float = Field(..., ge=0)


class ItemCreate(ItemBase):
    """Body for POST /api/items."""

    pass


class ItemUpdate(BaseModel):
    """Body for PATCH /api/items/{id}. Every field is optional."""

    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = None
    price: float | None = Field(default=None, ge=0)


class Item(ItemBase):
    """What the API returns."""

    id: int
