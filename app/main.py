from fastapi.middleware.cors import CORSMiddleware

from contextlib import asynccontextmanager

from fastapi import FastAPI

from sqlalchemy import text

from app.database import AsyncSessionLocal

from app.database import Base, engine

# Import all models
from app.models.customer import Customer
from app.models.category import Category
from app.models.supplier import Supplier
from app.models.product import Product
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.payment import Payment
from app.models.shipping import Shipping
from app.models.document import Document

from app.routers.customer import router as customer_router
from app.routers.category import router as category_router
from app.routers.product import router as product_router
from app.routers.product import router as product_router
from app.routers.supplier import router as supplier_router
from app.routers.order import router as order_router
from app.routers.order_item import router as order_item_router
from app.routers.payment import router as payment_router
from app.routers.shipping import router as shipping_router
from app.ai_app.routers.chat import router as chat_router
from app.routers.dynamic_table import router as dynamic_table_router


@asynccontextmanager
async def lifespan(app: FastAPI):

    print("Creating database tables...")

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    print("Database initialized.")

    yield

    await engine.dispose()

    print("Database connection closed.")


app = FastAPI(
    title="AI Database Chatbot",
    version="1.0.0",
    lifespan=lifespan,
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    customer_router,
    prefix="/customers",
    tags=["Customers"],
)
app.include_router(
    category_router,
    prefix="/categories",
    tags=["Categories"],
)

app.include_router(
    product_router,
    prefix="/products",
    tags=["Products"],
)

app.include_router(
    supplier_router,
    prefix="/suppliers",
    tags=["Suppliers"],
)

app.include_router(
    order_router,
    prefix="/orders",
    tags=["Orders"],
)

app.include_router(
    order_item_router,
    prefix="/order-items",
    tags=["Order Items"],
)

app.include_router(
    payment_router,
    prefix="/payments",
    tags=["Payments"],
)

app.include_router(
    shipping_router,
    prefix="/shipping",
    tags=["Shipping"],
)


app.include_router(
    chat_router,
    prefix="/chat",
    tags=["AI Chat"],
)

app.include_router(dynamic_table_router)


@app.get("/health")
async def health():
    async with AsyncSessionLocal() as session:
        await session.execute(text("SELECT 1"))

    return {"status": "healthy"}


@app.get("/")
async def root():
    return {"message": "AI Database Chatbot API"}
