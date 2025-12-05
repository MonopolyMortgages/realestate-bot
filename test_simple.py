# test_simple.py

import asyncio
import os
from dotenv import load_dotenv
from app.chat_engine import ChatEngine


# Load environment variables
load_dotenv()


async def test_basic():
    print("🧪 Testing basic chatbot functionality...")
    
    try:
        engine = ChatEngine()
        session_id = "test_123"
        
        # Test 1: Simple greeting
        print("\n1. Testing greeting...")
        response = await engine.process_message("Hello", session_id)
        print(f"Response: {response[:100]}...")
        
        # Test 2: Budget question
        print("\n2. Testing budget question...")
        response = await engine.process_message("What can I afford with 200k income?", session_id)
        print(f"Response: {response[:150]}...")
        
        print("\n✅ Tests completed!")
        
    except Exception as e:
        print(f"❌ Error during testing: {type(e).__name__}: {e}")


if __name__ == "__main__":
    asyncio.run(test_basic())

