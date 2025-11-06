import json
import os
import re
from typing import List, Dict, Any

DATA_DIR = "data/"

def normalize_caption(caption: str) -> str:
    if not caption:
        return ""
    caption = re.sub(r"http\S+", "", caption)
    caption = caption.strip()
    return caption.lower()

def extract_hashtags(caption: str) -> List[str]:
    if not caption:
        return []
    return re.findall(r"#(\w+)", caption)

def load_manifest(path: str = "data/sample_manifest.json") -> List[Dict[str, Any]]:
    if not os.path.exists(path):
        return []
    
    with open(path, 'r') as f:
        items = json.load(f)
    
    for item in items:
        item['caption_norm'] = normalize_caption(item.get('caption', ''))
        item['hashtags'] = extract_hashtags(item.get('caption', ''))
    
    return items

def save_manifest(items: List[Dict[str, Any]], path: str = "data/sample_manifest.json"):
    with open(path, 'w') as f:
        json.dump(items, f, indent=2)

if __name__ == "__main__":
    items = load_manifest()
    print(f"Loaded {len(items)} items")
    for item in items:
        print(f"  {item['id']}: {item['type']} - {item.get('caption', '')[:50]}")
