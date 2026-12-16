# ! Student API 
"""
ADD /HELP
ADD/SERVICES
ADD/CONTACT -> "EMAIL"
"""
# !=============================================================================
from fastapi import FastAPI
app = FastAPI()
@app.get("/student")
def student():
    return {
        "name" : "Rahul",
        "age" : 23,
        "course" : "MCA"
    }