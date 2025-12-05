# test_fixed_bot.py

import asyncio
import os
from dotenv import load_dotenv
from app.chat_engine import ChatEngine

# Load environment variables
load_dotenv()


async def test_conversation():
    engine = ChatEngine()
    session_id = "test_user_123"

    test_messages = [
        "Hello",
        "I am a first time home buyer and need some assistance",
        "my budget would probably be around 2mill",
        "i make 200k annual"
    ]

    print("🧪 TESTING CONVERSATION MEMORY 🧪\n")

    for i, message in enumerate(test_messages):
        print(f"👉 YOU: {message}")
        response = await engine.process_message(message, session_id)
        print(f"🤖 BOT: {response[:200]}...\n")
        await asyncio.sleep(0.5)

    # Show what the bot remembers
    history = engine.get_conversation_history(session_id)
    print(f"📋 CONVERSATION HISTORY ({len(history)} messages):")
    for msg in history:
        role = "YOU" if msg["role"] == "user" else "BOT"
        print(f"{role}: {msg['content'][:50]}...")


if __name__ == "__main__":
    asyncio.run(test_conversation())

