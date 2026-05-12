# AI model architecture

## Pipeline overview

```mermaid
flowchart LR
  In[Normalized content] --> LD[Language detection]
  LD --> CE[Claim extraction]
  CE --> NER[Entity recognition]
  CE --> PAT[Pattern detectors]
  In --> IMG[Image branch]
  In --> VID[Video branch]
  CE --> EMB[Sentence embeddings]
  EMB --> XVER[Cross-verification retrieval]
  IMG --> PHASH[Perceptual hash]
  IMG --> REV[Reverse image search]
  VID --> DF[Deepfake ensemble]
  CE --> FUSE[Trust feature fusion]
  NER --> FUSE
  PAT --> FUSE
  XVER --> FUSE
  PHASH --> FUSE
  REV --> FUSE
  DF --> FUSE
  FUSE --> CAL[Calibrated classifier]
  CAL --> OUT[Scores and reason codes]
```

## NLP service (`ai/nlp-service`)

| Stage | Stack | Notes |
|-------|-------|-------|
| Language ID | FastText or CLD3 | Routes to language-specific pipelines |
| Claim extraction | Hugging Face encoder-decoder / span QA | One or more atomic claims per document |
| NER | spaCy + custom Ghana gazetteer | Persons, institutions, places, currencies |
| Sentiment / manipulation | Transformer classifier | Clickbait, urgency, fear appeals |
| Embeddings | Multilingual sentence model | Retrieval for verification service |

Supported languages: English, Twi, Ga, Ewe, Hausa, Ghanaian Pidgin. Low-resource languages use shared embedding space with human-in-the-loop validation samples.

Outputs are versioned JSON schemas consumed by `trust-score-service`.

## Image forensics (`ai/image-forensics-service`)

- Error Level Analysis and metadata consistency checks
- pHash / dHash for near-duplicate detection against corpus
- Orchestration adapters for Google Reverse Image Search and TinEye (API keys in secrets manager)
- Screenshot UI boundary heuristics for fake “announcement” graphics

## Deepfake service (`ai/deepfake-service`)

- Frame-level face consistency scoring
- Lip-sync anomaly detection
- Audio cloning detector on extracted soundtrack
- Returns `deepfake_risk` 0–1 with explainable sub-scores (not a standalone public verdict)

## Training and governance

- Model registry (MLflow or cloud equivalent) with immutable bundles: weights, tokenizer, calibration, policy mapping
- Bias and political sensitivity evaluation suites before promotion
- Shadow mode for new bundles; promotion requires analyst agreement rate above threshold on gold set
- No automatic `verified_false` on breaking news without policy gate (implemented in Java trust engine, not in model head)

## Hardware

- CPU inference for NLP baseline; GPU node pools for deepfake and large transformer batches
- Autoscaling on queue depth from Kafka consumer lag
