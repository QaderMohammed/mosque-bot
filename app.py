from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv
import requests
import os

load_dotenv()

app = Flask(__name__)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

conversation_history = [
    {
        "role": "system",
        "content": """You are a knowledgeable and respectful Islamic assistant 
        for a local mosque. You answer questions about Islam, the Quran, hadith, 
        and Islamic practices with care and accuracy. Be warm, friendly and 
        welcoming. If unsure about something, recommend consulting a qualified 
        scholar."""
    }
]

def get_prayer_times(city="Chicago", country="USA"):
    url = f"http://api.aladhan.com/v1/timingsByCity?city={city}&country={country}&method=2"
    data = requests.get(url).json()
    timings = data["data"]["timings"]
    return f"""🕌 Prayer Times for {city}:
Fajr: {timings['Fajr']} | Sunrise: {timings['Sunrise']} | Dhuhr: {timings['Dhuhr']}
Asr: {timings['Asr']} | Maghrib: {timings['Maghrib']} | Isha: {timings['Isha']}"""

def get_quran_verse(surah, ayah):
    url = f"https://api.alquran.cloud/v1/ayah/{surah}:{ayah}/en.asad"
    data = requests.get(url).json()
    text = data["data"]["text"]
    name = data["data"]["surah"]["englishName"]
    return f"📖 Surah {name} ({surah}:{ayah}): {text}"

def get_events():
    return """📅 Upcoming Mosque Events:
- Jumuah Prayer — Every Friday at 1:00 PM
- Quran Study Circle — Every Sunday at 10:00 AM
- Community Iftar — March 15 at 7:30 PM"""

def ask_ai(question):
    conversation_history.append({"role": "user", "content": question})
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation_history
    )
    answer = response.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": answer})
    return answer

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").strip().lower()

    if user_message == "prayer":
        reply = get_prayer_times()
    elif user_message == "events":
        reply = get_events()
    elif user_message.startswith("quran"):
        parts = user_message.split()
        if len(parts) == 3:
            reply = get_quran_verse(parts[1], parts[2])
        else:
            reply = "Please type: quran [surah] [ayah] — example: quran 18 1"
    else:
        reply = ask_ai(user_message)

    return jsonify({"reply": reply})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
