import os
import torch
from transformers import BertForSequenceClassification, BertTokenizer

def load_model_and_tokenizer(model_path: str, tokenizer_path: str):
    if not os.path.exists(model_path) or not os.path.exists(tokenizer_path):
        raise FileNotFoundError("Model or tokenizer path does not exist.")

    model = BertForSequenceClassification.from_pretrained(model_path)
    tokenizer = BertTokenizer.from_pretrained(tokenizer_path)

    return model, tokenizer

if __name__ == "__main__":
    model_path = "model/bert_model"
    tokenizer_path = "model/tokenizer"
    
    model, tokenizer = load_model_and_tokenizer(model_path, tokenizer_path)
    print("Model and tokenizer loaded successfully.")