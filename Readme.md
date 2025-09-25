# 🌍 Trip Tuner — Your Casual Travel Buddy Agent is Here! 

Trip Tuner is a fun and factual travel assistant powered by **Mistral-7B** and **Wikipedia**. It chats with users, gives real location-based travel suggestions, and fetches summaries of famous places — all using **free and open resources**.

> ✅ Uses local LLM (Mistral) for chatty replies  
> ✅ Pulls real-time facts from Wikipedia  
> ✅ Optional image/video preview from Google/Youtube  
> ✅ Hackathon-ready project — frontend + backend included!

---

## Tech Stack

| Layer       | Technology                                                                              |
|-------------|----------------------------------------------------------------------------             |
| Frontend    | HTML, CSS (custom), JavaScript                                                          |
| Backend     | Python, Flask, Flask-CORS                                                               |
| AI Model    | [Mistral-7B Instruct v0.2](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2)   |
| Data Source | [Wikipedia API](https://pypi.org/project/wikipedia/)                                    |
| (Optional)  | Google Custom Search + YouTube API                                                      |

---

## Features

- 🔍 **Ask About Any Place** — "Temples in Khajuraho", "Forts in Jaipur", "Beaches in Goa"
- 🧠 **Chatty LLM-Powered Responses** — Friendly, natural replies powered by Mistral
- 🧾 **Factual Data from Wikipedia** — Integrated live fact fetcher
- 📷 **Optional Media Previews** — Embed images/videos (via Google/Youtube APIs)
- 🖥️ **Clean & Responsive UI** — Works well on both desktop and mobile

---


## Project Structure

```
trip-tuner/
├── backend/
│   ├── app.py                  # Flask app with LLM + Wikipedia
│   ├── .env                    # HuggingFace token and config
│   ├── requirements.txt        # Python dependencies
│
├── frontend/
│   ├── index.html              # Main chat UI
│   ├── styles.css              # Gradient UI styling
│   ├── script.js               # Chat logic
│
└── README.md                   # You're here!
```


---

## 🚀 Getting Started

### 1. Clone the Repo

```bash
git clone https://github.com/your-username/trip-tuner.git
cd trip-tuner 

```backend
cd backend
pip install -r requirements.txt
python app.py

```frontend
cd frontend
python -m http.server 5500

---



