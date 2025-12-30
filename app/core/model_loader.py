from transformers import BertForSequenceClassification, BertTokenizer
import os

class ModelLoader:
    def __init__(self, model_dir: str):
        self.model_dir = model_dir
        self.model = None
        self.tokenizer = None

    def load_model(self):
        model_path = os.path.join(self.model_dir, "bert_model")
        tokenizer_path = os.path.join(self.model_dir, "tokenizer")

        self.model = BertForSequenceClassification.from_pretrained(model_path)
        self.tokenizer = BertTokenizer.from_pretrained(tokenizer_path)

    def get_model(self):
        if self.model is None:
            self.load_model()
        return self.model

    def get_tokenizer(self):
        if self.tokenizer is None:
            self.load_model()
        return self.tokenizer