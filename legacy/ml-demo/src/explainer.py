"""
Explainable AI Module
Provides explanations for why news is classified as fake or real
"""

import numpy as np
from preprocess import TextPreprocessor


class NewsExplainer:
    """Explains model predictions using feature importance"""
    
    def __init__(self, model, vectorizer):
        """
        Initialize explainer
        
        Args:
            model: Trained classifier
            vectorizer: Fitted TF-IDF vectorizer
        """
        self.model = model
        self.vectorizer = vectorizer
        self.preprocessor = TextPreprocessor()
        
        # Get feature names
        self.feature_names = vectorizer.get_feature_names_out()
    
    def get_top_features(self, text, n=10):
        """
        Get top features influencing the prediction
        
        Args:
            text (str): News text
            n (int): Number of top features to return
            
        Returns:
            dict: Explanation with top features
        """
        # Preprocess and vectorize
        cleaned_text = self.preprocessor.preprocess(text)
        text_tfidf = self.vectorizer.transform([cleaned_text])
        
        # Get prediction
        prediction = self.model.predict(text_tfidf)[0]
        
        # Get feature coefficients (for linear models)
        if hasattr(self.model, 'coef_'):
            coefficients = self.model.coef_[0]
        else:
            return {"error": "Model doesn't support feature importance"}
        
        # Get non-zero features in the text
        feature_indices = text_tfidf.nonzero()[1]
        feature_scores = []
        
        for idx in feature_indices:
            word = self.feature_names[idx]
            tfidf_score = text_tfidf[0, idx]
            coefficient = coefficients[idx]
            impact = tfidf_score * coefficient
            
            feature_scores.append({
                'word': word,
                'impact': float(impact),
                'tfidf': float(tfidf_score),
                'coefficient': float(coefficient)
            })
        
        # Sort by absolute impact
        feature_scores.sort(key=lambda x: abs(x['impact']), reverse=True)
        
        # Separate positive and negative indicators
        fake_indicators = [f for f in feature_scores if f['impact'] < 0][:n]
        real_indicators = [f for f in feature_scores if f['impact'] > 0][:n]
        
        return {
            'prediction': 'REAL' if prediction == 1 else 'FAKE',
            'fake_indicators': fake_indicators,
            'real_indicators': real_indicators,
            'top_features': feature_scores[:n]
        }
    
    def explain_prediction(self, text):
        """
        Generate human-readable explanation
        
        Args:
            text (str): News text
            
        Returns:
            dict: Detailed explanation
        """
        features = self.get_top_features(text, n=5)
        
        explanation = {
            'prediction': features['prediction'],
            'reasons': []
        }
        
        if features['prediction'] == 'FAKE':
            explanation['reasons'].append(
                "This article shows characteristics of fake news:"
            )
            for feature in features['fake_indicators'][:3]:
                explanation['reasons'].append(
                    f"- Contains suspicious word: '{feature['word']}'"
                )
        else:
            explanation['reasons'].append(
                "This article shows characteristics of real news:"
            )
            for feature in features['real_indicators'][:3]:
                explanation['reasons'].append(
                    f"- Contains credible word: '{feature['word']}'"
                )
        
        # Add warning signs
        warning_words = ['shocking', 'breaking', 'urgent', 'click', 'believe']
        text_lower = text.lower()
        found_warnings = [w for w in warning_words if w in text_lower]
        
        if found_warnings:
            explanation['warnings'] = [
                f"Contains attention-grabbing words: {', '.join(found_warnings)}"
            ]
        
        return explanation


def analyze_text_patterns(text):
    """
    Analyze text for common fake news patterns
    
    Args:
        text (str): News text
        
    Returns:
        dict: Pattern analysis
    """
    patterns = {
        'excessive_caps': sum(1 for c in text if c.isupper()) / max(len(text), 1),
        'excessive_punctuation': text.count('!') + text.count('?'),
        'clickbait_words': 0,
        'credibility_score': 100
    }
    
    # Clickbait indicators
    clickbait_words = [
        'shocking', 'unbelievable', 'you won\'t believe',
        'click here', 'must see', 'breaking', 'urgent',
        'secret', 'revealed', 'exposed'
    ]
    
    text_lower = text.lower()
    patterns['clickbait_words'] = sum(
        1 for word in clickbait_words if word in text_lower
    )
    
    # Calculate credibility score
    if patterns['excessive_caps'] > 0.3:
        patterns['credibility_score'] -= 20
    
    if patterns['excessive_punctuation'] > 3:
        patterns['credibility_score'] -= 15
    
    if patterns['clickbait_words'] > 2:
        patterns['credibility_score'] -= 30
    
    patterns['credibility_score'] = max(0, patterns['credibility_score'])
    
    return patterns


if __name__ == "__main__":
    # Test pattern analysis
    test_texts = [
        "Scientists announce breakthrough in renewable energy",
        "SHOCKING!!! You WON'T BELIEVE what happened!!! CLICK HERE!!!"
    ]
    
    for text in test_texts:
        print(f"\nText: {text}")
        patterns = analyze_text_patterns(text)
        print(f"Credibility Score: {patterns['credibility_score']}/100")
        print(f"Clickbait Words: {patterns['clickbait_words']}")
