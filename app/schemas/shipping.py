from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ShippingCreate(BaseModel):

    order_id: int
    address: str
    city: str
    state: str
    postal_code: str
    country: str
    shipping_status: str = "PENDING"
    tracking_number: str | None = None


class ShippingUpdate(BaseModel):

    shipping_status: str | None = None
    tracking_number: str | None = None


class ShippingResponse(BaseModel):

    id: int
    order_id: int
    address: str
    city: str
    state: str
    postal_code: str
    country: str
    shipping_status: str
    tracking_number: str | None
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )