import os
import requests
import logging

# Enable debug logging
logging.basicConfig(level=logging.DEBUG)

# Load Bhashini API URL and key from environment variables
BHASHINI_API_URL = os.environ.get("BHASHINI_API_URL")
BHASHINI_API_KEY = os.environ.get("BHASHINI_API_KEY")
BHASHINI_SECRET = os.environ.get("BHASHINI_SECRET")

if not BHASHINI_API_URL:
    raise RuntimeError("Bhashini API URL is not set in environment variables.")

def translate_text(text: str) -> str:
    """
    Translate the given text using Bhashini Machine Translation API.

    Args:
        text (str): Text to translate.

    Returns:
        str: Translated text.
    """
    # Try different authentication methods
    headers = {
        "Content-Type": "application/json"
    }
    
    # Add authentication headers based on available credentials
    if BHASHINI_API_KEY and BHASHINI_SECRET:
        # Use X-API-KEY and X-API-SECRET headers
        headers["X-API-KEY"] = BHASHINI_API_KEY
        headers["X-API-SECRET"] = BHASHINI_SECRET
    elif BHASHINI_API_KEY:
        # Use Bearer token authentication
        headers["Authorization"] = f"Bearer {BHASHINI_API_KEY}"
    else:
        raise RuntimeError("No valid authentication credentials provided. Set BHASHINI_API_KEY or both BHASHINI_API_KEY and BHASHINI_SECRET.")

    payload = {
        "input_text": text
    }

    try:
        logging.debug(f"Sending payload: {payload}")
        response = requests.post(BHASHINI_API_URL, json=payload, headers=headers, verify=False)  # Disable SSL verification if needed
        logging.debug(f"Bhashini API raw response: {response.text}")
        
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx, 5xx)
        data = response.json()
        
        if data.get("status") != "success":
            raise RuntimeError(f"Translation failed: {data}")
        
        # Extract the translated text
        return data["data"]["output_text"]
    
    except requests.HTTPError as e:
        raise RuntimeError(f"Bhashini API request failed: {e}") from e
    except Exception as e:
        raise RuntimeError(f"Error while translating text: {e}") from e
