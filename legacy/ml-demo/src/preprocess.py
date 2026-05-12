"""
Data Preprocessing Module
Handles text cleaning and NLP preprocessing
"""

import re
import string
import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Download required NLTK data
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)


class TextPreprocessor:
    """Handles all text preprocessing operations"""
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
    
    def clean_text(self, text):
        """
        Clean and preprocess text data
        
        Args:
            text (str): Raw text input
            
        Returns:
            str: Cleaned text
        """
        if pd.isna(text):
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove mentions and hashtags
        text = re.sub(r'@\w+|#\w+', '', text)
        
        # Remove punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))
        
        # Remove numbers
        text = re.sub(r'\d+', '', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def remove_stopwords(self, text):
        """
        Remove stopwords from text
        
        Args:
            text (str): Input text
            
        Returns:
            str: Text without stopwords
        """
        tokens = text.split()
        filtered_tokens = [word for word in tokens if word not in self.stop_words]
        return ' '.join(filtered_tokens)
    
    def preprocess(self, text, remove_stops=True):
        """
        Complete preprocessing pipeline
        
        Args:
            text (str): Raw text
            remove_stops (bool): Whether to remove stopwords
            
        Returns:
            str: Fully preprocessed text
        """
        text = self.clean_text(text)
        if remove_stops:
            text = self.remove_stopwords(text)
        return text
    
    def preprocess_dataframe(self, df, text_column='text', remove_stops=True):
        """
        Preprocess entire dataframe
        
        Args:
            df (pd.DataFrame): Input dataframe
            text_column (str): Name of text column
            remove_stops (bool): Whether to remove stopwords
            
        Returns:
            pd.DataFrame: Dataframe with cleaned text
        """
        df = df.copy()
        df['cleaned_text'] = df[text_column].apply(
            lambda x: self.preprocess(x, remove_stops)
        )
        return df


def load_and_preprocess_data(filepath, text_column='text', label_column='label'):
    """
    Load and preprocess dataset
    
    Args:
        filepath (str): Path to CSV file
        text_column (str): Name of text column
        label_column (str): Name of label column
        
    Returns:
        tuple: (X, y) preprocessed features and labels
    """
    # Load data
    df = pd.read_csv(filepath)
    
    # Handle missing values
    df = df.dropna(subset=[text_column, label_column])
    
    # Preprocess text
    preprocessor = TextPreprocessor()
    df = preprocessor.preprocess_dataframe(df, text_column)
    
    X = df['cleaned_text']
    y = df[label_column]
    
    return X, y


if __name__ == "__main__":
    # Test preprocessing
    sample_text = "BREAKING NEWS!!! Visit http://fake-news.com for more info. #FakeNews @user123"
    preprocessor = TextPreprocessor()
    cleaned = preprocessor.preprocess(sample_text)
    print(f"Original: {sample_text}")
    print(f"Cleaned: {cleaned}")
