# File: test_ollama_bot.py

import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.chat_engine import ChatEngine


async def test_ollama():
    print("🧪 Testing Ollama-powered chatbot...")
    
    # First, make sure Ollama is running
    import aiohttp
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get("http://localhost:11434/api/tags", timeout=5) as resp:
                if resp.status != 200:
                    print("❌ Ollama is not running! Start it with: ollama serve")
                    return
    except:
        print("❌ Cannot connect to Ollama. Make sure it's running: ollama serve")
        return
    
    print("✅ Ollama is running!")
    
    # Test the chatbot
    engine = ChatEngine()
    
    test_cases = [
        "Hello",
        "I'm a first time home buyer",
        "My budget is 2 million"
    ]
    
    session_id = "test_user_123"
    
    for message in test_cases:
        print(f"\n👉 YOU: {message}")
        response = await engine.process_message(message, session_id)
        print(f"🤖 BOT: {response[:200]}...")
        await asyncio.sleep(1)
    
    print("\n✅ Test completed! Your bot is now running on FREE, NO-LIMIT Ollama!")


if __name__ == "__main__":
    asyncio.run(test_ollama())

