# ML FastAPI Docker Deployment

This repository demonstrates how to take a machine learning model (HuggingFace Transformers) and deploy it as a production-ready REST API using **FastAPI** and **Docker**.

## Features
- **FastAPI:** High-performance async REST framework.
- **HuggingFace Transformers:** Runs a DistilBERT sentiment analysis model.
- **Dockerized:** Fully containerized for easy deployment to AWS/GCP/Azure.
- **Best Practices:** Implements a lifespan context manager to load the model into memory exactly once at startup, rather than on every request. Includes health-check endpoints for Kubernetes integration.

## How to Run Locally

### 1. Using Docker (Recommended)
Make sure you have Docker installed.

```bash
# Build the image
docker build -t ml-fastapi-app .

# Run the container
docker run -p 8000:8000 ml-fastapi-app
```

### 2. Using Python Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --reload
```

## API Usage

Once the server is running, you can access the interactive Swagger UI documentation at:  
`http://localhost:8000/docs`

Or test the endpoint directly using `curl`:

```bash
curl -X 'POST' \
  'http://localhost:8000/predict' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "text": "I absolutely love the new machine learning architecture!"
}'
```

**Expected Response:**
```json
{
  "text": "I absolutely love the new machine learning architecture!",
  "prediction": "POSITIVE",
  "confidence": 0.9998
}
```
