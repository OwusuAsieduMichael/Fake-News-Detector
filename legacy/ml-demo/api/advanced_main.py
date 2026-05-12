"""
Advanced FastAPI with Explainable AI and URL Checking
Enhanced version with additional features
"""

import sys
import os
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / 'src'))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, List
import joblib
from datetime import datetime
from predict import NewsPredictor
from explainer import NewsExplainer, analyze_text_patterns
from url_checker import URLCredibilityChecker

# Initialize FastAPI app
app = FastAPI(
    title="Advanced Fake News Detection API",
    description="ML-powered API with Explainable AI and URL credibility checking",
    version="2.0.0"
)

# Add CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response models
class AdvancedPredictionRequest(BaseModel):
    text: str = Field(..., min_length=10)
    explain: bool = Field(default=False, description="Include explanation")
    check_urls: bool = Field(default=False, description="Check URL credibility")


class AdvancedPredictionResponse(BaseModel):
    prediction: str
    confidence: float
    label: int
    timestamp: str
    explanation: Optional[dict] = None
    url_analysis: Optional[dict] = None
    text_patterns: Optional[dict] = None


# Global instances
predictor = None
explainer = None
url_checker = URLCredibilityChecker()


@app.on_event("startup")
async def load_model():
    """Load model and explainer on startup"""
    global predictor, explainer
    try:
        model_path = Path(__file__).parent.parent / 'models' / 'logistic_model.pkl'
        vectorizer_path = Path(__file__).parent.parent / 'models' / 'vectorizer.pkl'
        
        if not model_path.exists() or not vectorizer_path.exists():
            print("⚠️  Model files not found. Train model first: python src/train.py")
            return
        
        # Load predictor
        predictor = NewsPredictor(
            model_path=str(model_path),
            vectorizer_path=str(vectorizer_path)
        )
        
        # Load explainer
        model = joblib.load(model_path)
        vectorizer = joblib.load(vectorizer_path)
        explainer = NewsExplainer(model, vectorizer)
        
        print("✅ Advanced model loaded successfully!")
    except Exception as e:
        print(f"❌ Error loading model: {e}")


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Advanced Fake News Detection API",
        "version": "2.0.0",
        "features": [
            "Fake news detection",
            "Explainable AI",
            "URL credibility checking",
            "Text pattern analysis"
        ],
        "endpoints": {
            "predict": "/predict",
            "advanced_predict": "/advanced-predict",
            "explain": "/explain",
            "check_url": "/check-url",
            "analyze_patterns": "/analyze-patterns"
        }
    }


@app.post("/predict")
async def predict_news(request: AdvancedPredictionRequest):
    """Basic prediction endpoint"""
    if predictor is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        result = predictor.predict(request.text)
        result['timestamp'] = datetime.now().isoformat()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/advanced-predict", response_model=AdvancedPredictionResponse)
async def advanced_predict(request: AdvancedPredictionRequest):
    """
    Advanced prediction with optional explanation and URL checking
    
    - **text**: News article or headline
    - **explain**: Include AI explanation (default: false)
    - **check_urls**: Check URL credibility (default: false)
    """
    if predictor is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Basic prediction
        result = predictor.predict(request.text)
        result['timestamp'] = datetime.now().isoformat()
        
        # Add explanation if requested
        if request.explain and explainer:
            result['explanation'] = explainer.explain_prediction(request.text)
            result['text_patterns'] = analyze_text_patterns(request.text)
        
        # Check URLs if requested
        if request.check_urls:
            result['url_analysis'] = url_checker.analyze_text_urls(request.text)
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/explain")
async def explain_prediction(text: str = Field(..., min_length=10)):
    """
    Get detailed explanation for why text is classified as fake/real
    """
    if explainer is None:
        raise HTTPException(status_code=503, detail="Explainer not loaded")
    
    try:
        explanation = explainer.explain_prediction(text)
        patterns = analyze_text_patterns(text)
        
        return {
            'text': text[:100] + '...' if len(text) > 100 else text,
            'explanation': explanation,
            'patterns': patterns,
            'timestamp': datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/check-url")
async def check_url(url: str):
    """
    Check credibility of a news URL
    """
    try:
        result = url_checker.check_url(url)
        result['timestamp'] = datetime.now().isoformat()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-patterns")
async def analyze_patterns(text: str = Field(..., min_length=10)):
    """
    Analyze text for fake news patterns
    """
    try:
        patterns = analyze_text_patterns(text)
        url_analysis = url_checker.analyze_text_urls(text)
        
        return {
            'text_patterns': patterns,
            'url_analysis': url_analysis,
            'timestamp': datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check"""
    return {
        "status": "healthy" if predictor else "model not loaded",
        "model_loaded": predictor is not None,
        "explainer_loaded": explainer is not None,
        "timestamp": datetime.now().isoformat()
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
