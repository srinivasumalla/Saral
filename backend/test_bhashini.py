import os

# Set environment variables for testing BEFORE importing the service
os.environ["BHASHINI_API_URL"] = "https://canvas.iiit.ac.in/sandboxbeprod/check_model_status_and_infer/67b86729b5cc0eb923163823"
os.environ["BHASHINI_API_KEY"] = "YOUR_API_KEY_HERE"  # Replace with actual API key
os.environ["BHASHINI_SECRET"] = "YOUR_SECRET_HERE"  # Replace with actual secret

from app.services.bhashini_service import translate_text

try:
    translated = translate_text("Hello, how are you?")
    print("Translated text:", translated)
except RuntimeError as e:
    print(f"Error: {e}")
    print("\nTo fix this issue:")
    print("1. Get your Bhashini API credentials from https://dibdbhashini.gitbook.io/api-docs")
    print("2. Replace 'YOUR_API_KEY_HERE' with your actual API key")
    print("3. Replace 'YOUR_SECRET_HERE' with your actual secret")
    print("4. Run the test again")
    print("\nAlternatively, you can set environment variables:")
    print("set BHASHINI_API_KEY=your_actual_key")
    print("set BHASHINI_SECRET=your_actual_secret")
