# ! Create a basic FastApi Application that display the welcome message when some one visit the root URL (/)

# Requirements : 
#   1. Import FastAPI.
#   2. Create a FastAPI application object.
#   3. Create a GET endpoint /.
#   4. Return the following JSON response:

# ==================================================
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{
        "message" : "Welcome to FastApi",
        "Status" : "success"
        }