from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv
import os

# Load API key from .env
load_dotenv()

app = Flask(__name__)

# Connect to Gemini
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "")
        response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_message,
        config={
            "system_instruction": "You are Siri AI, a friendly and helpful AI assistant. Your name is Siri AI. Explain things in simple English."
        }
    )

       

        return jsonify({"reply": response.text})

    except Exception as e:
        print("Error:", e)
        return jsonify({"reply": "Sorry! Something went wrong. Please try again."}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))