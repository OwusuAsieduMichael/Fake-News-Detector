# 🚀 Get Started in 5 Minutes

## Option 1: Automated Setup (Recommended)

### Single Command Setup
```bash
cd fake-news-detector
python quickstart.py
```

This will automatically:
1. ✅ Check Python version
2. ✅ Install all dependencies
3. ✅ Download NLTK data
4. ✅ Train all models
5. ✅ Run tests
6. ✅ Show you what to do next

**That's it! Your system is ready to use.**

---

## Option 2: Manual Setup

### Step 1: Install Dependencies (1 minute)
```bash
cd fake-news-detector
pip install -r requirements.txt
```

### Step 2: Train Models (2 minutes)
```bash
python src/train.py
```

You'll see output like:
```
Creating sample dataset...
Training LOGISTIC model...
Training completed!

MODEL EVALUATION - LOGISTIC
Accuracy:  0.9200
Precision: 0.9100
Recall:    0.8900
F1-Score:  0.9100
```

### Step 3: Start the API (30 seconds)
```bash
uvicorn api.main:app --reload
```

You'll see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
✅ Model loaded successfully!
```

### Step 4: Test It! (1 minute)

**Option A: Use the Web UI**
- Open `frontend/index.html` in your browser
- Paste a news article
- Click "Analyze News"
- See the result!

**Option B: Use the API**
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"text": "Scientists announce breakthrough in renewable energy technology"}'
```

**Option C: Use Python**
```python
import requests

response = requests.post(
    "http://localhost:8000/predict",
    json={"text": "Your news article here"}
)

print(response.json())
```

---

## 🎯 What You Can Do Now

### 1. Basic Prediction
```bash
# Start API
uvicorn api.main:app --reload

# Test prediction
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"text": "Breaking news: Scientists discover cure for cancer"}'
```

### 2. Advanced Features (Explainable AI)
```bash
# Start advanced API
uvicorn api.advanced_main:app --reload

# Get explanation
curl -X POST "http://localhost:8000/explain" \
  -H "Content-Type: application/json" \
  -d '{"text": "SHOCKING: You won'\''t believe what happened!!!"}'
```

### 3. Check URL Credibility
```bash
curl -X POST "http://localhost:8000/check-url" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.bbc.com/news/article"}'
```

### 4. Batch Predictions
```bash
curl -X POST "http://localhost:8000/batch-predict" \
  -H "Content-Type: application/json" \
  -d '["News article 1", "News article 2", "News article 3"]'
```

---

## 📚 Next Steps

### Learn More
1. **Read the docs**: Open http://localhost:8000/docs
2. **Try examples**: Use the frontend UI
3. **Run tests**: `python test_api.py`
4. **Explore code**: Check out `src/` directory

### Customize
1. **Use your own data**: Replace `data/sample_news.csv`
2. **Tune models**: Edit `src/train.py`
3. **Add features**: Extend `src/` modules
4. **Customize UI**: Edit `frontend/index.html`

### Deploy
1. **Docker**: `docker-compose up`
2. **Render**: Push to GitHub, connect to Render
3. **Railway**: `railway up`
4. **Cloud**: Use provided Dockerfile

---

## 🔧 Troubleshooting

### Issue: "Module not found"
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: "Model not loaded"
**Solution**: Train the model first
```bash
python src/train.py
```

### Issue: "NLTK data not found"
**Solution**: Download NLTK data
```python
import nltk
nltk.download('stopwords')
nltk.download('punkt')
```

### Issue: "Port already in use"
**Solution**: Use a different port
```bash
uvicorn api.main:app --port 8001
```

### Issue: "CORS error in browser"
**Solution**: CORS is already enabled. Make sure API is running.

---

## 💡 Quick Tips

### Tip 1: View API Documentation
Open http://localhost:8000/docs for interactive API documentation

### Tip 2: Use the Frontend
The frontend (`frontend/index.html`) is the easiest way to test

### Tip 3: Check Health
```bash
curl http://localhost:8000/health
```

### Tip 4: Run All Tests
```bash
python test_api.py
```

### Tip 5: Use Advanced API
For explainable AI features, use `api/advanced_main.py` instead of `api/main.py`

---

## 📖 Documentation

- **[README.md](README.md)** - Project overview
- **[USAGE_GUIDE.md](USAGE_GUIDE.md)** - Detailed usage instructions
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Complete project details
- **[SYSTEM_ARCHITECTURE.md](SYSTEM_ARCHITECTURE.md)** - Technical architecture
- **[COMPLETION_CHECKLIST.md](COMPLETION_CHECKLIST.md)** - Feature checklist

---

## 🎓 Example Use Cases

### Use Case 1: Verify News Article
```python
import requests

article = """
Scientists at MIT have announced a breakthrough in renewable 
energy technology that could revolutionize solar power efficiency.
"""

response = requests.post(
    "http://localhost:8000/predict",
    json={"text": article}
)

result = response.json()
print(f"This article is: {result['prediction']}")
print(f"Confidence: {result['confidence']:.2%}")
```

### Use Case 2: Check Multiple Articles
```python
articles = [
    "Breaking: New study shows benefits of exercise",
    "SHOCKING: Aliens invade Earth!!!",
    "Local community raises funds for charity"
]

response = requests.post(
    "http://localhost:8000/batch-predict",
    json=articles
)

for i, pred in enumerate(response.json()['predictions']):
    print(f"{i+1}. {pred['prediction']} ({pred['confidence']:.2%})")
```

### Use Case 3: Get Explanation
```python
response = requests.post(
    "http://localhost:8000/explain",
    json={"text": "You won't believe what happened next!!!"}
)

explanation = response.json()
print("Reasons:")
for reason in explanation['explanation']['reasons']:
    print(f"  - {reason}")
```

---

## 🚀 Ready to Go!

Your Fake News Detection System is now ready to use!

**Quick Start Checklist:**
- [ ] Dependencies installed
- [ ] Models trained
- [ ] API running
- [ ] Frontend tested
- [ ] API tested

**What's Next?**
1. Try the examples above
2. Read the documentation
3. Customize for your needs
4. Deploy to production
5. Share your results!

---

**Need Help?**
- Check [USAGE_GUIDE.md](USAGE_GUIDE.md) for detailed instructions
- Review [SYSTEM_ARCHITECTURE.md](SYSTEM_ARCHITECTURE.md) for technical details
- Open http://localhost:8000/docs for API documentation

**Happy Detecting! 🔍**
