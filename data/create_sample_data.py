import json
from datetime import datetime, timedelta

def create_sample_manifest():
    base_date = datetime(2024, 7, 1)
    
    sample_items = [
        {
            "id": "reel-01",
            "type": "reel",
            "media_url": "",
            "caption": "Hiking vibes #nature #morning #adventure",
            "timestamp": (base_date + timedelta(days=0)).isoformat()
        },
        {
            "id": "reel-02",
            "type": "reel",
            "media_url": "",
            "caption": "My morning routine for productivity #productivity #morningroutine #selfimprovement",
            "timestamp": (base_date + timedelta(days=15)).isoformat()
        },
        {
            "id": "reel-03",
            "type": "reel",
            "media_url": "",
            "caption": "Top 3 productivity tips that changed my life #tips #productivity #lifechanging",
            "timestamp": (base_date + timedelta(days=30)).isoformat()
        },
        {
            "id": "reel-04",
            "type": "reel",
            "media_url": "",
            "caption": "Found this hidden gem cafe ☕ #coffee #cafe #discover",
            "timestamp": (base_date + timedelta(days=45)).isoformat()
        },
        {
            "id": "reel-05",
            "type": "reel",
            "media_url": "",
            "caption": "Building better habits tutorial #habits #selfimprovement #tutorial",
            "timestamp": (base_date + timedelta(days=60)).isoformat()
        },
        {
            "id": "post-01",
            "type": "post",
            "media_url": "",
            "caption": "Book recommendations: must read! 📚 #books #reading #learning",
            "timestamp": (base_date + timedelta(days=10)).isoformat()
        },
        {
            "id": "post-02",
            "type": "post",
            "media_url": "",
            "caption": "Sunset at the beach was incredible today 🌅 #sunset #beach #nature",
            "timestamp": (base_date + timedelta(days=25)).isoformat()
        },
        {
            "id": "post-03",
            "type": "post",
            "media_url": "",
            "caption": "Workspace setup tour - minimalist edition #workspace #minimal #productivity",
            "timestamp": (base_date + timedelta(days=40)).isoformat()
        },
        {
            "id": "post-04",
            "type": "post",
            "media_url": "",
            "caption": "Trying out new recipe! Turned out amazing 🍝 #cooking #food #recipe",
            "timestamp": (base_date + timedelta(days=55)).isoformat()
        },
        {
            "id": "post-05",
            "type": "post",
            "media_url": "",
            "caption": "Weekly reflection: grateful for the small things #gratitude #reflection #mindfulness",
            "timestamp": (base_date + timedelta(days=70)).isoformat()
        }
    ]
    
    import os
    manifest_path = os.path.join(os.path.dirname(__file__), "sample_manifest.json")
    
    with open(manifest_path, "w") as f:
        json.dump(sample_items, f, indent=2)
    
    print(f"Created sample manifest with {len(sample_items)} items at {manifest_path}")
    return sample_items

if __name__ == "__main__":
    create_sample_manifest()
