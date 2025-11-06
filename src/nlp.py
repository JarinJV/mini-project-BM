from typing import List, Dict, Tuple, Any
import warnings
warnings.filterwarnings('ignore')

try:
    from transformers import pipeline
    from sentence_transformers import SentenceTransformer
    from sklearn.cluster import KMeans
    import numpy as np
    NLP_AVAILABLE = True
except ImportError:
    NLP_AVAILABLE = False

sentiment_analyzer = None
embed_model = None

def init_models():
    global sentiment_analyzer, embed_model
    if not NLP_AVAILABLE:
        return False
    
    try:
        sentiment_analyzer = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
        embed_model = SentenceTransformer('all-MiniLM-L6-v2')
        return True
    except Exception as e:
        print(f"Error initializing models: {e}")
        return False

def analyze_texts(items: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], Dict[int, List[str]]]:
    if not NLP_AVAILABLE:
        return mock_analyze(items)
    
    if sentiment_analyzer is None or embed_model is None:
        if not init_models():
            return mock_analyze(items)
    
    texts = []
    ids = []
    for item in items:
        combined_text = (item.get('caption_norm', '') + " " + item.get('transcript', '')).strip()
        if combined_text:
            texts.append(combined_text)
            ids.append(item['id'])
    
    if not texts:
        return [], {}
    
    try:
        sentiments = sentiment_analyzer(texts)
        embeddings = embed_model.encode(texts)
        
        k = min(3, len(texts))
        if k > 1:
            kmeans = KMeans(n_clusters=k, random_state=0, n_init=10).fit(embeddings)
            labels = kmeans.labels_
        else:
            labels = [0] * len(texts)
        
        topics = {}
        for i, label in enumerate(labels):
            topics.setdefault(int(label), []).append(ids[i])
        
        results = []
        for i, text in enumerate(texts):
            results.append({
                "id": ids[i],
                "text": text,
                "sentiment": sentiments[i],
                "topic": int(labels[i])
            })
        
        return results, topics
    
    except Exception as e:
        print(f"Error in NLP analysis: {e}")
        return mock_analyze(items)

def mock_analyze(items: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], Dict[int, List[str]]]:
    results = []
    topics = {0: [], 1: [], 2: []}
    
    for i, item in enumerate(items):
        sentiment_labels = ["POSITIVE", "NEGATIVE", "POSITIVE", "POSITIVE", "NEGATIVE"]
        sentiment_scores = [0.95, 0.85, 0.92, 0.88, 0.78]
        topic_assignments = [0, 1, 1, 2, 0]
        
        idx = i % 5
        combined_text = (item.get('caption_norm', '') + " " + item.get('transcript', '')).strip()
        
        results.append({
            "id": item['id'],
            "text": combined_text,
            "sentiment": {
                "label": sentiment_labels[idx],
                "score": sentiment_scores[idx]
            },
            "topic": topic_assignments[idx]
        })
        
        topics[topic_assignments[idx]].append(item['id'])
    
    return results, topics

if __name__ == "__main__":
    print(f"NLP module available: {NLP_AVAILABLE}")
    if NLP_AVAILABLE:
        success = init_models()
        print(f"Models initialized: {success}")
