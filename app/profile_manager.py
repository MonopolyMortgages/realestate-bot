# app/profile_manager.py

import re
from typing import Dict


class ProfileManager:
    def __init__(self):
        self.profiles = {}

    def extract_user_info(self, message: str, session_id: str) -> Dict:
        """Extract user information from message"""
        if session_id not in self.profiles:
            self.profiles[session_id] = {
                "budget": None,
                "income": None,
                "location": None,
                "situation": None,
                "goals": []
            }

        profile = self.profiles[session_id]
        message_lower = message.lower()

        # Extract budget
        if any(word in message_lower for word in ["budget", "price", "cost", "around"]):
            budget_match = re.search(r'\$?(\d+(?:,\d+)*(?:\.\d+)?)\s*(?:k|m|million)?', message, re.IGNORECASE)
            if budget_match:
                budget = budget_match.group(1).replace(',', '')
                if 'k' in message_lower:
                    budget = f"${float(budget) * 1000:,.0f}"
                elif 'm' in message_lower or 'million' in message_lower:
                    budget = f"${float(budget) * 1000000:,.0f}"
                else:
                    budget = f"${int(budget):,}"
                profile["budget"] = budget

        # Extract income
        if any(word in message_lower for word in ["make", "income", "salary", "earn"]):
            income_match = re.search(r'\$?(\d+(?:,\d+)*(?:\.\d+)?)\s*(?:k|thousand)?', message, re.IGNORECASE)
            if income_match:
                income = income_match.group(1).replace(',', '')
                if 'k' in message_lower:
                    profile["income"] = f"${float(income) * 1000:,.0f}/year"
                else:
                    profile["income"] = f"${income}/year"

        # Extract situation
        if "first time" in message_lower or "first-time" in message_lower:
            profile["situation"] = "first_time_buyer"

        # Extract location
        location_keywords = {
            "toronto": "Toronto",
            "vancouver": "Vancouver",
            "calgary": "Calgary",
            "ottawa": "Ottawa",
            "montreal": "Montreal"
        }

        for keyword, location in location_keywords.items():
            if keyword in message_lower:
                profile["location"] = location
                break

        return profile

    def get_profile_summary(self, session_id: str) -> str:
        """Get profile summary for context"""
        if session_id not in self.profiles:
            return ""

        profile = self.profiles[session_id]
        summary = []

        if profile["budget"]:
            summary.append(f"Budget: {profile['budget']}")
        if profile["income"]:
            summary.append(f"Income: {profile['income']}")
        if profile["location"]:
            summary.append(f"Location: {profile['location']}")
        if profile["situation"]:
            summary.append(f"Situation: {profile['situation']}")

        return " | ".join(summary) if summary else ""

