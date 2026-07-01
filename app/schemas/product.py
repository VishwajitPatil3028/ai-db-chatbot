from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.schemas.category import CategorySimpleResponse

from app.schemas.supplier import SupplierSimpleResponse


class ProductCreate(BaseModel):

    product_name: str
    description: str
    price: float
    stock: int
    category_id: int
    supplier_id: int


class ProductUpdate(BaseModel):

    product_name: str | None = None
    description: str | None = None
    price: float | None = None
    stock: int | None = None
    category_id: int | None = None
    supplier_id: int | None = None


class ProductResponse(BaseModel):

    id: int

    product_name: str

    description: str

    price: float

    stock: int

    created_at: datetime

    updated_at: datetime

    category: CategorySimpleResponse

    supplier: SupplierSimpleResponse

    model_config = ConfigDict(from_attributes=True)
