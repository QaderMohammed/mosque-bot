import requests

def get_quran_verse(surah, ayah):
    # Get Arabic text
    arabic_url = f"https://api.alquran.cloud/v1/ayah/{surah}:{ayah}/ar.alafasy"
    # Get English translation
    english_url = f"https://api.alquran.cloud/v1/ayah/{surah}:{ayah}/en.asad"

    arabic_response = requests.get(arabic_url).json()
    english_response = requests.get(english_url).json()

    arabic_text = arabic_response["data"]["text"]
    english_text = english_response["data"]["text"]
    surah_name = english_response["data"]["surah"]["englishName"]

    print(f"\n📖 Quran - Surah {surah_name} ({surah}:{ayah})")
    print("=" * 50)
    print(f"Arabic:  {arabic_text}")
    print(f"English: {english_text}")
    print("=" * 50)

# Test with Surah Al-Fatiha, Ayah 1
get_quran_verse(1, 1)