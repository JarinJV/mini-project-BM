# 🎭 ReelSense: Behavioral Insight Engine

A behavioral insight engine that analyzes Instagram reels and posts to understand emotional patterns and behavioral trends using AI/NLP.

https://github.com/user-attachments/assets/649589a9-4611-433a-99b2-f6c6548dfa62

## 🌟 Project Overview

ReelSense processes your Instagram content history to extract:

- **Sentiment Patterns**: Identifies positive, negative, or neutral emotional tones
- **Emotion Analysis**: Detailed emotional context from captions and transcripts
- **Topic Clustering**: Automatically groups content by behavioral themes
- **Temporal Trends**: Tracks how interests and emotions evolve over time

This project demonstrates:
- End-to-end data engineering pipeline
- AI/NLP integration for behavioral analysis
- Full-stack development with modern tools
- Production-ready database design

## 🏗️ Architecture

```
┌─────────────────┐       ┌──────────────┐       ┌─────────────────┐
│ Instagram Data  │ ───▶  │ Data Parser  │ ───▶  │ PostgreSQL DB   │
│ (Manifest JSON) │       │ & Normalizer │       │ (SQLAlchemy)    │
└─────────────────┘       └──────────────┘       └─────────────────┘
                                 │
                                 ▼
                        ┌──────────────────┐
                        │ AI Processing    │
                        │ - Speech-to-Text │
                        │ - Sentiment      │
                        │ - Topic Clusters │
                        └──────────────────┘
                                 │
                                 ▼
                        ┌──────────────────┐
                        │ Streamlit        │
                        │ Dashboard        │
                        └──────────────────┘
```

## 🛠️ Tech Stack

| Layer | Technologies |
|-------|-------------|
| **Frontend** | Streamlit, Plotly |
| **Backend** | Python 3.11 |
| **AI/NLP** | HuggingFace Transformers, Sentence-Transformers, Scikit-learn |
| **Speech-to-Text** | OpenAI Whisper API |
| **Database** | PostgreSQL with SQLAlchemy ORM |
| **Data Processing** | Pandas, NLTK |

## 📁 Project Structure

```
reelsense/
├── app.py                      # Main Streamlit dashboard
├── src/
│   ├── db.py                   # Database models & connection
│   ├── ingest.py               # Data ingestion & normalization
│   ├── transcribe.py           # Audio transcription (Whisper)
│   ├── nlp.py                  # Sentiment & topic analysis
│   └── process_all.py          # Complete processing pipeline
├── data/
│   ├── sample_manifest.json    # Sample Instagram content data
│   └── create_sample_data.py   # Sample data generator
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- PostgreSQL database (automatically configured on Replit)
- OpenAI API key (for Whisper transcription)

### Setup

1. **Install Dependencies**

All dependencies are automatically managed through `pyproject.toml`.

2. **Configure Environment Variables**

The following are automatically available on Replit:
- `DATABASE_URL`: PostgreSQL connection string
- `OPENAI_API_KEY`: For Whisper API (optional for demo)

3. **Create Sample Data**

```bash
python data/create_sample_data.py
```

4. **Run the Application**

```bash
streamlit run app.py --server.port 5000
```

## 📊 Usage

### 1. Process Data

Navigate to the **Process Data** page in the dashboard and click "Run Processing Pipeline" to:
- Load content from the manifest
- Generate transcripts for video reels
- Run sentiment analysis and topic clustering
- Store results in the database

### 2. View Analysis

Explore your behavioral insights through:
- **Content Analysis**: Detailed view of each item with sentiment scores
- **Insights & Trends**: Visual analytics and topic breakdowns
- **Overview**: Project statistics and quick metrics

### 3. Add Your Own Data

Replace `data/sample_manifest.json` with your actual Instagram data export:

```json
[
  {
    "id": "unique-id",
    "type": "reel" | "post",
    "media_url": "path/to/media",
    "caption": "Your caption text",
    "timestamp": "2024-07-10T09:12:00"
  }
]
```

## 🧠 How It Works

### Data Pipeline

1. **Ingestion** (`ingest.py`)
   - Parses JSON manifest
   - Normalizes captions (removes URLs, converts to lowercase)
   - Extracts hashtags

2. **Transcription** (`transcribe.py`)
   - For reels: Extracts audio and converts speech to text using Whisper
   - Uses mock transcripts for demo mode

3. **NLP Analysis** (`nlp.py`)
   - **Sentiment**: Uses DistilBERT fine-tuned on SST-2
   - **Topics**: Sentence embeddings + K-Means clustering
   - Combines caption and transcript text for analysis

4. **Storage** (`db.py`)
   - SQLAlchemy ORM for type-safe database operations
   - PostgreSQL for production-ready persistence

5. **Visualization** (`app.py`)
   - Interactive Streamlit dashboard
   - Plotly charts for data exploration

## 🔍 Key Features

### Sentiment Analysis
Uses state-of-the-art transformer models to classify emotional tone with confidence scores.

### Topic Clustering
Automatically identifies behavioral themes using:
- Sentence embeddings (all-MiniLM-L6-v2)
- K-Means clustering for grouping similar content

### Temporal Analysis
Track how your content themes and emotions change over time with timeline visualizations.

## 📈 Example Insights

From the sample dataset, ReelSense identifies:

- **3 Topic Clusters**: Nature/Adventure, Productivity/Self-improvement, Food/Lifestyle
- **Sentiment Distribution**: 70% positive, 30% neutral/negative
- **Behavioral Trends**: Increasing focus on productivity content over time

## 🔮 Future Enhancements

- [ ] Real-time processing with file uploads
- [ ] Advanced emotion detection (joy, anger, surprise, etc.)
- [ ] Interactive word clouds for topic visualization
- [ ] Behavioral drift tracking (month-over-month changes)
- [ ] AI-generated personality summaries
- [ ] Export insights to PDF reports

## 👥 Use Cases

- **Personal Brand Analysis**: Understand your content persona
- **Content Strategy**: Identify successful themes and emotional patterns
- **Behavioral Research**: Study digital footprint and self-expression
- **Portfolio Project**: Demonstrate ML/AI engineering skills

---

**Built with ❤️ using Streamlit, OpenAI, PostgreSQL, and HuggingFace Transformers**
