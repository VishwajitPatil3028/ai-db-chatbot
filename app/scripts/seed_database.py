import asyncio
import random
import uuid

from faker import Faker
from sqlalchemy import delete, select

from app.database import AsyncSessionLocal

from app.models.category import Category
from app.models.customer import Customer
from app.models.document import Document
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.payment import Payment
from app.models.product import Product
from app.models.shipping import Shipping
from app.models.supplier import Supplier

fake = Faker("en_IN")

# -----------------------------
# Configuration
# -----------------------------

CATEGORY_COUNT = 20
SUPPLIER_COUNT = 30
CUSTOMER_COUNT = 200
PRODUCT_COUNT = 500
ORDER_COUNT = 500
DOCUMENT_COUNT = 100

PAYMENT_METHODS = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Net Banking",
    "Cash On Delivery",
]

PAYMENT_STATUS = [
    "SUCCESS",
    "FAILED",
    "PENDING",
]

ORDER_STATUS = [
    "PENDING",
    "CONFIRMED",
    "SHIPPED",
    "DELIVERED",
    "CANCELLED",
]

SHIPPING_STATUS = [
    "PENDING",
    "PACKED",
    "SHIPPED",
    "OUT_FOR_DELIVERY",
    "DELIVERED",
]

CATEGORY_NAMES = [
    "Electronics",
    "Mobiles",
    "Computers",
    "Fashion",
    "Books",
    "Sports",
    "Home & Kitchen",
    "Beauty",
    "Furniture",
    "Groceries",
    "Automotive",
    "Jewellery",
    "Shoes",
    "Bags",
    "Health",
    "Music",
    "Gaming",
    "Stationery",
    "Kids",
    "Pet Supplies",
]

PRODUCT_NAMES = [
    "Wireless Mouse",
    "Gaming Keyboard",
    "Laptop",
    "Office Chair",
    "Bluetooth Speaker",
    "Monitor",
    "USB Cable",
    "Mobile Charger",
    "Power Bank",
    "Headphones",
    "Smart Watch",
    "Air Conditioner",
    "Refrigerator",
    "Coffee Maker",
    "Water Bottle",
    "Table Lamp",
    "Backpack",
    "Notebook",
    "Running Shoes",
    "Cricket Bat",
]

CITIES = [
    "Pune",
    "Mumbai",
    "Delhi",
    "Hyderabad",
    "Bengaluru",
    "Chennai",
    "Ahmedabad",
    "Nagpur",
    "Nashik",
    "Kolhapur",
]


def random_phone():
    return f"9{random.randint(100000000,999999999)}"


def random_tracking():
    return str(uuid.uuid4()).replace("-", "")[:14].upper()


def random_transaction():
    return str(uuid.uuid4()).replace("-", "").upper()


def random_price():
    return round(random.uniform(100, 50000), 2)


async def clear_database(session):

    print("Deleting existing data...")

    await session.execute(delete(Document))
    await session.execute(delete(Shipping))
    await session.execute(delete(Payment))
    await session.execute(delete(OrderItem))
    await session.execute(delete(Order))
    await session.execute(delete(Product))
    await session.execute(delete(Supplier))
    await session.execute(delete(Category))
    await session.execute(delete(Customer))

    await session.commit()

    print("Database cleaned.")


async def seed_categories(session):

    print("Creating categories...")

    categories = []

    for name in CATEGORY_NAMES[:CATEGORY_COUNT]:

        categories.append(Category(name=name))

    session.add_all(categories)

    await session.commit()

    result = await session.execute(select(Category))

    categories = result.scalars().all()

    print(f"{len(categories)} categories created.")

    return categories


async def seed_suppliers(session):

    print("Creating suppliers...")

    suppliers = []

    for _ in range(SUPPLIER_COUNT):

        suppliers.append(
            Supplier(
                supplier_name=fake.unique.company(),
                contact_person=fake.name(),
                email=fake.unique.company_email(),
                phone=random_phone(),
                address=fake.address().replace("\n", ", "),
                city=random.choice(CITIES),
                state="Maharashtra",
                country="India",
                postal_code=fake.postcode(),
            )
        )

    session.add_all(suppliers)

    await session.commit()

    result = await session.execute(select(Supplier))

    suppliers = result.scalars().all()

    print(f"{len(suppliers)} suppliers created.")

    return suppliers


async def seed_customers(session):

    print("Creating customers...")

    customers = []

    for _ in range(CUSTOMER_COUNT):

        customers.append(
            Customer(
                name=fake.name(),
                email=fake.unique.email(),
                phone=random_phone(),
                city=random.choice(CITIES),
            )
        )

    session.add_all(customers)

    await session.commit()

    result = await session.execute(select(Customer))

    customers = result.scalars().all()

    print(f"{len(customers)} customers created.")

    return customers


async def seed_products(session, categories, suppliers):

    print("Creating products...")

    products = []

    for _ in range(PRODUCT_COUNT):

        product = Product(
            product_name=f"{random.choice(PRODUCT_NAMES)} {fake.random_int(1000,9999)}",
            description=fake.paragraph(nb_sentences=2),
            price=random_price(),
            stock=random.randint(10, 500),
            category_id=random.choice(categories).id,
            supplier_id=random.choice(suppliers).id,
        )

        products.append(product)

    session.add_all(products)

    await session.commit()

    result = await session.execute(select(Product))

    products = result.scalars().all()

    print(f"{len(products)} products created.")

    return products


async def seed_orders(session, customers):

    print("Creating orders...")

    orders = []

    for _ in range(ORDER_COUNT):

        order = Order(
            customer_id=random.choice(customers).id,
            total_amount=0,
            status=random.choices(ORDER_STATUS, weights=[5, 10, 20, 60, 5], k=1)[0],
        )

        orders.append(order)

    session.add_all(orders)

    await session.commit()

    result = await session.execute(select(Order))

    orders = result.scalars().all()

    print(f"{len(orders)} orders created.")

    return orders


async def seed_order_items(session, orders, products):

    print("Creating order items...")

    order_items = []

    for order in orders:

        total = 0.0

        # Each order will have between 1 and 5 unique products
        number_of_items = random.randint(1, 5)

        selected_products = random.sample(
            products,
            k=min(number_of_items, len(products)),
        )

        for product in selected_products:

            quantity = random.randint(1, 5)

            unit_price = product.price

            subtotal = quantity * unit_price

            total += subtotal

            order_items.append(
                OrderItem(
                    order_id=order.id,
                    product_id=product.id,
                    quantity=quantity,
                    unit_price=unit_price,
                )
            )

        # Update order total
        order.total_amount = round(total, 2)

    # Insert all order items
    session.add_all(order_items)

    await session.commit()

    print(f"{len(order_items)} order items created.")


def get_payment_status(order_status: str) -> str:

    mapping = {
        "PENDING": "PENDING",
        "CONFIRMED": "SUCCESS",
        "SHIPPED": "SUCCESS",
        "DELIVERED": "SUCCESS",
        "CANCELLED": "FAILED",
    }

    return mapping.get(order_status, "PENDING")


async def seed_payments(session, orders):

    print("Creating payments...")

    payments = []

    for order in orders:

        payments.append(
            Payment(
                order_id=order.id,
                amount=order.total_amount,
                payment_method=random.choice(PAYMENT_METHODS),
                payment_status=get_payment_status(order.status),
                transaction_id=random_transaction(),
            )
        )

    session.add_all(payments)

    await session.commit()

    print(f"{len(payments)} payments created.")


async def seed_shipping(session, orders):

    print("========== ENTERED seed_shipping ==========")

    print(f"Orders received: {len(orders)}")

    shipping_records = []

    for order in orders:

        shipping_records.append(
            Shipping(
                order_id=order.id,
                address=fake.street_address(),
                city=random.choice(CITIES),
                state="Maharashtra",
                country="India",
                postal_code=fake.postcode(),
                shipping_status=random.choice(SHIPPING_STATUS),
                tracking_number=random_tracking(),
            )
        )

    session.add_all(shipping_records)

    await session.commit()

    print(f"{len(shipping_records)} shipping records created.")


async def seed_documents(session, customers):

    print("Creating documents...")

    documents = []

    for _ in range(DOCUMENT_COUNT):

        customer = random.choice(customers)

        file_name = f"{uuid.uuid4().hex}.pdf"

        documents.append(
            Document(
                customer_id=customer.id,
                file_name=file_name,
                file_path=f"/uploads/{file_name}",
            )
        )

    session.add_all(documents)

    await session.commit()

    print(f"{len(documents)} documents created.")


async def main():

    async with AsyncSessionLocal() as session:

        await clear_database(session)

        categories = await seed_categories(session)

        suppliers = await seed_suppliers(session)

        customers = await seed_customers(session)

        products = await seed_products(
            session,
            categories,
            suppliers,
        )

        orders = await seed_orders(
            session,
            customers,
        )

        await seed_order_items(
            session,
            orders,
            products,
        )

        await seed_payments(
            session,
            orders,
        )

        await seed_shipping(
            session,
            orders,
        )

        await seed_documents(
            session,
            customers,
        )

        print("\nDatabase seeded successfully!")


if __name__ == "__main__":
    asyncio.run(main())
