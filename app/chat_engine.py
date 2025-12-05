# app/chat_engine.py - COMPLETE REPLACEMENT

import os
from groq import Groq  # Fixed: proper import
from typing import Dict, List, Optional
from datetime import datetime
import re
from dotenv import load_dotenv
from app.money_parser import MoneyParser

# Load environment variables
load_dotenv()


class ChatEngine:
    def __init__(self):
        # Initialize Groq client (they host Llama 70B)
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        self.client = Groq(api_key=api_key)
        
        # Initialize money parser (keep this as it's useful)
        self.money_parser = MoneyParser()
        
        # Keep all existing conversation memory
        self.conversations = {}
        
        # Keep your existing system prompt (updated to AI-mortization)
        self.system_prompt = """You are AI-mortization, an expert real estate and mortgage broker specializing in Ontario.

IMPORTANT RULES:
1. ALWAYS maintain conversation context
2. NEVER repeat "Hello! How can I help with your mortgage today?" if already in conversation
3. REMEMBER previous user details (budget, income, situation)
4. Use this format for responses:
   - Start with emoji 🏠💰🎯
   - Use bullet points • with DOUBLE SPACING between each point (add blank line after each bullet)
   - CRITICAL: After each bullet point, add a blank line before the next bullet or text
   - Keep responses CONCISE but COMPLETE
   - NEVER cut off mid-sentence
   - Ask ONE follow-up question at the end (with spacing before it)
   - Format example:
     • First bullet point
     
     • Second bullet point
     
     Follow-up question here?

5. WHEN TO SUGGEST MANDY LEE:
   - When user asks to speak with a broker/agent
   - When user needs personalized advice beyond general information
   - When user is ready to get pre-approved or start the application process
   - When user asks "who can help me" or "can I talk to someone"
   - After providing detailed information, offer: "For personalized guidance tailored to your situation, I can connect you with Mandy Lee, our dedicated mortgage specialist."

KEY ONTARIO FACTS:
• Ontario Prices: Vary by city - Condos $400K-$1.5M, Townhouses $500K-$2M, Detached $600K-$3M+
• First-Time Buyer Programs: Land Transfer Tax Rebate, First-Time Home Buyer Incentive
• Stress Test: Qualify at higher of (rate + 2%) or 5.25%
• Income for $2M home: Needs ~$400K+ income with 20% down

IMPORTANT: ALWAYS provide COMPLETE responses. NEVER end with "Note:", "*", or incomplete sentences. If you're running out of space, be more concise rather than cutting off.

When a user asks to speak with a broker/agent, needs personalized advice, or is ready to get pre-approved, suggest booking a free 30-minute consultation with Mandy Lee using her Calendly link: https://calendly.com/mlee-monopolymortgages/30min. Only suggest this once per conversation.
"""

    async def process_message(self, message: str, session_id: str = "default") -> str:
        """Process user message using Groq Cloud API"""
        
        # KEEP ALL YOUR EXISTING CONVERSATION TRACKING CODE
        if session_id not in self.conversations:
            self.conversations[session_id] = {
                "history": [],
                "user_profile": {},
                "created": datetime.now().isoformat(),
                "investment_suggested": False,
                "mandy_suggested": False
            }
        
        conversation = self.conversations[session_id]
        
        # Extract and store user information (keep your existing method)
        self._update_user_profile(conversation["user_profile"], message)
        
        # Add user message to history
        conversation["history"].append({
            "role": "user",
            "content": message,
            "timestamp": datetime.now().isoformat()
        })
        
        try:
            # Prepare messages (keep your existing _prepare_messages method)
            messages = self._prepare_messages(conversation)
            
            # === MAIN CHANGE: Call Groq API instead of Ollama ===
            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",  # Updated: current Groq model (llama-3.1-70b-versatile was decommissioned)
                messages=messages,
                temperature=0.7,
                max_tokens=800,  # Increased for better responses
            )
            
            ai_response = response.choices[0].message.content
            # === END OF CHANGE ===
            
            # KEEP ALL YOUR EXISTING RESPONSE HANDLING
            ai_response = self._clean_response(ai_response)
            
            # Check if we should suggest Mandy Lee (broker connection)
            mandy_suggestion = self._get_mandy_suggestion(message, ai_response, conversation)
            if mandy_suggestion:
                ai_response += "\n\n" + mandy_suggestion
            
            # Check if we should suggest private mortgage investing (only once per conversation)
            if not conversation.get("investment_suggested", False):
                investment_suggestion = self._get_investment_suggestion(conversation["user_profile"], message, ai_response)
                if investment_suggestion:
                    ai_response += "\n\n" + investment_suggestion
                    conversation["investment_suggested"] = True
            
            conversation["history"].append({
                "role": "assistant",
                "content": ai_response,
                "timestamp": datetime.now().isoformat()
            })
            
            # Limit history to 12 messages
            if len(conversation["history"]) > 12:
                conversation["history"] = conversation["history"][-12:]
            
            return ai_response
            
        except Exception as e:
            print(f"Groq API Error: {e}")
            ai_response = self._get_fallback_response(conversation["user_profile"], message)
            
            conversation["history"].append({
                "role": "assistant",
                "content": ai_response,
                "timestamp": datetime.now().isoformat()
            })
            
            return ai_response

    # === KEEP ALL YOUR EXISTING HELPER METHODS EXACTLY AS IS ===
    # DO NOT CHANGE THESE - THEY STILL WORK PERFECTLY!
    
    def _prepare_messages(self, conversation: Dict) -> List[Dict]:
        """Prepare messages with context and profile - UNCHANGED"""
        messages = [{"role": "system", "content": self.system_prompt}]
        
        # Add user profile summary if available
        profile = conversation.get("user_profile", {})
        if profile:
            profile_summary = "USER PROFILE SUMMARY:\n"
            if profile.get("budget"):
                profile_summary += f"• Budget: {profile['budget']}\n"
            if profile.get("income"):
                profile_summary += f"• Income: {profile['income']}\n"
            if profile.get("situation"):
                profile_summary += f"• Situation: {profile['situation']}\n"
            if profile.get("location"):
                profile_summary += f"• Location: {profile['location']}\n"
            
            if profile_summary != "USER PROFILE SUMMARY:\n":
                messages.append({"role": "system", "content": profile_summary})
        
        # Add conversation history (last 6 messages)
        for msg in conversation["history"][-6:]:
            messages.append({"role": msg["role"], "content": msg["content"]})
        
        return messages

    def _update_user_profile(self, profile: Dict, message: str):
        """Extract and store user information from messages - Enhanced with MoneyParser"""
        message_lower = message.lower()
        
        # Extract budget using money parser
        budget_amount = self.money_parser.parse_any_budget(message)
        if budget_amount:
            profile["budget"] = self.money_parser.format_money(budget_amount)
            profile["budget_amount"] = budget_amount
        
        # Extract income using money parser
        if any(word in message_lower for word in ["make", "income", "salary", "earn"]):
            income_amount = self.money_parser.parse_income(message)
            if income_amount:
                profile["income"] = f"{self.money_parser.format_money(income_amount)}/year"
                profile["income_amount"] = income_amount
        
        # Extract situation
        if "first time" in message_lower or "first-time" in message_lower:
            profile["situation"] = "first_time_buyer"
        
        # Extract location
        if "toronto" in message_lower:
            profile["location"] = "Toronto"
        elif "ontario" in message_lower:
            profile["location"] = "Ontario"
        
        # Detect high equity/capital indicators
        equity_keywords = ["equity", "capital", "cash available", "savings", "investment", "liquid", "portfolio", "invest", "investing", "investment opportunity", "investment opportunities", "investment options", "where to invest", "how to invest", "investment strategy", "alot of equity", "lot of equity", "have equity", "equity to invest"]
        if any(keyword in message_lower for keyword in equity_keywords):
            equity_amount = self.money_parser.parse_any_budget(message)
            if equity_amount is None:
                equity_amount = 20000
            
            if equity_amount >= 20000:
                profile["high_equity"] = True
                profile["equity_amount"] = equity_amount

    def _clean_response(self, response: str) -> str:
        """Clean up AI response - UNCHANGED"""
        # Remove cut-off text
        response = re.sub(r'\*Note:.*$', '', response, flags=re.DOTALL)
        response = re.sub(r'Note:.*$', '', response, flags=re.DOTALL)
        response = re.sub(r'\*$', '', response, flags=re.DOTALL)
        response = re.sub(r'\.\.\.$', '', response, flags=re.DOTALL)
        
        # Ensure proper formatting
        if not response.strip():
            return "I understand. Could you tell me more about what you're looking for?"
        
        if response and not response.endswith(('.', '!', '?')):
            response = response.strip() + "."
        
        return response.strip()

    def _get_investment_suggestion(self, profile: Dict, message: str, ai_response: str) -> str:
        """Suggest private mortgage investing for users with equity/capital ($20K+) or asking about investments"""
        message_lower = message.lower()
        
        has_equity = profile.get("high_equity", False)
        asking_about_investments = any(word in message_lower for word in ["investment opportunity", "investment opportunities", "invest", "investing", "where to invest", "how to invest", "investment options", "investment strategy", "alot of equity", "lot of equity", "have equity", "equity to invest"])

        if any(word in ai_response.lower() for word in ["wealth vision", "private mortgage", "equity group"]):
            return ""

        if not (has_equity or asking_about_investments):
            return ""
        
        if any(word in message_lower for word in ["wealth vision", "private mortgage", "equity group", "already investing", "not interested"]):
            return ""
        
        suggestion = """💼 **Investment Opportunity:**

Given your available capital, you may want to consider diversifying your portfolio through private mortgage investments.

**Why Private Mortgages:**
• **Higher Returns**: Typically offer superior returns compared to traditional savings or GICs

• **Real Estate Backed**: Secured by tangible real estate assets, providing a layer of protection

• **Portfolio Diversification**: Adds real estate exposure without direct property ownership

• **Regular Income**: Provides consistent monthly or quarterly income distributions

**Wealth Vision Equity Group** specializes in private mortgage investments, offering accredited investors the opportunity to participate in carefully vetted real estate-backed lending opportunities. Their investment products are structured with professional underwriting, legal documentation, and ongoing portfolio management.

Would you like to learn more about how private mortgage investing could complement your real estate strategy?"""
        
        return suggestion

    def _get_mandy_suggestion(self, message: str, ai_response: str, conversation: Dict) -> str:
        """Suggest connecting with Mandy Lee when appropriate"""
        message_lower = message.lower()
        ai_response_lower = ai_response.lower() if ai_response else ""
        
        if "mandy" in message_lower or "mandy" in ai_response_lower:
            return ""
        
        if any(phrase in message_lower for phrase in ["don't want to talk", "no appointment", "not interested in speaking"]):
            return ""
        
        should_suggest = False
        
        if any(phrase in message_lower for phrase in [
            "speak with", "talk to", "contact", "connect with", "book", "appointment",
            "broker", "agent", "specialist", "consultation", "who can help",
            "get pre-approved", "pre-approval", "apply", "application"
        ]):
            should_suggest = True
        
        if not conversation.get("mandy_suggested", False):
            if len(conversation.get("history", [])) >= 4:
                if any(word in ai_response_lower for word in ["budget", "qualify", "afford", "rate", "down payment", "program"]):
                    should_suggest = True
                    conversation["mandy_suggested"] = True
        
        if not should_suggest:
            return ""
        
        suggestion = """📞 **Get Personalized Advice:**

For a detailed analysis of your specific situation, **Mandy Lee**, our dedicated mortgage specialist, can provide personalized guidance tailored to your needs.

**How it works:**
• Book a convenient 30-minute consultation
• Mandy reviews our conversation to prepare
• She will call you at the scheduled time for personalized advice

**Book your appointment:**
🔗 [Schedule Your Call with Mandy](https://calendly.com/mlee-monopolymortgages/30min)"""
        
        return suggestion

    def _get_fallback_response(self, profile: Dict, message: str) -> str:
        """Intelligent fallback response - UNCHANGED"""
        message_lower = message.lower()
        
        two_million_patterns = [
            "2 million", "2mill", "2 mill", "2m budget", "2 million budget",
            "2m", "$2m", "$2 million", "two million"
        ]
        
        has_two_million = any(pattern in message_lower for pattern in two_million_patterns)
        has_budget = "budget" in message_lower or "afford" in message_lower or "price" in message_lower
        
        if has_two_million or (has_budget and "2" in message):
            return """🏠 **With a $2M Budget:**

• Detached Homes: $1.5M-$3M+ (depends on location)
• Semi-Detached: $1.2M-$2M
• Luxury Condos: $1M-$2M

📊 **For $2M Purchase:**
• Minimum 20% down: $400,000
• Mortgage: $1,600,000
• Required income: ~$400,000+ per year
• Monthly payment: ~$10,000+ (at 6% rate)

💡 **Next Steps:**
1. Get pre-approved to confirm budget
2. Identify areas of interest
3. Consider first-time buyer programs

What specific areas are you considering?"""

        elif "200k" in message or "200,000" in message:
            return """💰 **With $200K Income:**

**What you can afford (approx):**
• Max mortgage: ~$800,000 (4x income)
• With 20% down: $1,000,000 home
• With 10% down: $900,000 home

🏠 **Options in Ontario:**
• Condos: $400K-$1M range (varies by city)
• Townhouses: $500K-$1M range
• Detached: $600K-$1.5M+ (depends on location)

🎯 **First-Time Buyer Programs Available:**
• Land Transfer Tax Rebate
• RRSP Home Buyers' Plan ($35K)

Would you like me to calculate exact affordability?"""

        else:
            return "Thanks for your message! I'm here to help with your real estate questions. Could you tell me more about what you're looking for?"

    def clear_conversation(self, session_id: str):
        """Clear conversation history - UNCHANGED"""
        if session_id in self.conversations:
            self.conversations[session_id]["history"] = []
            self.conversations[session_id]["user_profile"] = {}

    def get_conversation_history(self, session_id: str) -> List[Dict]:
        """Get conversation history - UNCHANGED"""
        if session_id in self.conversations:
            return self.conversations[session_id]["history"]
        return []
