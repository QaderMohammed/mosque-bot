import requests

def get_prayer_times(city, country):
    url = f"http://api.aladhan.com/v1/timingsByCity?city={city}&country={country}&method=2"
    
    response = requests.get(url)
    data = response.json()
    
    timings = data["data"]["timings"]
    
    print(f"\n🕌 Prayer Times for {city}, {country}")
    print("=" * 35)
    print(f"Fajr:    {timings['Fajr']}")
    print(f"Sunrise: {timings['Sunrise']}")
    print(f"Dhuhr:   {timings['Dhuhr']}")
    print(f"Asr:     {timings['Asr']}")
    print(f"Maghrib: {timings['Maghrib']}")
    print(f"Isha:    {timings['Isha']}")
    print("=" * 35)

# Change this to your mosque's city!
get_prayer_times("Chicago", "USA")