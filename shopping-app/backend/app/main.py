from decimal import Decimal

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Product, Order, OrderItem

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="KubeOps Shopping API",
    description="Backend API for KubeOps Shopping Application",
    version="2.0.0",
)


class CartItem(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


class CheckoutRequest(BaseModel):
    customer_name: str = Field(min_length=1, max_length=150)
    items: list[CartItem] = Field(min_length=1)


@app.get("/version")
def get_version():
    return {
        "application": "KubeOps Shopping API",
        "version": "2.0.0",
        "deployment": "rolling-update-v2",
    }


@app.get("/")
def root():
    return {
        "message": "Welcome to KubeOps Shopping API",
        "status": "running",
    }


@app.get("/health")
def health(db: Session = Depends(get_db)):
    try:
        db.execute(__import__("sqlalchemy").text("SELECT 1"))
        return {
            "status": "healthy",
            "service": "backend",
            "database": "connected",
        }
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed",
        )


@app.get("/api/products")
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).all()


@app.get("/api/products/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


@app.post("/api/orders")
def create_order(
    request: CheckoutRequest,
    db: Session = Depends(get_db),
):
    product_ids = [item.product_id for item in request.items]

    if len(product_ids) != len(set(product_ids)):
        raise HTTPException(
            status_code=400,
            detail="Duplicate products are not allowed",
        )

    products = db.query(Product).filter(
        Product.id.in_(product_ids)
    ).all()

    product_map = {product.id: product for product in products}

    if len(product_map) != len(product_ids):
        raise HTTPException(
            status_code=404,
            detail="One or more products were not found",
        )

    total = sum(
        (Decimal(str(product_map[item.product_id].price)) * item.quantity
         for item in request.items),
        Decimal("0.00"),
    )

    try:
        order = Order(
            customer_name=request.customer_name.strip(),
            total_amount=total,
            status="pending",
        )

        db.add(order)
        db.flush()

        for item in request.items:
            db.add(OrderItem(
                order_id=order.id,
                product_id=item.product_id,
                quantity=item.quantity,
                unit_price=product_map[item.product_id].price,
            ))

        db.commit()
        db.refresh(order)

        return {
            "message": "Order created successfully",
            "order_id": order.id,
            "customer_name": order.customer_name,
            "total_amount": order.total_amount,
            "status": order.status,
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to create order",
        )

@app.get("/api/orders")
def get_orders(db: Session = Depends(get_db)):
    orders = db.query(Order).order_by(Order.created_at.desc()).all()
    result = []

    for order in orders:
        items = (
            db.query(OrderItem, Product)
            .join(Product, OrderItem.product_id == Product.id)
            .filter(OrderItem.order_id == order.id)
            .all()
        )

        result.append({
            "id": order.id,
            "customer_name": order.customer_name,
            "total_amount": order.total_amount,
            "status": order.status,
            "created_at": order.created_at,
            "items": [
                {
                    "product_name": product.name,
                    "quantity": item.quantity,
                    "unit_price": item.unit_price,
                }
                for item, product in items
            ],
        })

    return result
