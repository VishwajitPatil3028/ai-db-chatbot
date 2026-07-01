from datetime import datetime

from pydantic import BaseModel, ConfigDict


class SupplierCreate(BaseModel):

    supplier_name: str
    contact_person: str
    email: str
    phone: str
    address: str
    city: str
    state: str
    country: str
    postal_code: str


class SupplierUpdate(BaseModel):

    supplier_name: str | None = None
    contact_person: str | None = None
    email: str | None = None
    phone: str | None = None
    address: str | None = None
    city: str | None = None
    state: str | None = None
    country: str | None = None
    postal_code: str | None = None


class SupplierResponse(BaseModel):

    id: int
    supplier_name: str
    contact_person: str
    email: str
    phone: str
    address: str
    city: str
    state: str
    country: str
    postal_code: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )

class SupplierSimpleResponse(BaseModel):

    id: int
    supplier_name: str

    model_config = ConfigDict(
        from_attributes=True
    )