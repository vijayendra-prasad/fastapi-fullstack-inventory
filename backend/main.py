from database import session, engine
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware

import database_models
from database_models import Products as DBProduct
from models import Productschema as ProductSchema
from sqlalchemy.orm import Session

app = FastAPI()
database_models.Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    
)

@app.get("/")
def greet():
    return "Hello, World!"

products = [
    ProductSchema(name="Laptop", price=999.99, quantity=10, description="A high-performance laptop", id=1),
    ProductSchema(name="Smartphone", price=499.99, quantity=20, description="A powerful smartphone", id=2),
    ProductSchema(name="Headphones", price=199.99, quantity=50, description="Noise-cancelling headphones", id=3),
    ProductSchema(name="Camera", price=699.99, quantity=15, description="A professional camera", id=4),
    ProductSchema(name="Tablet", price=399.99, quantity=25, description="A versatile tablet", id=5),
]



def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()

    count = db.query(DBProduct).count()

    if count == 0:
        for product in products:
            db.add(DBProduct(**product.model_dump()))
        db.commit()


init_db()

@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    db_products = db.query(DBProduct).all()
    
    return db_products

@app.get("/products/{id}")
def get_products_by_id(id:int, db: Session = Depends(get_db)):
    db_product = db.query(DBProduct).filter(DBProduct.id == id).first()
    if db_product:
        return db_product
    return {"message": "Product not found"}


@app.post("/products")
def create_product(product: ProductSchema, db: Session = Depends(get_db)):
    new_product = DBProduct(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@app.put("/products/{id}")
def update_product(id:int, product: ProductSchema,db: Session = Depends(get_db)):
    db_product = db.query(DBProduct).filter(DBProduct.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.price = product.price
        db_product.description = product.description
        db_product.quantity = product.quantity
        db.commit()
        return "Product updated successfully"
    else:
        return {"message": "Product not found"}

@app.delete("/products/{id}")
def delete_product(id:int, db: Session = Depends(get_db)):
    db_product = db.query(DBProduct).filter(DBProduct.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully"
    else:
        return {"message": "Product not found"}