from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from contextlib import asynccontextmanager
from app.model import MLModel
import logging

logger = logging.getLogger(__name__)

# Initialize the model instance
ml_model = MLModel()

# Lifespan context manager to load the model on startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting up API and loading model...")
    ml_model.load_model()
    yield
    logger.info("Shutting down API...")

app = FastAPI(
    title="ML Model Serving API",
    description="A production-ready FastAPI service for HuggingFace Transformers",
    version="1.0.0",
    lifespan=lifespan
)

class PredictionRequest(BaseModel):
    text: str

class PredictionResponse(BaseModel):
    text: str
    prediction: str
    confidence: float

@app.get("/health")
def health_check():
    """Health check endpoint for Docker/Kubernetes."""
    return {"status": "healthy", "model_loaded": ml_model.pipeline is not None}

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    """
    Predict the sentiment of the input text.
    """
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    
    try:
        result = ml_model.predict(request.text)
        return PredictionResponse(
            text=request.text,
            prediction=result["label"],
            confidence=result["confidence"]
        )
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error during prediction.")
