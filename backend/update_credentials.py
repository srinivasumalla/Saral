#!/usr/bin/env python3
"""
Simple script to update Bhashini credentials in test_bhashini.py
Usage: python update_credentials.py YOUR_API_KEY YOUR_SECRET
"""

import sys
import os

def update_credentials(api_key, api_secret):
    """Update the test script with provided credentials."""
    test_script_path = "test_bhashini.py"
    
    # Read current test script
    with open(test_script_path, 'r') as f:
        content = f.read()
    
    # Replace placeholder values
    content = content.replace("YOUR_API_KEY_HERE", api_key)
    content = content.replace("YOUR_SECRET_HERE", api_secret)
    
    # Write updated content
    with open(test_script_path, 'w') as f:
        f.write(content)
    
    print(f"Updated {test_script_path} with your credentials")
    
    # Set environment variables for current session
    os.environ["BHASHINI_API_KEY"] = api_key
    os.environ["BHASHINI_SECRET"] = api_secret
    os.environ["BHASHINI_API_URL"] = "https://canvas.iiit.ac.in/sandboxbeprod/check_model_status_and_infer/67b86729b5cc0eb923163823"
    
    print("Environment variables set for current session")
    
    # Test the API
    print("Testing API connection...")
    try:
        from app.services.bhashini_service import translate_text
        result = translate_text("Hello, how are you?")
        print(f"API Test Successful! Translation: {result}")
        return True
    except Exception as e:
        print(f"API Test Failed: {e}")
        print("\nPlease check your credentials and try again.")
        return False

def main():
    if len(sys.argv) != 3:
        print("Usage: python update_credentials.py YOUR_API_KEY YOUR_SECRET")
        print()
        print("To get your credentials:")
        print("1. Visit https://dibdbhashini.gitbook.io/api-docs")
        print("2. Create an account and get your API credentials")
        print("3. Run this script with your credentials")
        print()
        print("Example:")
        print("python update_credentials.py abc123def456 xyz789secret")
        sys.exit(1)
    
    api_key = sys.argv[1]
    api_secret = sys.argv[2]
    
    print("Updating Bhashini credentials...")
    if update_credentials(api_key, api_secret):
        print("\nSetup completed successfully!")
        print("You can now run: python test_bhashini.py")
    else:
        print("\nSetup failed. Please check your credentials.")
        sys.exit(1)

if __name__ == "__main__":
    main()
