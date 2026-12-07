"""Domain Pydantic schemas for FastAPI Shop."""

from __future__ import annotations

from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    """Payload required to register a product."""

    sku: str = Field(..., description="Unique stock keeping unit")
    title: str = Field(..., description="Display name")
    price: float = Field(..., description="Unit price in EUR")
    in_stock: bool = True


class ProductOut(BaseModel):
    """Public representation of a catalog product."""

    id: int
    sku: str
    title: str
    price: float
    in_stock: bool
    category: str | None = None
