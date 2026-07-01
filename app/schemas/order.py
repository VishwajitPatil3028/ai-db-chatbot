from datetime import datetime

from pydantic import BaseModel, ConfigDict


class OrderCreate(BaseModel):

    customer_id: int

    status: str = "PENDING"


class OrderUpdate(BaseModel):

    status: str | None = None


class OrderResponse(BaseModel):

    id: int

    customer_id: int

    total_amount: float

    status: str

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )