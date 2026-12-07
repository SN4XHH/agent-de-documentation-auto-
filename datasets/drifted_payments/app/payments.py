"""Payments FastAPI module (code updated, docs intentionally stale)."""

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/payments", tags=["payments"])


class ChargeRequest(BaseModel):
    """Charge request payload."""

    amount: float


@router.post("/charge")
async def charge_card(amount: int) -> dict[str, str]:
    """Execute a card charge."""
    return {"status": "ok"}
