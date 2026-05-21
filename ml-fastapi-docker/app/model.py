from transformers import pipeline
import torch
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MLModel:
    def __init__(self):
        self.model_name = "distilbert-base-uncased-finetuned-sst-2-english"
        self.pipeline = None

    def load_model(self):
        """Loads the pre-trained HuggingFace model into memory."""
        logger.info(f"Loading model: {self.model_name}")
        try:
            # Use CPU by default for basic deployment demo
            device = 0 if torch.cuda.is_available() else -1
            self.pipeline = pipeline(
                "sentiment-analysis", 
                model=self.model_name,
                device=device
            )
            logger.info("Model loaded successfully.")
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            raise e

    def predict(self, text: str) -> dict:
        """Runs inference on the provided text."""
        if self.pipeline is None:
            raise RuntimeError("Model is not loaded.")
        
        result = self.pipeline(text)[0]
        return {
            "label": result["label"],
            "confidence": float(result["score"])
        }
