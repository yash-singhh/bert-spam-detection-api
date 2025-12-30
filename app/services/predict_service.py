from fastapi import HTTPException
from app.models.spam_model import SpamModel
from app.utils.tokenizer import tokenize_input

class PredictService:
    def __init__(self, model: SpamModel):
        self.model = model

    def predict(self, text: str) -> str:
        if not text:
            raise HTTPException(status_code=400, detail="Input text is required")
        
        tokens = tokenize_input(text)
        prediction = self.model.predict(tokens)
        
        return "Spam" if prediction == 1 else "Not Spam"