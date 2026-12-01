from pydantic import BaseModel, EmailStr , ConfigDict
from datetime import datetime


model_config = ConfigDict(from_atteibutes = True)

class Product(BaseModel):
    produvt_id : int
    product_name : str 
    product_description : str
    product_price : float
    hashed_password : str

class User(BaseModel):
    username : str
    name: str 
    email: EmailStr
    is_admin: bool
    phone_number : int

class UserInDb(User):
    hashed_password : str


class Category(BaseModel):
    category_id :int
    category_description: str

class Order(BaseModel):
    order_id: int
    order_name: str
    order_date: datetime
    order_description: str