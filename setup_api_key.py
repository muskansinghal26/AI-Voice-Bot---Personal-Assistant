#!/usr/bin/env python3
"""
Simple script to help set up the OpenAI API key.
"""

import os
import sys

def main():
    print("🔑 OpenAI API Key Setup")
    print("=" * 40)
    
    # Check if API key is already set
    current_key = os.getenv('OPENAI_API_KEY')
    if current_key:
        print(f"✅ API key is already set: {current_key[:10]}...")
        print("You can run the application now!")
        return
    
    print("To use the AI features, you need an OpenAI API key.")
    print("\n📋 Steps to get your API key:")
    print("1. Go to https://platform.openai.com/api-keys")
    print("2. Sign up or log in to your OpenAI account")
    print("3. Click 'Create new secret key'")
    print("4. Copy the generated key")
    
    print("\n🔧 Setting up the API key...")
    
    # Get API key from user
    api_key = input("\nEnter your OpenAI API key: ").strip()
    
    if not api_key:
        print("❌ No API key provided. Setup cancelled.")
        return
    
    if not api_key.startswith('sk-'):
        print("⚠️  Warning: API key doesn't start with 'sk-'. Please check your key.")
        continue_anyway = input("Continue anyway? (y/n): ").lower()
        if continue_anyway != 'y':
            return
    
    # Set environment variable
    os.environ['OPENAI_API_KEY'] = api_key
    
    print("\n✅ API key set successfully!")
    print("You can now run the application with:")
    print("  python run.py")
    print("\n💡 Note: This key is only set for this session.")
    print("For permanent setup, add it to your system environment variables.")

if __name__ == '__main__':
    main() 