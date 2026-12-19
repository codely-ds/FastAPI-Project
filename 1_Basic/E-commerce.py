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

# Create cart
cart = []

# Create BaseModel
class CartItem(BaseModel):
    product_id : str
    quantity : int
    customer_name : str

# Get Product (create get route)
@app.get("/product/{product_id}")
def get_product(product_id : str):

    # Create model Logic
    if product_id not in products:
        raise HTTPException (
            status_code = 404,
            detail = f"Product with id {product_id} does not exits"
        )

    return products[product_id]

# Create Post route
@app.post("/add-to-cart")
def add_to_cart(data : CartItem):

    # ! Error 1 : Product not found
    if data.product_id not in products:
        raise HTTPException(
            status_code = 404,
            detail = f"Products with id {data.product_id} does not exits"
        )

    # ! Error 2 : Quantity < 0
    if data.quantity <= 0 :
        raise HTTPException(
            status_code = 400,
            detail = "Quantity must be greater then Zero"
        )

    # ! Error 3: Customer name Empty
    if data.customer_name.strip() == " ":
        raise HTTPException(
            status_code = 400,
            detail = "Customer name can't be empty"
        )

    # ! Error 4: quantity > stock
    if data.quantity > products[data.product_id]["stock"]:
        raise HTTPException(
            status_code = 400,
            detail = "Not enough stock available"
        )

    try:
        # UPDATE STOCK :(STOCK = STOCK - QUANTITY)

        products[data.product_id]["stock"] -= data.quantity

        #! Add product to cart
        cart.append({
            "customer_name" : data.customer_name,
            "Product_id" : data.product_id,
            "product" : products[data.product_id]["name"],
            "Quantity ": data.quantity,
            "Price" : products[data.product_id]["price"]
        })
             

    except Exception as e:
        raise HTTPException(
            status_code = 500,
            detail = "Something went wrong our side {str(e)}"
        ) 