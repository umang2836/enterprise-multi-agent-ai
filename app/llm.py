import requests
from .config import GEMINI_API_KEY, GEMINI_MODEL


def generate(system_prompt, user_prompt):
    if not GEMINI_API_KEY:
        print("ERROR: GEMINI_API_KEY is missing.")
        return None

    try:
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{GEMINI_MODEL}:generateContent?key={GEMINI_API_KEY}"
        )

        payload = {
            "systemInstruction": {
                "parts": [
                    {"text": system_prompt}
                ]
            },
            "contents": [
                {
                    "role": "user",
                    "parts": [
                        {"text": user_prompt}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.1,
                "maxOutputTokens": 700
            }
        }

        response = requests.post(
            url,
            headers={"Content-Type": "application/json"},
            json=payload,
            timeout=60
        )

        print("Gemini API status:", response.status_code)

        if not response.ok:
            print("Gemini API error:", response.text)
            return None

        data = response.json()

        return data["candidates"][0]["content"]["parts"][0]["text"]

    except Exception as e:
        print("LLM generation error:", repr(e))
        return None