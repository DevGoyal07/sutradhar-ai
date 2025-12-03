import os
import sys
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
import pandas as pd
import requests
import lyricsgenius  # <--- New Recruit

# 1. Load secrets
load_dotenv()

# 2. Setup Spotify (The "Source")
# --- Nuclear Fix Session ---
session = requests.Session()
session.trust_env = False
# ---------------------------

try:
    auth_manager = SpotifyOAuth(
        client_id=os.getenv("SPOTIPY_CLIENT_ID"),
        client_secret=os.getenv("SPOTIPY_CLIENT_SECRET"),
        redirect_uri=os.getenv("SPOTIPY_REDIRECT_URI"),
        scope="user-top-read",
        requests_timeout=10
    )
    if hasattr(auth_manager, 'session'): auth_manager.session = session
    
    sp = spotipy.Spotify(auth_manager=auth_manager, requests_session=session)
    
    # 3. Setup Genius (The "Reader")
    genius_token = os.getenv("GENIUS_ACCESS_TOKEN")
    if not genius_token:
        print("❌ Error: Missing GENIUS_ACCESS_TOKEN in .env file")
        sys.exit(1)
        
    genius = lyricsgenius.Genius(genius_token)
    genius.verbose = False # Turn off spammy logs
    genius.remove_section_headers = True # Remove [Chorus], [Verse]
    
except Exception as e:
    print(f"❌ Setup Error: {e}")
    sys.exit(1)

def get_lyrics_for_tracks(spotify_tracks):
    print("\n📖 Reading the script (Fetching Lyrics from Genius)...")
    print("   (This might take 30-60 seconds, we are downloading the internet!)")
    
    enhanced_data = []
    
    for idx, track in enumerate(spotify_tracks):
        song_name = track['Name']
        artist_name = track['Artist']
        
        print(f"   Searching: {song_name} by {artist_name}...", end=" ")
        
        try:
            # Search Genius for "Song Name Artist Name"
            song = genius.search_song(song_name, artist_name)
            
            if song:
                lyrics = song.lyrics
                # Clean up the "Embed" text that Genius sometimes adds
                if "Embed" in lyrics:
                    lyrics = lyrics.split("Embed")[-2] # rough cleaning
                
                print("✅ Found!")
                track['Lyrics'] = lyrics[:500] + "..." # Store first 500 chars for preview
                track['Full_Lyrics'] = lyrics
            else:
                print("⚠️ Not Found.")
                track['Lyrics'] = "Instrumental or Lyrics Unavailable"
                track['Full_Lyrics'] = ""
                
        except Exception as e:
            print(f"❌ Error: {e}")
            track['Lyrics'] = "Error"
            track['Full_Lyrics'] = ""
            
        enhanced_data.append(track)
        
    return enhanced_data

def get_spotify_data():
    print("🎬 Auditioning your playlist... (Fetching Spotify Data)")
    try:
        results = sp.current_user_top_tracks(limit=10, time_range='medium_term') # Limit 10 for speed
    except Exception as e:
        print(f"❌ Spotify Connection Failed: {e}")
        return []
    
    track_list = []
    for item in results['items']:
        track_list.append({
            'Name': item['name'],
            'Artist': item['artists'][0]['name'],
            'Spotify_ID': item['id']
        })
    return track_list

if __name__ == "__main__":
    # 1. Get Songs
    raw_tracks = get_spotify_data()
    
    # 2. Get Lyrics
    if raw_tracks:
        full_data = get_lyrics_for_tracks(raw_tracks)
        
        # 3. Save to file (So we don't spam the API later)
        df = pd.DataFrame(full_data)
        df.to_csv("my_bollywood_script.csv", index=False)
        
        print("\n--- 📝 Sample of the Script ---")
        # Print first 100 chars of the first song's lyrics
        if not df.empty:
            print(f"Song: {df.iloc[0]['Name']}")
            print(f"Lyrics Snippet: {df.iloc[0]['Lyrics'][:100]}...")
            print("\n✅ Data saved to 'my_bollywood_script.csv'")