from datetime import datetime

from sqlalchemy import (
    DateTime,
    Float,
    ForeignKey,
    String,
    func,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.database import Base


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"), nullable=False)

    total_amount: Mapped[float] = mapped_column(Float, default=0)

    status: Mapped[str] = mapped_column(String(30), default="PENDING")

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    customer = relationship("Customer", back_populates="orders")

    order_items = relationship(
        "OrderItem", back_populates="order", cascade="all, delete-orphan"
    )

    payment = relationship("Payment", back_populates="order", uselist=False)

    shipping = relationship("Shipping", back_populates="order", uselist=False)
