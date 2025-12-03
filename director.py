import os
import sys
import pandas as pd
from dotenv import load_dotenv
import google.generativeai as genai

# 1. Setup the Director
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ Error: Missing GEMINI_API_KEY in .env")
    exit()

try:
    genai.configure(api_key=api_key)
except Exception as e:
    print(f"❌ API Key Error: {e}")
    exit()

def get_best_model():
    """Dynamically finds the best available model for your account"""
    print("🤖 Casting the perfect AI actor (Finding available models)...")
    try:
        # List all models your API key has access to
        available_models = []
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                available_models.append(m.name)
        
        # Priority list: Flash (Fast) -> Pro (Standard) -> Any
        if 'models/gemini-1.5-flash' in available_models:
            return 'models/gemini-1.5-flash'
        elif 'models/gemini-pro' in available_models:
            return 'models/gemini-pro'
        elif len(available_models) > 0:
            return available_models[0]
        else:
            return None
    except Exception as e:
        print(f"⚠️ Model List Error: {e}")
        # Fallback blindly if listing fails
        return 'models/gemini-pro'

def generate_bollywood_biopic():
    # 2. Pick the Model
    model_name = get_best_model()
    if not model_name:
        print("❌ Error: No AI models found for this API key. Check your Google AI Studio account.")
        return
        
    print(f"✅ Using Model: {model_name}")
    model = genai.GenerativeModel(model_name)

    # 3. Read the Script (CSV)
    try:
        df = pd.read_csv("my_bollywood_script.csv")
    except FileNotFoundError:
        print("❌ Error: CSV not found. Run main.py first!")
        return

    print("🎬 The Director is reading your lyrics... (Thinking)")
    
    # 4. Prepare the "Prompt"
    playlist_context = ""
    # Only use top 10 songs to fit context window safely
    for index, row in df.head(10).iterrows():
        playlist_context += f"Song {index+1}: {row['Name']} by {row['Artist']}\n"
        # Handle cases where lyrics might be missing/NaN
        lyrics = str(row['Lyrics']) if pd.notna(row['Lyrics']) else "Instrumental"
        playlist_context += f"Lyrics Snippet: {lyrics[:200]}...\n\n"

    # 5. The "Prompt Engineering"
    prompt = f"""
    You are a legendary Bollywood Film Director (like Karan Johar meets Anurag Kashyap).
    
    Here is the soundtrack of a person's last 6 months. Analyze the lyrics and titles to understand their life story.
    
    THE SOUNDTRACK:
    {playlist_context}
    
    TASK:
    Based ONLY on this music, generate a movie pitch for this person's life.
    
    OUTPUT FORMAT (Strict JSON, no markdown backticks):
    {{
        "movie_title": "Creative Hindi/Hinglish Title",
        "genre": "e.g. Masala Entertainer, Dark Thriller, Rom-Com",
        "protagonist_archetype": "e.g. The Small Town Dreamer, The Broken Ashiq, The Alpha",
        "logline": "A one-sentence punchy summary of the movie.",
        "plot_summary": "A 3-act structure summary (Setup, Confrontation, Resolution). Use Bollywood slang.",
        "vibes": ["Tag1", "Tag2", "Tag3"],
        "poster_prompt": "A detailed text description to generate a movie poster for this film. Mention lighting, colors, and the main character's look. Keep it visual."
    }}
    """

    # 6. Action!
    try:
        response = model.generate_content(prompt)
        
        # Clean the response (remove ```json if present)
        clean_text = response.text.replace("```json", "").replace("```", "")
        
        print("\n" + "="*40)
        print("🍿 YOUR BOLLYWOOD BIOPIC 🍿")
        print("="*40)
        print(clean_text)
        
        # Save to file
        with open("final_script.json", "w", encoding="utf-8") as f:
            f.write(clean_text)
            print("\n✅ Script saved to 'final_script.json'")
            
    except Exception as e:
        print(f"❌ Script Generation Failed: {e}")

if __name__ == "__main__":
    generate_bollywood_biopic()