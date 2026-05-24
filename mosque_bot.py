from groq import Groq
import requests

client = Groq(api_key="gsk_xxxxxxxxxxxxxxxxxxxxxxxx")  # your real key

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
    return """📅 Upcoming Events:
- Jumuah Prayer - Every Friday at 1:00 PM
- Quran Study Circle - Every Sunday at 10:00 AM
- Community Iftar - March 15 at 7:30 PM"""

def ask_ai(question, conversation_history):
    conversation_history.append({
        "role": "user",
        "content": question
    })
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation_history
    )
    
    answer = response.choices[0].message.content
    conversation_history.append({
        "role": "assistant", 
        "content": answer
    })
    return answer

def mosque_bot():
    print("\n" + "="*50)
    print("🕌 Welcome to the Mosque Assistant Bot!")
    print("="*50)
    print("Commands:")
    print("  'prayer'  - Get today's prayer times")
    print("  'quran'   - Look up a Quran verse")
    print("  'events'  - See mosque events")
    print("  'quit'    - Exit the bot")
    print("  Or just ask any Islamic question!")
    print("="*50 + "\n")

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

    while True:
        user_input = input("You: ").strip().lower()
        
        if not user_input:
            continue
            
        elif user_input == "quit":
            print("\nBot: Jazakallahu Khayran! May Allah bless you. Assalamu Alaikum! 🕌")
            break
            
        elif user_input == "prayer":
            print("\nBot:", get_prayer_times())
            
        elif user_input == "quran":
            surah = input("Enter Surah number: ").strip()
            ayah = input("Enter Ayah number: ").strip()
            print("\nBot:", get_quran_verse(surah, ayah))
            
        elif user_input == "events":
            print("\nBot:", get_events())
            
        else:
            print("\nBot:", ask_ai(user_input, conversation_history))
        
        print()

mosque_bot()