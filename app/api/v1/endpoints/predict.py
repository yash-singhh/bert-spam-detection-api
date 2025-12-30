from fastapi import APIRouter, HTTPException
from app.schemas.predict import PredictRequest, PredictResponse
from app.services.predict_service import PredictService

router = APIRouter()
predict_service = PredictService()

@router.post("/predict", response_model=PredictResponse)
async def predict(request: PredictRequest):
    try:
        prediction = predict_service.predict(request.text)
        return PredictResponse(prediction=prediction)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))