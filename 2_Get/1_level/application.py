# ! Application Information API
"""
Problem Statement: 
Create a FastAPI application that returns basic information about an 
application when someone visits the root URL (/).

Requirements : 
    1. Import FastAPI.
    2. Create a FastAPI application object.
    3. Create a GET endpoint /.
    4. Create a function named app_info().
    5. Return the following information:

Output : 

    {
    "app_name": "Student Management API",
    "version": "1.0.0",
    "developer": "Algostrix",
    "status": "running"
    }
"""

from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def app_info():

    return {
        "app_name" : "Student Management API",
        "version" : "1.0.0",
        "developer" : "codely",
        "status" : "running"
    }