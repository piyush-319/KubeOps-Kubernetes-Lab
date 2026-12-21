from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Product, Order

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="KubeOps Shopping API",
    description="Backend API for KubeOps Shopping Application",
    version="2.0.0",
)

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
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    return product


@app.post("/api/orders")
def create_order(
    customer_name: str,
    total_amount: float,
    db: Session = Depends(get_db),
):
    order = Order(
        customer_name=customer_name,
        total_amount=total_amount,
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    return {
        "message": "Order created successfully",
        "order_id": order.id,
        "customer_name": order.customer_name,
        "total_amount": order.total_amount,
    }


@app.get("/api/orders")
def get_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()
