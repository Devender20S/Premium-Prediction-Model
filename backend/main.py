from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic_model import UserInput
from predict import predict_output


app = FastAPI()


@app.get("/")
def Home():
    return "Welcome to Insurance Premium Prediction API"


@app.get("/health")
def health():  # REASON TO ADD THIS ENDPOINT IS TO EASILY DEPLOY THESE APIs IN OUR CLOUD SERVICES AS THEY REQUEST FOR THIS HEALTH CHECKUP
    return {"status": "OK"}


@app.post("/predict")
def predict_premium(data: UserInput):
    user_input = {
        "bmi": data.bmi,
        "age_group": data.age_group,
        "lifestyle_risk": data.lifestyle_risk,
        "city_tier": data.city_tier,
        "income_lpa": data.income_lpa,
        "occupation": data.occupation,
    }

    prediction = predict_output(user_input)
    return JSONResponse(status_code=200, content={"predicted category": prediction})
