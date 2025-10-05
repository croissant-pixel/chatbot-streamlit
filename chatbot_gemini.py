import requests

API_KEY = "AIzaSyAlL9EOkUevXTJOaT3CZkqr14Hb9yGRSLo"

API_URL = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent?key={API_KEY}"

print("=== Chatbot Gemini (REST API) ===")
print("Ketik 'exit' untuk keluar.\n")

while True:
    user_input = input("Kamu: ")
    if user_input.lower() == "exit":
        print("Gemini: Sampai jumpa! 👋")
        break

    data = {
        "contents": [
            {"role": "user", "parts": [{"text": user_input}]}
        ]
    }

    response = requests.post(API_URL, json=data)
    if response.status_code == 200:
        result = response.json()
        reply = result["candidates"][0]["content"]["parts"][0]["text"]
        print("Gemini:", reply)
    else:
        print("Gemini: ❌ Error", response.status_code, ":", response.text)
