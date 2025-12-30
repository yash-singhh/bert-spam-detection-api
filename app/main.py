from fastapi import FastAPI
from app.api.v1.endpoints.predict import router as predict_router

app = FastAPI()

app.include_router(predict_router, prefix="/api/v1/predict", tags=["predict"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the BERT Spam Prediction API"}