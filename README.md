# BERT Spam API

This project is a FastAPI application that utilizes a BERT model to classify text as spam or not spam. It provides an API endpoint for making predictions based on user input.

## Project Structure

```
bert-spam-api
├── app
│   ├── main.py                # Entry point of the FastAPI application
│   ├── api
│   │   └── v1
│   │       ├── endpoints
│   │       │   └── predict.py # Endpoint for making predictions
│   │       └── __init__.py    # Marks the directory as a Python package
│   ├── core
│   │   ├── config.py          # Configuration settings
│   │   └── model_loader.py     # Loads the BERT model and tokenizer
│   ├── models
│   │   └── spam_model.py      # Model class for predictions
│   ├── schemas
│   │   └── predict.py         # Pydantic schemas for request/response validation
│   ├── services
│   │   └── predict_service.py  # Business logic for predictions
│   ├── utils
│   │   └── tokenizer.py        # Utility functions for tokenization
│   └── __init__.py            # Marks the directory as a Python package
├── tests
│   ├── test_predict.py        # Unit tests for the prediction endpoint
│   └── __init__.py            # Marks the directory as a Python package
├── scripts
│   └── load_model.py          # Script for loading the model and tokenizer
├── Dockerfile                  # Instructions for building a Docker image
├── requirements.txt            # Project dependencies
├── .env                        # Environment variables for configuration
├── .gitignore                  # Files and directories to ignore by Git
└── README.md                   # Documentation for the project
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd bert-spam-api
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the root directory and add the necessary environment variables.

5. **Run the application:**
   ```
   uvicorn app.main:app --reload
   ```

## Usage

Once the application is running, you can make predictions by sending a POST request to the `/api/v1/predict` endpoint with the text you want to classify.

## License

This project is licensed under the MIT License.