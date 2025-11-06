import os
from openai import OpenAI

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

openai_client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None

def transcribe_audio(audio_file_path: str) -> str:
    if not openai_client:
        return "[Transcription unavailable: OpenAI API key not configured]"
    
    if not os.path.exists(audio_file_path):
        return "[Audio file not found]"
    
    try:
        with open(audio_file_path, "rb") as audio_file:
            response = openai_client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file
            )
        return response.text
    except Exception as e:
        return f"[Transcription error: {str(e)}]"

def mock_transcribe(item_id: str) -> str:
    transcripts = {
        "reel-01": "This is an amazing hike through the mountains. The views are absolutely breathtaking!",
        "reel-02": "Let me show you my morning routine for staying productive and focused.",
        "reel-03": "Here are my top three productivity tips that changed my life this year.",
        "reel-04": "Just discovered this hidden gem cafe in the city. The coffee is incredible!",
        "reel-05": "Quick tutorial on how to build better habits in just 5 minutes a day.",
    }
    return transcripts.get(item_id, "")

if __name__ == "__main__":
    print("Transcription module ready")
    print(f"OpenAI client configured: {openai_client is not None}")
