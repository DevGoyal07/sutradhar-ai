# 🎬 Sutradhar.ai - The Bollywood Biopic Generator

**"Spotify Wrapped tells you what you listened to. Sutradhar tells you who you were."**

Sutradhar.ai is a **multimodal Generative AI engine** that transforms raw audio consumption data into a cinematic narrative. By analyzing the lyrical themes (using NLP) and acoustic vibes of a user's Spotify history, the system generates a unique "Movie Script" and "Film Poster" representing their life's recent chapter.

🔗 **Live Demo (Frontend Only):** [View Sample Result](https://sutradhar-ai.vercel.app)
🎥 **Watch the Backend Demo:** [Insert Your Video Link Here]

![Project Screenshot](https://sutradhar-ai.vercel.app/og-image.png)

## 🛠️ Tech Stack
* **Core Logic:** Python 3.13
* **Data Pipeline:** Spotify Web API (Spotipy) + Genius API (LyricsGenius)
* **AI/LLM:** Google Gemini 1.5 Flash (Context-aware Script Generation)
* **Frontend:** Next.js 14, TypeScript, Tailwind CSS, Framer Motion
* **Deployment:** Vercel

## 🚀 How It Works
1.  **Extraction:** The system fetches the user's top 20 tracks (Medium Term) via Spotify OAuth.
2.  **Enrichment:** It cross-references these tracks with the **Genius API** to scrape and parse full lyrics (Hindi/Punjabi/English).
3.  **Analysis:** A custom Python pipeline cleans the lyrics and feeds them into **Gemini 1.5 Pro** with a specific "Director Persona" prompt.
4.  **Generation:** The LLM outputs a structured JSON containing the Movie Title, Logline, Plot Summary, and a Stable Diffusion Prompt for the poster.
5.  **Visualization:** The Next.js frontend renders this JSON into a cinematic, "Netflix-style" dark mode experience.

## ⚡ Key Features
* **Vibe-Drishti Engine:** Detects mood not just by tempo, but by lyrical semantic analysis.
* **Cinematic UI:** Fully responsive, animated interface built with Framer Motion.
* **Social Sharing:** Generates viral-ready text summaries and image prompts.
* **Resilient Networking:** Implemented custom session handling to bypass Windows Registry proxy conflicts.

## 📦 Setup (Run Locally)
1.  Clone the repo.
2.  Install Python dependencies: `pip install -r requirements.txt`
3.  Add `.env` keys (Spotify Client ID, Genius Token, Gemini API Key).
4.  Run the Director: `python director.py`
5.  Start the UI: `npm run dev`

---
*Built by Devansh Goel (Civil '24, IIT Madras) | [LinkedIn Profile Link: www.linkedin.com/in/devansh-goel-75a647310]*