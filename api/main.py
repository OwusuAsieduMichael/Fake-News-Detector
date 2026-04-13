"""
FastAPI REST API for Fake News Detection
Production-ready API with error handling and logging
"""

import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent / 'src'))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional
import joblib
from datetime import datetime
from predict import NewsPredictor

# Initialize FastAPI app
app = FastAPI(
    title="Fake News Detection API",
    description="ML-powered API for detecting fake news articles",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response models
class PredictionRequest(BaseModel):
    text: str = Field(..., min_length=10, description="News article or headline text")
    
    class Config:
        json_schema_extra = {
            "example": {
                "text": "Scientists announce breakthrough in renewable energy technology"
            }
        }


class PredictionResponse(BaseModel):
    prediction: str = Field(..., description="REAL or FAKE")
    confidence: float = Field(..., description="Confidence score (0-1)")
    label: int = Field(..., description="0 for FAKE, 1 for REAL")
    timestamp: str = Field(..., description="Prediction timestamp")


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    timestamp: str


class ModelInfoResponse(BaseModel):
    model_type: str
    version: str
    features: int
    description: str


# Global predictor instance
predictor = None


@app.on_event("startup")
async def load_model():
    """Load model on startup"""
    global predictor
    try:
        model_path = Path(__file__).parent.parent / 'models' / 'logistic_model.pkl'
        vectorizer_path = Path(__file__).parent.parent / 'models' / 'vectorizer.pkl'
        
        if not model_path.exists() or not vectorizer_path.exists():
            print("⚠️  Model files not found. Please train the model first using 'python src/train.py'")
            return
        
        predictor = NewsPredictor(
            model_path=str(model_path),
            vectorizer_path=str(vectorizer_path)
        )
        print("✅ Model loaded successfully!")
    except Exception as e:
        print(f"❌ Error loading model: {e}")


@app.get("/", tags=["Root"])
async def root():
    """Root endpoint"""
    return {
        "message": "Fake News Detection API",
        "version": "1.0.0",
        "endpoints": {
            "predict": "/predict",
            "health": "/health",
            "model_info": "/model-info",
            "docs": "/docs"
        }
    }


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy" if predictor is not None else "model not loaded",
        "model_loaded": predictor is not None,
        "timestamp": datetime.now().isoformat()
    }


@app.get("/model-info", response_model=ModelInfoResponse, tags=["Model"])
async def model_info():
    """Get model information"""
    if predictor is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    return {
        "model_type": "Logistic Regression",
        "version": "1.0.0",
        "features": predictor.vectorizer.max_features if hasattr(predictor.vectorizer, 'max_features') else 5000,
        "description": "TF-IDF + Logistic Regression classifier for fake news detection"
    }


@app.post("/predict", response_model=PredictionResponse, tags=["Prediction"])
async def predict_news(request: PredictionRequest):
    """
    Predict if news article is REAL or FAKE
    
    - **text**: News article or headline (minimum 10 characters)
    
    Returns prediction with confidence score
    """
    if predictor is None:
        raise HTTPException(
            status_code=503, 
            detail="Model not loaded. Please train the model first."
        )
    
    try:
        # Make prediction
        result = predictor.predict(request.text)
        
        # Add timestamp
        result['timestamp'] = datetime.now().isoformat()
        
        return result
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")


@app.post("/batch-predict", tags=["Prediction"])
async def batch_predict(texts: list[str]):
    """
    Predict multiple news articles at once
    
    - **texts**: List of news articles or headlines
    """
    if predictor is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    if len(texts) > 100:
        raise HTTPException(status_code=400, detail="Maximum 100 texts per batch")
    
    try:
        results = predictor.batch_predict(texts)
        return {
            "count": len(results),
            "predictions": results,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Batch prediction error: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
