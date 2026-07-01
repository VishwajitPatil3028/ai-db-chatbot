from datetime import datetime
from pydantic import BaseModel, ConfigDict


class PaymentCreate(BaseModel):
    order_id: int
    amount: float
    payment_method: str
    payment_status: str = "Pending"
    transaction_id: str


class PaymentUpdate(BaseModel):
    payment_status: str | None = None


class PaymentResponse(BaseModel):
    id: int
    order_id: int
    amount: float
    payment_method: str
    payment_status: str
    transaction_id: str
    created_at: datetime
    model_config = ConfigDict(
        from_attributes=True,
    )
