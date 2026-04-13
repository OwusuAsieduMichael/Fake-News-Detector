# 🏗️ System Architecture - Fake News Detection System

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER INTERFACES                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │   Web UI     │  │  Mobile App  │  │   Browser    │              │
│  │ (HTML/CSS/JS)│  │   (Future)   │  │  Extension   │              │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘              │
│         │                  │                  │                       │
│         └──────────────────┴──────────────────┘                      │
│                            │                                          │
└────────────────────────────┼──────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         API LAYER (FastAPI)                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │  Basic API (main.py)                                        │    │
│  │  • POST /predict          • GET /health                     │    │
│  │  • POST /batch-predict    • GET /model-info                 │    │
│  └────────────────────────────────────────────────────────────┘    │
│                                                                       │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │  Advanced API (advanced_main.py)                            │    │
│  │  • POST /advanced-predict  • POST /explain                  │    │
│  │  • POST /check-url         • POST /analyze-patterns         │    │
│  └────────────────────────────────────────────────────────────┘    │
│                                                                       │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      BUSINESS LOGIC LAYER                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │  Predictor   │  │  Explainer   │  │ URL Checker  │              │
│  │  (predict.py)│  │(explainer.py)│  │(url_checker) │              │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘              │
│         │                  │                  │                       │
│         └──────────────────┴──────────────────┘                      │
│                            │                                          │
└────────────────────────────┼──────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      ML PIPELINE LAYER                               │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │  1. Text Preprocessing (preprocess.py)                      │    │
│  │     • Lowercasing          • Stopword removal               │    │
│  │     • Punctuation removal  • URL/email removal              │    │
│  │     • Tokenization         • Whitespace normalization       │    │
│  └────────────────────────────────────────────────────────────┘    │
│                            │                                          │
│                            ▼                                          │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │  2. Feature Engineering                                     │    │
│  │     • TF-IDF Vectorization (5000 features)                  │    │
│  │     • N-gram extraction (unigrams + bigrams)                │    │
│  │     • Feature scaling                                       │    │
│  └────────────────────────────────────────────────────────────┘    │
│                            │                                          │
│                            ▼                                          │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │  3. Model Training & Evaluation (train.py)                  │    │
│  │     • Logistic Regression  • Naive Bayes  • SVM             │    │
│  │     • Cross-validation     • Hyperparameter tuning          │    │
│  │     • Performance metrics  • Model serialization            │    │
│  └────────────────────────────────────────────────────────────┘    │
│                                                                       │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      DATA & MODEL STORAGE                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │   Datasets   │  │    Models    │  │  Vectorizers │              │
│  │   (CSV)      │  │    (.pkl)    │  │    (.pkl)    │              │
│  │              │  │              │  │              │              │
│  │ • Training   │  │ • Logistic   │  │ • TF-IDF     │              │
│  │ • Testing    │  │ • NaiveBayes │  │ • Vocabulary │              │
│  │ • Validation │  │ • SVM        │  │ • IDF scores │              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

### Training Phase
```
┌─────────────┐
│  Raw Data   │
│   (CSV)     │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│  Preprocessing  │
│  • Clean text   │
│  • Remove stops │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Feature Extract │
│  • TF-IDF       │
│  • Vectorize    │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Train/Test Split│
│   (80/20)       │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│  Model Training │
│  • Fit models   │
│  • Evaluate     │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│  Save Models    │
│  • model.pkl    │
│  • vectorizer   │
└─────────────────┘
```

### Prediction Phase
```
┌─────────────┐
│  User Input │
│  (Raw Text) │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│  Preprocessing  │
│  • Clean text   │
│  • Normalize    │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│  Vectorization  │
│  • Load TF-IDF  │
│  • Transform    │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│   Prediction    │
│  • Load model   │
│  • Classify     │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│  Post-Process   │
│  • Confidence   │
│  • Explanation  │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│  Return Result  │
│  • REAL/FAKE    │
│  • Confidence % │
└─────────────────┘
```

## Component Details

### 1. Preprocessing Module (`preprocess.py`)
**Purpose**: Clean and normalize text data

**Input**: Raw text string
**Output**: Cleaned, tokenized text

**Operations**:
- Convert to lowercase
- Remove URLs, emails, mentions
- Remove punctuation and numbers
- Remove stopwords
- Normalize whitespace

**Dependencies**: NLTK, Regex

---

### 2. Training Module (`train.py`)
**Purpose**: Train and evaluate ML models

**Input**: Preprocessed text + labels
**Output**: Trained models + metrics

**Models**:
- Logistic Regression (baseline)
- Naive Bayes (probabilistic)
- SVM (margin-based)

**Metrics**:
- Accuracy, Precision, Recall, F1-Score
- Confusion Matrix
- Classification Report

**Dependencies**: Scikit-learn, Pandas

---

### 3. Prediction Module (`predict.py`)
**Purpose**: Make predictions on new text

**Input**: Raw text
**Output**: Prediction + confidence

**Process**:
1. Load saved model & vectorizer
2. Preprocess input text
3. Vectorize using TF-IDF
4. Predict using model
5. Calculate confidence score
6. Return result

**Dependencies**: Joblib, NumPy

---

### 4. Explainer Module (`explainer.py`)
**Purpose**: Explain model predictions

**Input**: Text + prediction
**Output**: Explanation + feature importance

**Features**:
- Top influential words
- Fake/Real indicators
- Pattern analysis
- Credibility scoring

**Dependencies**: NumPy, Scikit-learn

---

### 5. URL Checker Module (`url_checker.py`)
**Purpose**: Verify news source credibility

**Input**: URL or text with URLs
**Output**: Credibility score + warnings

**Checks**:
- Trusted domain database
- HTTPS verification
- Suspicious patterns
- Domain age (future)

**Dependencies**: urllib, regex

---

### 6. API Layer (`api/main.py`, `api/advanced_main.py`)
**Purpose**: Expose ML models as REST API

**Framework**: FastAPI
**Features**:
- Request validation (Pydantic)
- Error handling
- CORS support
- Auto-generated docs
- Health checks

**Endpoints**:
- Basic: predict, batch-predict
- Advanced: explain, check-url, analyze-patterns

**Dependencies**: FastAPI, Uvicorn

---

## Deployment Architecture

### Local Development
```
┌──────────────┐
│  Developer   │
│   Machine    │
├──────────────┤
│  Python 3.8+ │
│  Uvicorn     │
│  Port 8000   │
└──────────────┘
```

### Docker Container
```
┌─────────────────────────┐
│   Docker Container      │
├─────────────────────────┤
│  • Python 3.9 slim      │
│  • App code             │
│  • Trained models       │
│  • Dependencies         │
│  • Uvicorn server       │
└─────────────────────────┘
```

### Cloud Deployment (Render/Railway)
```
┌─────────────────────────────────────┐
│         Cloud Platform              │
├─────────────────────────────────────┤
│  ┌───────────────────────────────┐ │
│  │   Load Balancer               │ │
│  └────────────┬──────────────────┘ │
│               │                     │
│  ┌────────────▼──────────────────┐ │
│  │   Container Instance(s)       │ │
│  │   • FastAPI app               │ │
│  │   • ML models                 │ │
│  │   • Auto-scaling              │ │
│  └───────────────────────────────┘ │
│                                     │
│  ┌───────────────────────────────┐ │
│  │   Persistent Storage          │ │
│  │   • Models                    │ │
│  │   • Logs                      │ │
│  └───────────────────────────────┘ │
└─────────────────────────────────────┘
```

## Security Considerations

### Input Validation
- Text length limits (min 10 chars)
- Batch size limits (max 100)
- Request rate limiting (future)
- Input sanitization

### Model Security
- Model files stored securely
- No model retraining via API
- Read-only model access
- Version control for models

### API Security
- CORS configuration
- HTTPS in production
- API key authentication (future)
- Request logging

## Performance Optimization

### Caching Strategy
```
┌─────────────┐
│   Request   │
└──────┬──────┘
       │
       ▼
┌─────────────┐    Cache Hit
│   Cache     │────────────────► Return Result
│   Layer     │
└──────┬──────┘
       │ Cache Miss
       ▼
┌─────────────┐
│   Model     │
│ Prediction  │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Update Cache│
└──────┬──────┘
       │
       ▼
┌─────────────┐
│Return Result│
└─────────────┘
```

### Model Loading
- Load models on startup (not per request)
- Keep models in memory
- Lazy loading for advanced features

### Batch Processing
- Process multiple texts in parallel
- Vectorize batch at once
- Return all results together

## Scalability

### Horizontal Scaling
```
┌──────────────┐
│Load Balancer │
└──────┬───────┘
       │
   ┌───┴───┬───────┬───────┐
   │       │       │       │
   ▼       ▼       ▼       ▼
┌────┐  ┌────┐  ┌────┐  ┌────┐
│API │  │API │  │API │  │API │
│ 1  │  │ 2  │  │ 3  │  │ N  │
└────┘  └────┘  └────┘  └────┘
```

### Vertical Scaling
- Increase CPU for faster inference
- Increase RAM for larger models
- GPU support for deep learning models

## Monitoring & Logging

### Metrics to Track
- Request count
- Response time
- Prediction accuracy
- Error rate
- Model confidence distribution

### Logging Strategy
- Request/response logging
- Error logging
- Performance logging
- Audit logging

## Future Enhancements

### Phase 2
- Real-time news scraping
- User feedback loop
- Model retraining pipeline
- A/B testing framework

### Phase 3
- Deep learning models (BERT)
- Multi-language support
- Image/video analysis
- Social media integration

### Phase 4
- Mobile apps (iOS/Android)
- Browser extensions
- WhatsApp/Telegram bots
- Enterprise features

---

**Architecture Version**: 1.0
**Last Updated**: April 2026
**Status**: Production Ready ✅
