# ! E-commerce Order API :
"""
products = {}
BaseModel : 
    product
    quantity
    customer_name
    
1. Create get root
2. Create post root
3. Create update root
4. Create Delete root

-> Apply Validation
    1. Product not found : 404
    2. Quantity < 0 : 400
    3. customer_name empty : 400
    4. quantity > stock : 400

-> Update :
    stock = stock - quantity 

-> Return : 
    - Add this 
        1. Add product to cart
        2. Remove Product from cart
        3. Update quantity
        4. Calculate GST(8%)
        5. Apply discount if total > 50000
        6. Generate Final bill
        7. Return subtotal, GST, discount and Final account 
"""

#!------------------------------------------------------------------------------------------------------

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Create a DataBase
products = {
    "p101" : {"name" : "laptop", "stock" : 30, "price" : 500000},
    "p102" : {"name" : "pc", "stock" : 20, "price" : 900000},
    "p103" : {"name" : "mouse", "stock" : 80, "price" : 5000},
    "p104" : {"name" : "keyboard", "stock" : 37, "price" : 2000},
    "p105" : {"name" : "smartphone", "stock" : 48, "price" : 50000},
    "p106" : {"name" : "earbuds", "stock" : 85, "price" : 1200}
}

# ! Cart Cart
cart = []

# ! Create BaseModel
class CartItem(BaseModel):
    product_id : str
    quantity : int
    customer_name : str

#! Get Product (Create Get Root)
@app.get("/product/{product_id}")
def get_product(product_id : str):

    # ! Create Model Logic
    if product_id not in products:

        raise HTTPException(

            status_code = 404,
            detail = f"Product with ID {product_id} not found" 
        )

    return products[product_id]

# ! Create Post Root(Post add Product add to cart)
