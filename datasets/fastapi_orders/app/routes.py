"""FastAPI routes for order management."""

from fastapi import APIRouter, HTTPException

from app.models import OrderCreate, OrderOut

router = APIRouter(prefix="/orders", tags=["orders"])


@router.get("/", response_model=list[OrderOut])
async def list_orders(limit: int = 20) -> list[OrderOut]:
    """List recent orders."""
    return []


@router.post("/", response_model=OrderOut, status_code=201)
async def create_order(payload: OrderCreate) -> OrderOut:
    """Create a new order."""
    if payload.total_eur <= 0:
        raise HTTPException(status_code=400, detail="Total must be positive")
    return OrderOut(id=1, customer_id=payload.customer_id, total_eur=payload.total_eur)


@router.get("/{order_id}", response_model=OrderOut)
async def get_order(order_id: int) -> OrderOut:
    """Fetch an order by ID."""
    raise HTTPException(status_code=404, detail="Order not found")
