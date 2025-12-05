# test_groq.py

import os
import asyncio
from dotenv import load_dotenv
from app.chat_engine import ChatEngine

load_dotenv()

async def test_groq():
    print("🧪 Testing Groq API integration...")
    
    try:
        engine = ChatEngine()
        session_id = "test_groq_123"
        
        print("1. Testing greeting...")
        response = await engine.process_message("Hello", session_id)
        print(f"Response: {response[:100]}...")
        
        print("\n2. Testing real estate question...")
        response = await engine.process_message(
            "What can I afford with $200k income in Toronto?", 
            session_id
        )
        print(f"Response: {response[:150]}...")
        
        print("\n✅ Groq API integration successful!")
        
    except Exception as e:
        print(f"❌ Error: {type(e).__name__}: {e}")

if __name__ == "__main__":
    asyncio.run(test_groq())

