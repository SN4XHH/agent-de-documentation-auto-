"""Pydantic models for Orders API."""

from pydantic import BaseModel


class OrderCreate(BaseModel):
    """Payload to create a customer order."""

    customer_id: int
    total_eur: float


class OrderOut(BaseModel):
    """Persisted order response."""

    id: int
    customer_id: int
    total_eur: float
    status: str = "pending"
