import os
import requests

# Load Bhashini API URL and key from environment variables
BHASHINI_API_URL = os.environ.get("BHASHINI_API_URL")
BHASHINI_API_KEY = os.environ.get("BHASHINI_API_KEY")

if not BHASHINI_API_URL or not BHASHINI_API_KEY:
    raise RuntimeError("Bhashini API URL or key is not set in environment variables.")

def translate_text(text: str, target_language: str = "hi") -> str:
    """
    Translate the given text to the target language using Bhashini API.

    Args:
        text (str): Text to translate.
        target_language (str): Target language code (e.g., 'hi' for Hindi).

    Returns:
        str: Translated text.
    """
    headers = {
        "Authorization": f"Bearer {BHASHINI_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "text": text,
        "target_lang": target_language
    }

    try:
        response = requests.post(BHASHINI_API_URL, json=payload, headers=headers)
        response.raise_for_status()
        result = response.json()
        # Adjust this based on the actual JSON structure from Bhashini
        return result.get("translated_text", "")
    except requests.HTTPError as e:
        raise RuntimeError(f"Bhashini API request failed: {e}") from e
    except Exception as e:
        raise RuntimeError(f"Error while translating text: {e}") from e
