#!/usr/bin/env python3
"""
Bhashini API Credentials Helper
This script helps you get your Bhashini API credentials.
"""

import webbrowser
import os

def open_bhashini_docs():
    """Open the Bhashini API documentation in the browser."""
    url = "https://dibdbhashini.gitbook.io/api-docs"
    print(f"Opening Bhashini API documentation: {url}")
    webbrowser.open(url)

def show_instructions():
    """Show step-by-step instructions for getting API credentials."""
    print("How to get Bhashini API Credentials:")
    print("=" * 50)
    print()
    print("1. Visit the Bhashini API documentation")
    print("   URL: https://dibdbhashini.gitbook.io/api-docs")
    print()
    print("2. Create an account or sign in")
    print("   - Click on 'Sign Up' or 'Login'")
    print("   - Follow the registration process")
    print()
    print("3. Generate API credentials")
    print("   - Go to your dashboard")
    print("   - Look for 'API Keys' or 'Credentials' section")
    print("   - Generate a new API key and secret")
    print()
    print("4. Copy your credentials")
    print("   - Copy the API Key")
    print("   - Copy the API Secret")
    print("   - Keep them safe and secure")
    print()
    print("5. Run the setup script")
    print("   - Run: python setup_bhashini.py")
    print("   - Enter your credentials when prompted")
    print()

def main():
    print("Bhashini API Credentials Helper")
    print("=" * 40)
    print()
    
    choice = input("What would you like to do?\n1. Open documentation in browser\n2. Show instructions\n3. Both\nEnter choice (1-3): ").strip()
    
    if choice in ['1', '3']:
        open_bhashini_docs()
        print()
    
    if choice in ['2', '3']:
        show_instructions()
    
    print("Done! You can now run 'python setup_bhashini.py' to configure your credentials.")

if __name__ == "__main__":
    main()
