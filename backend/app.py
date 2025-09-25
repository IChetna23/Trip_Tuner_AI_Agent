from flask import Flask, request, jsonify
from flask_cors import CORS
from transformers import AutoTokenizer, AutoModelForCausalLM
from huggingface_hub import login
import wikipedia
import torch
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")
PORT = int(os.getenv("PORT", 5000))

# Login to Hugging Face
login(HF_TOKEN)

# Load Mistral model
MODEL_NAME = "mistralai/Mistral-7B-Instruct-v0.2"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float16,
    device_map="auto"
)

# Wikipedia fetch helper
def fetch_wikipedia_summary(query, sentences=2):
    try:
        results = wikipedia.search(query)
        if not results:
            return "No factual info found on Wikipedia."

        page = wikipedia.page(results[0])
        summary = wikipedia.summary(results[0], sentences=sentences)
        return f"{page.title}: {summary}\nRead more: {page.url}"
    except Exception as e:
        return f"Wikipedia fetch error: {str(e)}"

# Prompt generation
def generate_trip_reply(user_input):
    wiki_info = fetch_wikipedia_summary(user_input, sentences=3)
    prompt = (
        "You are Trip Tuner, a fun travel buddy. Your task:\n"
        "- Use only factual info from context below\n"
        "- Respond like a chatty friend\n"
        "- Include Instagrammable tips, highlights, and map links\n"
        f"Context:\n{wiki_info}\n"
        f"User: {user_input} [/INST]"
    )

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=250,
        temperature=0.7,
        top_p=0.95,
        repetition_penalty=1.1,
        pad_token_id=tokenizer.eos_token_id
    )

    reply = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return reply.strip().split("[/INST]")[-1].strip()

# Flask app
app = Flask(__name__)
CORS(app)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")

    if not message:
        return jsonify({"reply": "Please provide a travel query!"})

    try:
        reply = generate_trip_reply(message)
        return jsonify({"reply": reply})
    except Exception as e:
        print("❌ Error:", e)
        return jsonify({"reply": "Trip Tuner ran into a glitch."})

if __name__ == "__main__":
    print(f"🚀 Trip Tuner running at http://localhost:{PORT}")
    app.run(host="0.0.0.0", port=PORT)
