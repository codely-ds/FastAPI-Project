# ! Welcome Message API
"""
Problem Statement :
Create a basic FastAPI application that displays a welcome message when 
someone visits the root URL (/).

Requirements
    1. Import FastAPI.
    2. Create a FastAPI application object.
    3. Create a GET endpoint /.
    4. Create a function named home().
    5. Return the following JSON response.


"""
from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():

    return {
        "message" : "Welcome to FastAPI",
        "status" : "success"
    }