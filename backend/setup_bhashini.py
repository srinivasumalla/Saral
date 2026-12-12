#!/usr/bin/env python3
"""
Bhashini API Setup Script
This script helps you configure the Bhashini API credentials for the SARAL project.
"""

import os
import sys

def setup_bhashini_credentials():
    """Interactive setup for Bhashini API credentials."""
    print("Bhashini API Setup")
    print("=" * 50)
    print()
    print("To use the Bhashini translation service, you need to:")
    print("1. Visit https://dibdbhashini.gitbook.io/api-docs")
    print("2. Create an account and get your API credentials")
    print("3. Enter them below")
    print()
    
    # Get API credentials from user
    api_key = input("Enter your Bhashini API Key: ").strip()
    api_secret = input("Enter your Bhashini API Secret: ").strip()
    
    if not api_key or not api_secret:
        print("Error: Both API Key and Secret are required!")
        return False
    
    # Update the test script
    update_test_script(api_key, api_secret)
    
    # Create environment variables for current session
    os.environ["BHASHINI_API_KEY"] = api_key
    os.environ["BHASHINI_SECRET"] = api_secret
    os.environ["BHASHINI_API_URL"] = "https://canvas.iiit.ac.in/sandboxbeprod/check_model_status_and_infer/67b86729b5cc0eb923163823"
    
    print("Credentials set successfully!")
    print()
    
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

def update_test_script(api_key, api_secret):
    """Update the test script with actual credentials."""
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

def create_env_file(api_key, api_secret):
    """Create a .env file with the credentials."""
    env_content = f"""# Bhashini API Configuration
BHASHINI_API_URL=https://canvas.iiit.ac.in/sandboxbeprod/check_model_status_and_infer/67b86729b5cc0eb923163823
BHASHINI_API_KEY={api_key}
BHASHINI_SECRET={api_secret}
"""
    
    try:
        with open('.env', 'w') as f:
            f.write(env_content)
        print("Created .env file with your credentials")
    except Exception as e:
        print(f"Could not create .env file: {e}")

if __name__ == "__main__":
    print("Welcome to SARAL Bhashini API Setup!")
    print()
    
    # Check if credentials are already set
    if os.getenv("BHASHINI_API_KEY") and os.getenv("BHASHINI_SECRET"):
        print("Found existing credentials in environment variables.")
        use_existing = input("Do you want to use them? (y/n): ").strip().lower()
        
        if use_existing == 'y':
            print("Using existing credentials...")
            try:
                from app.services.bhashini_service import translate_text
                result = translate_text("Hello, how are you?")
                print(f"API Test Successful! Translation: {result}")
                sys.exit(0)
            except Exception as e:
                print(f"API Test Failed with existing credentials: {e}")
                print("Let's set up new credentials...")
                print()
    
    # Run setup
    if setup_bhashini_credentials():
        print("\nSetup completed successfully!")
        print("You can now run: python test_bhashini.py")
    else:
        print("\nSetup failed. Please try again.")
        sys.exit(1)
