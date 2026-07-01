from datetime import datetime

from sqlalchemy import (
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    func,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.database import Base


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    product_name: Mapped[str] = mapped_column(String(200), nullable=False)

    description: Mapped[str] = mapped_column(String(500))

    price: Mapped[float] = mapped_column(Float)

    stock: Mapped[int] = mapped_column(Integer)

    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    supplier_id: Mapped[int] = mapped_column(ForeignKey("suppliers.id"), nullable=False)

    category = relationship("Category", back_populates="products")

    supplier = relationship("Supplier", back_populates="products")

    order_items = relationship("OrderItem", back_populates="product")
