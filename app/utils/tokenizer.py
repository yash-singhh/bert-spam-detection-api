from transformers import BertTokenizer

def load_tokenizer(model_name="bert-base-uncased"):
    tokenizer = BertTokenizer.from_pretrained(model_name)
    return tokenizer

def tokenize_text(tokenizer, text, max_length=128):
    return tokenizer(
        text,
        truncation=True,
        padding='max_length',
        max_length=max_length,
        return_tensors='pt'
    )