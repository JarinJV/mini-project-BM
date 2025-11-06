import sys
from datetime import datetime
from ingest import load_manifest
from transcribe import transcribe_audio, mock_transcribe
from nlp import analyze_texts
from db import init_db, ContentItem

def process_data(use_mock_transcripts=True):
    print("=== ReelSense Data Processing Pipeline ===\n")
    
    print("Step 1: Loading manifest...")
    items = load_manifest()
    if not items:
        print("No items found in manifest. Please create data/sample_manifest.json")
        return
    print(f"Loaded {len(items)} items\n")
    
    print("Step 2: Processing transcripts for reels...")
    for item in items:
        if item['type'] == 'reel':
            if use_mock_transcripts:
                item['transcript'] = mock_transcribe(item['id'])
                print(f"  {item['id']}: Mock transcript generated")
            else:
                audio_path = item.get('audio_path', '')
                if audio_path:
                    item['transcript'] = transcribe_audio(audio_path)
                    print(f"  {item['id']}: Transcribed from {audio_path}")
                else:
                    item['transcript'] = ""
                    print(f"  {item['id']}: No audio path provided")
        else:
            item['transcript'] = ""
    print()
    
    print("Step 3: Running NLP analysis (sentiment & topic extraction)...")
    results, topics = analyze_texts(items)
    print(f"Analyzed {len(results)} items")
    print(f"Identified {len(topics)} topic clusters\n")
    
    print("Step 4: Storing results in database...")
    session = init_db()
    
    for result in results:
        item = next((x for x in items if x['id'] == result['id']), None)
        if not item:
            continue
        
        row = ContentItem(
            id=result['id'],
            type=item['type'],
            timestamp=datetime.fromisoformat(item['timestamp']),
            caption=item.get('caption', ''),
            caption_norm=item.get('caption_norm', ''),
            transcript=item.get('transcript', ''),
            sentiment_label=result['sentiment']['label'],
            sentiment_score=float(result['sentiment'].get('score', 0.0)),
            topic=result['topic'],
            hashtags=','.join(item.get('hashtags', []))
        )
        session.merge(row)
    
    session.commit()
    print(f"Stored {len(results)} items in database\n")
    
    print("=== Processing Complete ===")
    print(f"\nSummary:")
    print(f"  Total items: {len(items)}")
    print(f"  Reels: {sum(1 for i in items if i['type'] == 'reel')}")
    print(f"  Posts: {sum(1 for i in items if i['type'] == 'post')}")
    print(f"  Topics identified: {len(topics)}")
    
    for topic_id, item_ids in topics.items():
        print(f"    Topic {topic_id}: {len(item_ids)} items")

if __name__ == "__main__":
    use_mock = True
    if len(sys.argv) > 1 and sys.argv[1] == "--real":
        use_mock = False
    
    process_data(use_mock_transcripts=use_mock)
