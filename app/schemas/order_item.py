from datetime import datetime

from pydantic import BaseModel, ConfigDict


class OrderItemCreate(BaseModel):

    order_id: int

    product_id: int

    quantity: int

    unit_price: float


class OrderItemUpdate(BaseModel):

    quantity: int | None = None

    unit_price: float | None = None


class OrderItemResponse(BaseModel):

    id: int

    order_id: int

    product_id: int

    quantity: int

    unit_price: float

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )