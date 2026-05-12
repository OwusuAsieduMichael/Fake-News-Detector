# 📖 Complete Usage Guide - Fake News Detection System

## 🚀 Quick Start (5 Minutes)

### Step 1: Install Dependencies
```bash
cd fake-news-detector
pip install -r requirements.txt
```

### Step 2: Train the Model
```bash
python src/train.py
```
This will:
- Create a sample dataset
- Train 3 models (Logistic Regression, Naive Bayes, SVM)
- Save models to `models/` directory
- Display evaluation metrics

### Step 3: Start the API
```bash
uvicorn api.main:app --reload
```
API will be available at: http://localhost:8000

### Step 4: Open the Frontend
Open `frontend/index.html` in your browser or use:
```bash
# Windows
start frontend/index.html

# Mac/Linux
open frontend/index.html
```

---

## 📊 Using Your Own Dataset

### Dataset Format
Your CSV file should have these columns:
- `text`: News article or headline
- `label`: 0 for FAKE, 1 for REAL

Example:
```csv
text,label
"Scientists discover new cancer treatment",1
"SHOCKING: Aliens invade Earth!!!",0
```

### Training with Custom Data
```python
from src.train import FakeNewsDetector
from src.preprocess import TextPreprocessor
import pandas as pd

# Load your data
df = pd.read_csv('your_dataset.csv')

# Preprocess
preprocessor = TextPreprocessor()
df = preprocessor.preprocess_dataframe(df, 'text')

# Train
detector = FakeNewsDetector(model_type='logistic')
X_train, X_test, y_train, y_test = detector.prepare_data(
    df['cleaned_text'], 
    df['label']
)

detector.train(X_train, y_train)
detector.evaluate(X_test, y_test)
detector.save_model()
```

---

## 🔌 API Usage

### 1. Health Check
```bash
curl http://localhost:8000/health
```

### 2. Single Prediction
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Scientists announce breakthrough in renewable energy"
  }'
```

Response:
```json
{
  "prediction": "REAL",
  "confidence": 0.8542,
  "label": 1,
  "timestamp": "2026-04-13T10:30:00"
}
```

### 3. Batch Prediction
```bash
curl -X POST "http://localhost:8000/batch-predict" \
  -H "Content-Type: application/json" \
  -d '[
    "Breaking news: Scientists discover cure",
    "SHOCKING: Click here for free money!!!"
  ]'
```

### 4. Model Information
```bash
curl http://localhost:8000/model-info
```

---

## 🐍 Python Integration

```python
import requests

# API endpoint
API_URL = "http://localhost:8000/predict"

# News text to check
news_text = "Scientists announce breakthrough in renewable energy technology"

# Make prediction
response = requests.post(
    API_URL,
    json={"text": news_text}
)

result = response.json()
print(f"Prediction: {result['prediction']}")
print(f"Confidence: {result['confidence']:.2%}")
```

---

## 📈 Model Comparison

Train and compare multiple models:

```python
from src.train import FakeNewsDetector

models = ['logistic', 'naive_bayes', 'svm']
results = {}

for model_type in models:
    detector = FakeNewsDetector(model_type=model_type)
    detector.train(X_train, y_train)
    metrics = detector.evaluate(X_test, y_test)
    results[model_type] = metrics
    
# Compare results
for model, metrics in results.items():
    print(f"{model}: F1-Score = {metrics['f1_score']:.4f}")
```

---

## 🌐 Deployment Options

### Option 1: Render (Free)
1. Create `render.yaml`:
```yaml
services:
  - type: web
    name: fake-news-api
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn api.main:app --host 0.0.0.0 --port $PORT
```

2. Push to GitHub
3. Connect to Render
4. Deploy!

### Option 2: Railway
```bash
railway login
railway init
railway up
```

### Option 3: Docker
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t fake-news-detector .
docker run -p 8000:8000 fake-news-detector
```

---

## 🧪 Testing

### Test Preprocessing
```python
from src.preprocess import TextPreprocessor

preprocessor = TextPreprocessor()
text = "BREAKING NEWS!!! Visit http://fake.com #FakeNews"
cleaned = preprocessor.preprocess(text)
print(cleaned)  # Output: "breaking news visit"
```

### Test Prediction
```python
from src.predict import NewsPredictor

predictor = NewsPredictor(
    model_path='models/logistic_model.pkl',
    vectorizer_path='models/vectorizer.pkl'
)

result = predictor.predict("Your news text here")
print(result)
```

---

## 📊 Recommended Datasets

1. **Kaggle Fake News Dataset**
   - URL: https://www.kaggle.com/c/fake-news/data
   - Size: 20,000+ articles

2. **LIAR Dataset**
   - URL: https://www.cs.ucsb.edu/~william/data/liar_dataset.zip
   - Size: 12,800+ statements

3. **FakeNewsNet**
   - URL: https://github.com/KaiDMML/FakeNewsNet
   - Size: 23,000+ articles

---

## 🔧 Troubleshooting

### Issue: Model not loading
**Solution**: Train the model first
```bash
python src/train.py
```

### Issue: NLTK data not found
**Solution**: Download NLTK data
```python
import nltk
nltk.download('stopwords')
nltk.download('punkt')
```

### Issue: API CORS errors
**Solution**: CORS is already enabled in the API. Check if API is running.

### Issue: Low accuracy
**Solution**: 
- Use larger dataset (1000+ samples)
- Try different models
- Tune hyperparameters
- Add more features (n-grams, word embeddings)

---

## 🎯 Performance Optimization

### 1. Increase TF-IDF Features
```python
vectorizer = TfidfVectorizer(
    max_features=10000,  # Increase from 5000
    ngram_range=(1, 3)   # Add trigrams
)
```

### 2. Hyperparameter Tuning
```python
from sklearn.model_selection import GridSearchCV

param_grid = {
    'C': [0.1, 1, 10],
    'max_iter': [1000, 2000]
}

grid_search = GridSearchCV(
    LogisticRegression(),
    param_grid,
    cv=5
)
grid_search.fit(X_train, y_train)
```

### 3. Use Word Embeddings
```python
# Upgrade to Word2Vec or BERT embeddings
# See advanced implementation in notebooks/
```

---

## 📞 Support

For issues or questions:
1. Check this guide
2. Review API docs at http://localhost:8000/docs
3. Check logs for error messages

---

## 🎓 Next Steps

1. ✅ Train model with larger dataset
2. ✅ Deploy API to cloud
3. ✅ Add more features (URL checker, topic classification)
4. ✅ Integrate with WhatsApp/Telegram bot
5. ✅ Add explainable AI features
6. ✅ Build mobile app integration

Happy detecting! 🔍
