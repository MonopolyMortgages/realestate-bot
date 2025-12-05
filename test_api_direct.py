# test_api_direct.py - Direct OpenAI API Diagnostic

import os
import sys
from dotenv import load_dotenv
import openai

# Load environment variables
load_dotenv()

def test_openai_api():
    """Test OpenAI API directly"""
    print("🔍 DIAGNOSTIC: Testing OpenAI API Connection\n")
    
    # Check if API key exists
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ ERROR: OPENAI_API_KEY not found in .env file")
        return False
    
    print(f"✅ API Key found: {api_key[:20]}...{api_key[-10:]}")
    print()
    
    # Initialize client
    try:
        client = openai.OpenAI(api_key=api_key)
        print("✅ OpenAI client initialized")
    except Exception as e:
        print(f"❌ ERROR: Failed to initialize client: {e}")
        return False
    
    # Test API call
    print("\n📡 Testing API call...")
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say 'Hello, API is working!' in one sentence."}
            ],
            max_tokens=50
        )
        
        ai_response = response.choices[0].message.content
        print(f"✅ API Response: {ai_response}")
        print(f"✅ Tokens used: {response.usage.total_tokens}")
        print("\n✅ SUCCESS: OpenAI API is working correctly!")
        return True
        
    except openai.AuthenticationError:
        print("❌ ERROR: Authentication failed - Invalid API key")
        print("   → Check if your API key is correct in .env file")
        return False
        
    except openai.RateLimitError:
        print("❌ ERROR: Rate limit exceeded")
        print("   → You may have exceeded your quota or rate limits")
        return False
        
    except openai.APIConnectionError:
        print("❌ ERROR: Connection failed")
        print("   → Check your internet connection")
        return False
        
    except openai.APIError as e:
        print(f"❌ ERROR: API Error - {e}")
        return False
        
    except Exception as e:
        print(f"❌ ERROR: Unexpected error - {type(e).__name__}: {e}")
        return False

if __name__ == "__main__":
    success = test_openai_api()
    sys.exit(0 if success else 1)

