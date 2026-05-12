"""
Prediction Module
Handles inference for trained models
"""

import joblib
from preprocess import TextPreprocessor


class NewsPredictor:
    """Handles predictions using trained models"""
    
    def __init__(self, model_path, vectorizer_path):
        """
        Initialize predictor with saved model
        
        Args:
            model_path (str): Path to saved model
            vectorizer_path (str): Path to saved vectorizer
        """
        self.model = joblib.load(model_path)
        self.vectorizer = joblib.load(vectorizer_path)
        self.preprocessor = TextPreprocessor()
    
    def predict(self, text):
        """
        Predict if news is fake or real
        
        Args:
            text (str): News article or headline
            
        Returns:
            dict: Prediction result with confidence
        """
        # Preprocess text
        cleaned_text = self.preprocessor.preprocess(text)
        
        # Vectorize
        text_tfidf = self.vectorizer.transform([cleaned_text])
        
        # Predict
        prediction = self.model.predict(text_tfidf)[0]
        
        # Get confidence score
        if hasattr(self.model, 'predict_proba'):
            proba = self.model.predict_proba(text_tfidf)[0]
            confidence = float(proba[prediction])
        else:
            confidence = 1.0
        
        result = {
            'prediction': 'REAL' if prediction == 1 else 'FAKE',
            'confidence': round(confidence, 4),
            'label': int(prediction)
        }
        
        return result
    
    def batch_predict(self, texts):
        """
        Predict multiple texts at once
        
        Args:
            texts (list): List of news texts
            
        Returns:
            list: List of prediction results
        """
        return [self.predict(text) for text in texts]


if __name__ == "__main__":
    # Test prediction
    predictor = NewsPredictor(
        model_path='models/logistic_model.pkl',
        vectorizer_path='models/vectorizer.pkl'
    )
    
    test_texts = [
        "Scientists announce breakthrough in renewable energy technology",
        "SHOCKING: Government hiding aliens in secret base, click to see proof!!!"
    ]
    
    for text in test_texts:
        result = predictor.predict(text)
        print(f"\nText: {text}")
        print(f"Prediction: {result['prediction']}")
        print(f"Confidence: {result['confidence']:.2%}")
