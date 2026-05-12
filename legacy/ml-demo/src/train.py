"""
Model Training Module
Trains and evaluates ML models for fake news detection
"""

import os
import joblib
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, 
    f1_score, confusion_matrix, classification_report
)
from preprocess import TextPreprocessor
import warnings
warnings.filterwarnings('ignore')


class FakeNewsDetector:
    """Main class for training fake news detection models"""
    
    def __init__(self, model_type='logistic'):
        """
        Initialize detector with specified model
        
        Args:
            model_type (str): 'logistic', 'naive_bayes', or 'svm'
        """
        self.model_type = model_type
        self.vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
        self.preprocessor = TextPreprocessor()
        self.model = self._get_model(model_type)
        
    def _get_model(self, model_type):
        """Get model instance based on type"""
        models = {
            'logistic': LogisticRegression(max_iter=1000, random_state=42),
            'naive_bayes': MultinomialNB(),
            'svm': LinearSVC(random_state=42, max_iter=2000)
        }
        return models.get(model_type, models['logistic'])
    
    def prepare_data(self, X, y, test_size=0.2):
        """
        Split and prepare data for training
        
        Args:
            X: Feature data (text)
            y: Labels
            test_size (float): Test set proportion
            
        Returns:
            tuple: Train and test splits
        """
        return train_test_split(X, y, test_size=test_size, random_state=42, stratify=y)
    
    def train(self, X_train, y_train):
        """
        Train the model
        
        Args:
            X_train: Training features
            y_train: Training labels
        """
        print(f"Training {self.model_type} model...")
        
        # Transform text to TF-IDF features
        X_train_tfidf = self.vectorizer.fit_transform(X_train)
        
        # Train model
        self.model.fit(X_train_tfidf, y_train)
        
        print("Training completed!")
    
    def evaluate(self, X_test, y_test):
        """
        Evaluate model performance
        
        Args:
            X_test: Test features
            y_test: Test labels
            
        Returns:
            dict: Evaluation metrics
        """
        # Transform test data
        X_test_tfidf = self.vectorizer.transform(X_test)
        
        # Predictions
        y_pred = self.model.predict(X_test_tfidf)
        
        # Calculate metrics
        metrics = {
            'accuracy': accuracy_score(y_test, y_pred),
            'precision': precision_score(y_test, y_pred, average='weighted'),
            'recall': recall_score(y_test, y_pred, average='weighted'),
            'f1_score': f1_score(y_test, y_pred, average='weighted'),
            'confusion_matrix': confusion_matrix(y_test, y_pred)
        }
        
        # Print results
        print("\n" + "="*50)
        print(f"MODEL EVALUATION - {self.model_type.upper()}")
        print("="*50)
        print(f"Accuracy:  {metrics['accuracy']:.4f}")
        print(f"Precision: {metrics['precision']:.4f}")
        print(f"Recall:    {metrics['recall']:.4f}")
        print(f"F1-Score:  {metrics['f1_score']:.4f}")
        print("\nConfusion Matrix:")
        print(metrics['confusion_matrix'])
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred, target_names=['FAKE', 'REAL']))
        
        return metrics
    
    def predict(self, text):
        """
        Predict if news is fake or real
        
        Args:
            text (str): News text
            
        Returns:
            tuple: (prediction, confidence)
        """
        # Preprocess
        cleaned_text = self.preprocessor.preprocess(text)
        
        # Vectorize
        text_tfidf = self.vectorizer.transform([cleaned_text])
        
        # Predict
        prediction = self.model.predict(text_tfidf)[0]
        
        # Get confidence (probability)
        if hasattr(self.model, 'predict_proba'):
            confidence = self.model.predict_proba(text_tfidf)[0].max()
        elif hasattr(self.model, 'decision_function'):
            decision = self.model.decision_function(text_tfidf)[0]
            confidence = 1 / (1 + np.exp(-decision))  # Sigmoid
        else:
            confidence = 1.0
        
        return prediction, confidence
    
    def save_model(self, model_dir='models'):
        """Save trained model and vectorizer"""
        os.makedirs(model_dir, exist_ok=True)
        
        model_path = os.path.join(model_dir, f'{self.model_type}_model.pkl')
        vectorizer_path = os.path.join(model_dir, 'vectorizer.pkl')
        
        joblib.dump(self.model, model_path)
        joblib.dump(self.vectorizer, vectorizer_path)
        
        print(f"\nModel saved to {model_path}")
        print(f"Vectorizer saved to {vectorizer_path}")
    
    @classmethod
    def load_model(cls, model_type='logistic', model_dir='models'):
        """Load trained model and vectorizer"""
        detector = cls(model_type)
        
        model_path = os.path.join(model_dir, f'{model_type}_model.pkl')
        vectorizer_path = os.path.join(model_dir, 'vectorizer.pkl')
        
        detector.model = joblib.load(model_path)
        detector.vectorizer = joblib.load(vectorizer_path)
        
        return detector


def create_sample_dataset():
    """Create a sample dataset for demonstration"""
    data = {
        'text': [
            "Scientists discover new breakthrough in cancer research at major university",
            "SHOCKING: Aliens landed in New York City yesterday, government hiding truth!!!",
            "Stock market closes higher as investors react to economic data",
            "You won't believe what this celebrity did! Click here for shocking photos!",
            "Local community comes together to support families affected by natural disaster",
            "BREAKING: President secretly planning to ban all social media platforms!!!",
            "New study shows benefits of regular exercise for mental health",
            "Doctors hate this one weird trick to lose weight instantly!!!",
            "Technology company announces new product launch next quarter",
            "URGENT: Share this message or face 7 years of bad luck!!!"
        ],
        'label': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]  # 1=REAL, 0=FAKE
    }
    
    df = pd.DataFrame(data)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/sample_news.csv', index=False)
    print("Sample dataset created at data/sample_news.csv")
    return df


if __name__ == "__main__":
    # Create sample dataset
    print("Creating sample dataset...")
    df = create_sample_dataset()
    
    # Preprocess data
    print("\nPreprocessing data...")
    preprocessor = TextPreprocessor()
    df = preprocessor.preprocess_dataframe(df, 'text')
    
    X = df['cleaned_text']
    y = df['label']
    
    # Train multiple models
    models = ['logistic', 'naive_bayes', 'svm']
    
    for model_type in models:
        print(f"\n{'='*60}")
        print(f"Training {model_type.upper()} model")
        print('='*60)
        
        detector = FakeNewsDetector(model_type=model_type)
        X_train, X_test, y_train, y_test = detector.prepare_data(X, y)
        
        detector.train(X_train, y_train)
        detector.evaluate(X_test, y_test)
        detector.save_model()
    
    print("\n" + "="*60)
    print("Training completed! Models saved in 'models/' directory")
    print("="*60)
