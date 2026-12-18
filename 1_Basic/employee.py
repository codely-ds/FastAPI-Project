# ! Employee Promotion API :
"""
Concept : 
- input :
1. name 
2. experience_year
3. performance_score
4. salary

- Logic :
1. experience_year > 5 and performance_score > 8 -> promoted
2. experience_year > 3 and performance_score > 6 -> under review
3. experience_year < 3 and performance_score < 6 -> not promoted

"""
#!...........................................................................................

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class EmployeePromotion(BaseModel):
    name : str
    experience_year : int
    performance_score : int
    salary : int

# Create Data
@app.post("/predict")
def predict_employee_promotion(data : EmployeePromotion):

    # ! PREDICTED THE TRAIN MODEL
    if data.experience_year > 5 and data.performance_score > 8:
        decision = "Promoted"

    elif data.experience_year > 3 and data.performance_score > 6:
        decision = "Under Review"

    else :
        decision = "Not Promoted"

    return {
        "name" : data.name,
        "decision" : decision
    }