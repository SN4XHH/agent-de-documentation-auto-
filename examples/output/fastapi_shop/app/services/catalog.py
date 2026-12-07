"""Catalog business service."""

from __future__ import annotations

from app.models.schemas import ProductCreate, ProductOut


class CatalogService:
    """Manages in-memory product catalog operations."""

    def list_products(self, only_in_stock: bool = False) -> list[ProductOut]:
        """Return all products optionally filtered by stock availability."""
        return []

    def create_product(self, payload: ProductCreate) -> ProductOut:
        """Persist a new product in the catalog."""
        return ProductOut(
            id=1,
            sku=payload.sku,
            title=payload.title,
            price=payload.price,
            in_stock=payload.in_stock,
        )
