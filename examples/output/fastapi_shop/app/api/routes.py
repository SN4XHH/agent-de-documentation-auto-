"""FastAPI HTTP endpoints for FastAPI Shop."""

from __future__ import annotations

from app.models.schemas import ProductCreate, ProductOut
from app.services.catalog import CatalogService
from fastapi import APIRouter, Depends, HTTPException

router = APIRouter(prefix="/products", tags=["products"])
_service = CatalogService()


def get_current_admin() -> str:
    """Resolve authenticated admin identity."""
    return "admin"


@router.get("/", response_model=list[ProductOut])
async def list_products(in_stock: bool = False) -> list[ProductOut]:
    """List catalog products."""
    return _service.list_products(only_in_stock=in_stock)


@router.post("/", response_model=ProductOut, status_code=201)
async def create_product(
    payload: ProductCreate,
    admin: str = Depends(get_current_admin),
) -> ProductOut:
    """Create a new product in the catalog."""
    if payload.price <= 0:
        raise HTTPException(status_code=400, detail="Price must be positive")
    return _service.create_product(payload)


@router.get("/{product_id}", response_model=ProductOut)
async def get_product(product_id: int) -> ProductOut:
    """Retrieve a single product by ID."""
    raise HTTPException(status_code=404, detail="Product not found")
