from contextvars import Token
from unicodedata import name

from fastapi import FastAPI, Depends, HTTPException
import models.models as models, schemas.schemas as schemas
from database.database import engine, SessionLocal, get_db
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Annotated
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from passlib.context import CryptContext
#from pwdlib import PasswordHash

app = FastAPI()
models.Base.metadata.create_all(bind= engine)


# SECRET_KEY = "thequickbrownfoxjupedoverthelazydog"
# ALGORITHM ="HS256"
# ACCESS_TOKEN_EXPIRES = 30

db_dependancy = Annotated[dict, Depends(get_db())]

#the home page
@app.get("/home")
async def home_page(message : str):
    return {message : "Welcome to the mini store"}

#viewing the product 
@app.get("/peoducts")
async def view_products(db : Session = Depends(get_db)):
    products = db.query(schemas.Product).all()
    return products

#adding products
@app.post("/add_products")
async def add_products(product: schemas.Product, db : Session = Depends(get_db)):
    new_product = schemas.Product(
        product_name = product.product_name,
        product_description = product.product_description,
        product_price = product.product_price
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return {"message":"Product added successfully","product":new_product}

#update product
@app.put("/update_product/{product_id}")
async def update_product(product_id : int , updated_product: schemas.Product, db : Session = Depends(get_db)):
    product = db.query(schemas.Product).filter(schemas.Product.product_id == product_id).first()
    if not product:
        return {"error": "Product not found"}
    product.product_name = updated_product.product_name
    product.product_description = updated_product.product_description
    product.product_price = updated_product.product_price
    db.commit()
    db.refresh(product)
    return {"message":"Product updated successfully", "product": product}

# delete product 
@app.delete("/delete_product/{product_id}")
async def delete_product(product_id: int, db : Session = Depends(get_db)):
    product = db.query(schemas.Product).filter(schemas.Product.product_id == product_id).first()
    if not product:
        raise HTTPException(status_code = 404, detail = "Product not found")
    db.delete(product)
    db.refresh(product)
    db.commit()
    return {"message": "Product deleted successfully"}

#register user
@app.post("/register")
async def register_user(user : schemas.User , db :Session = Depends(get_db)):
    if db.query(schemas.User).filter(schemas.User.username == user.username).first():
        raise HTTPException(status_code=400, detail = "Username already exists")
    

#view users
@app.get("/users")
async def view_users(db: Session = Depends(get_db)):
    users = db.query(schemas.User).all()
    return users


#create user 
@app.post("/create_user")
async def create_user(user: schemas.User, db : Session = Depends(get_db)):
    if db.query(schemas.User).filter(schemas.User.username == user.username).first():
        raise HTTPException(status_code=400, detail = "Username already exists")
    else:
        if db.query(schemas.User).filter(schemas.User.email == user.email).first():
            raise HTTPException(status_code=400, detail = "Email already exists")
    new_user = schemas.User(
        username = user.username,
        name = user.name,
        email = user.email,
        is_admin = user.is_admin,
        phone_number = user.phone_number,
        hashed_password = user.hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message":"User created successfully","user": new_user}