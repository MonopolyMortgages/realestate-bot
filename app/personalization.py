"""
Personalization Engine
Learn and adapt to individual user preferences
Comprehensive version with communication style adaptation and trait inference
"""

import json
import logging
from typing import Dict, List, Optional
from datetime import datetime
import hashlib
import random

logger = logging.getLogger(__name__)


class PersonalizationEngine:
    """Personalize responses based on user profiles and communication preferences."""

    def __init__(self):
        self.user_profiles = {}  # In production, this would be a database

        self.personalization_rules = {
            "communication_style": {
                "detailed": ["analyst", "engineer", "accountant", "researcher"],
                "concise": ["executive", "busy_parent", "entrepreneur"],
                "supportive": ["first_time_buyer", "anxious", "overwhelmed"],
                "direct": ["investor", "experienced", "time_sensitive"]
            },
            "content_preference": {
                "data_driven": ["numbers", "statistics", "charts", "analysis"],
                "story_based": ["examples", "case_studies", "success_stories"],
                "step_by_step": ["process", "checklist", "timeline", "how-to"],
                "visual": ["pictures", "videos", "tours", "maps"]
            },
            "risk_tolerance": {
                "conservative": ["safe", "stable", "guaranteed", "low_risk"],
                "moderate": ["balanced", "reasonable", "calculated"],
                "aggressive": ["growth", "opportunity", "high_return", "risk_taker"]
            }
        }

        self.response_templates = {
            "detailed": {
                "greeting": "Hello {name}, I've analyzed your situation and prepared a comprehensive response...",
                "explanation": "Let me walk you through the details step by step...",
                "closing": "Please review this information and let me know if you need clarification on any point."
            },
            "concise": {
                "greeting": "Hi {name}, here are the key points...",
                "explanation": "Bottom line:",
                "closing": "Let me know if you have questions."
            },
            "supportive": {
                "greeting": "Hi {name}, I understand this can be overwhelming. Let me help you...",
                "explanation": "Many people find this confusing at first. Here's what you need to know...",
                "closing": "You're doing great! What questions can I answer for you?"
            },
            "direct": {
                "greeting": "{name}, here's what you need to know...",
                "explanation": "The facts:",
                "closing": "What's your next step?"
            },
            "balanced": {
                "greeting": "Hi {name}, here's what I found...",
                "explanation": "",
                "closing": "Feel free to ask if you need more details."
            }
        }

    def adapt_response(self, user_id: str, base_response: str, context: Dict = None) -> str:
        """
        Personalize a response based on user profile and context
        """
        # Get or create user profile
        user_profile = self.get_user_profile(user_id)

        # If no profile exists, create a basic one
        if not user_profile:
            user_profile = self._create_initial_profile(user_id, context)
            self.user_profiles[user_id] = user_profile

        # Determine communication style
        style = self._determine_communication_style(user_profile, context)

        # Adapt response based on style
        personalized_response = self._apply_communication_style(base_response, style, user_profile)

        # Add personal touches
        personalized_response = self._add_personal_touches(personalized_response, user_profile)

        # Update profile with this interaction
        self._update_profile_from_interaction(user_id, context, style)

        return personalized_response

    def get_user_profile(self, user_id: str) -> Optional[Dict]:
        """Get user profile from storage"""
        # In production, this would query a database
        return self.user_profiles.get(user_id)

    def _create_initial_profile(self, user_id: str, context: Dict = None) -> Dict:
        """Create initial user profile"""
        profile = {
            "user_id": user_id,
            "created_at": datetime.now().isoformat(),
            "last_active": datetime.now().isoformat(),
            "interaction_count": 0,
            "communication_style": "balanced",
            "content_preferences": [],
            "inferred_traits": {},
            "explicit_preferences": {},
            "conversation_history": []
        }

        # Infer traits from initial context if available
        if context:
            profile["inferred_traits"] = self._infer_traits_from_context(context)
            profile["communication_style"] = self._infer_communication_style(profile["inferred_traits"])

        return profile

    def _infer_traits_from_context(self, context: Dict) -> Dict:
        """Infer user traits from conversation context"""
        traits = {}

        # Analyze message content
        message = context.get("message", "").lower()
        user_data = context.get("user_data", {})

        # Infer profession/background from keywords
        profession_keywords = {
            "analyst": ["analyze", "data", "numbers", "research"],
            "engineer": ["engineer", "technical", "specs", "build"],
            "teacher": ["teacher", "educator", "school", "students"],
            "doctor": ["doctor", "physician", "medical", "hospital"],
            "nurse": ["nurse", "nursing", "healthcare"],
            "investor": ["investment", "roi", "cash flow", "portfolio"]
        }

        for profession, keywords in profession_keywords.items():
            if any(keyword in message for keyword in keywords):
                traits["profession"] = profession
                break

        # Infer emotional state
        emotional_indicators = {
            "anxious": ["worried", "stressed", "overwhelmed", "nervous", "scared"],
            "confident": ["sure", "confident", "experienced", "know"],
            "curious": ["wonder", "curious", "learn", "explain", "how does"],
            "urgent": ["now", "immediately", "asap", "quick", "urgent"]
        }

        for state, indicators in emotional_indicators.items():
            if any(indicator in message for indicator in indicators):
                traits["emotional_state"] = state
                break

        # Infer experience level
        experience_indicators = {
            "novice": ["first time", "new", "beginner", "never done this", "first-time"],
            "experienced": ["done this before", "previously", "last time", "experienced"],
            "expert": ["investor", "flipped", "portfolio", "multiple properties"]
        }

        for level, indicators in experience_indicators.items():
            if any(indicator in message for indicator in indicators):
                traits["experience_level"] = level
                break

        # Add explicit user data
        if user_data:
            if user_data.get("profession"):
                traits["profession"] = user_data["profession"]
            if user_data.get("experience"):
                traits["experience_level"] = user_data["experience"]

        return traits

    def _infer_communication_style(self, traits: Dict) -> str:
        """Infer preferred communication style from traits"""
        profession = traits.get("profession", "")
        emotional_state = traits.get("emotional_state", "")
        experience_level = traits.get("experience_level", "")

        # Map traits to communication styles
        if profession in self.personalization_rules["communication_style"]["detailed"]:
            return "detailed"
        elif profession in self.personalization_rules["communication_style"]["concise"]:
            return "concise"
        elif emotional_state in ["anxious", "overwhelmed"]:
            return "supportive"
        elif experience_level == "expert" or profession == "investor":
            return "direct"

        return "balanced"

    def _determine_communication_style(self, user_profile: Dict, context: Dict = None) -> str:
        """Determine the best communication style for this interaction"""
        # Start with profile preference
        style = user_profile.get("communication_style", "balanced")

        # Adjust based on context if available
        if context:
            message = context.get("message", "").lower()

            # Check for urgency
            if any(word in message for word in ["quick", "fast", "brief", "summary"]):
                style = "concise"

            # Check for complexity
            if any(word in message for word in ["detailed", "explain", "how does", "why"]):
                style = "detailed"

            # Check for emotional cues
            if any(word in message for word in ["worried", "stressed", "confused", "overwhelmed"]):
                style = "supportive"

        return style

    def _apply_communication_style(self, base_response: str, style: str, user_profile: Dict) -> str:
        """Apply communication style to response"""
        template = self.response_templates.get(style, self.response_templates["balanced"])

        # Get user name for greeting
        name = user_profile.get("explicit_preferences", {}).get("name", "there")

        # For simplicity, we'll just prepend a style-appropriate opening
        if style == "detailed":
            greeting = template['greeting'].format(name=name)
            return f"{greeting}\n\n{base_response}\n\n{template['closing']}"
        elif style == "concise":
            # Extract key points for concise style
            key_points = self._extract_key_points(base_response)
            greeting = template['greeting'].format(name=name)
            return f"{greeting}\n\n{template['explanation']}\n{key_points}\n\n{template['closing']}"
        elif style == "supportive":
            greeting = template['greeting'].format(name=name)
            return f"{greeting}\n\n{base_response}\n\n{template['closing']}"
        elif style == "direct":
            greeting = template['greeting'].format(name=name)
            return f"{greeting}\n\n{template['explanation']}\n{base_response}\n\n{template['closing']}"

        return base_response

    def _extract_key_points(self, text: str, max_points: int = 3) -> str:
        """Extract key points for concise responses"""
        # Simple extraction - in production, use NLP
        sentences = text.split('.')

        key_points = []

        for sentence in sentences:
            if len(sentence.strip()) > 20:  # Reasonable sentence length
                if any(indicator in sentence.lower() for indicator in ["important", "key", "critical", "must", "should"]):
                    key_points.append(f"• {sentence.strip()}")
                elif len(key_points) < max_points and len(sentence.strip()) < 100:
                    key_points.append(f"• {sentence.strip()}")

            if len(key_points) >= max_points:
                break

        return '\n'.join(key_points) if key_points else text[:200] + "..."

    def _add_personal_touches(self, response: str, user_profile: Dict) -> str:
        """Add personal touches to response"""
        # Use user's name if known
        name = user_profile.get("explicit_preferences", {}).get("name")
        if name:
            response = response.replace("{name}", name)
        else:
            response = response.replace("{name}", "there")

        # Reference previous conversations if applicable
        history = user_profile.get("conversation_history", [])
        if len(history) > 0:
            last_topic = history[-1].get("topic", "")
            if last_topic and len(history) > 1:
                # Add continuity reference
                continuity_phrases = [
                    f"Continuing our discussion about {last_topic}...",
                    f"As we discussed previously about {last_topic}...",
                    f"Building on our conversation about {last_topic}..."
                ]
                response = f"{random.choice(continuity_phrases)}\n\n{response}"

        return response

    def _update_profile_from_interaction(self, user_id: str, context: Dict, style_used: str):
        """Update user profile based on interaction"""
        if user_id not in self.user_profiles:
            return

        profile = self.user_profiles[user_id]

        # Update activity
        profile["last_active"] = datetime.now().isoformat()
        profile["interaction_count"] = profile.get("interaction_count", 0) + 1

        # Track this interaction
        interaction_record = {
            "timestamp": datetime.now().isoformat(),
            "message": context.get("message", "")[:100] if context else "",
            "style_used": style_used,
            "topic": self._extract_topic(context.get("message", "")) if context else ""
        }

        profile["conversation_history"] = profile.get("conversation_history", [])
        profile["conversation_history"].append(interaction_record)

        # Keep history manageable
        if len(profile["conversation_history"]) > 20:
            profile["conversation_history"] = profile["conversation_history"][-20:]

        # Refine communication style based on interaction patterns
        self._refine_communication_style(profile)

    def _extract_topic(self, message: str) -> str:
        """Extract topic from message"""
        topics = {
            "mortgage": ["mortgage", "loan", "rate", "pre-approve", "preapproval"],
            "buying": ["buy", "purchase", "home", "house", "condo"],
            "selling": ["sell", "list", "market"],
            "investing": ["invest", "rental", "cash flow", "roi"],
            "refinance": ["refinance", "refi"],
            "budget": ["budget", "afford", "price range"]
        }

        message_lower = message.lower()
        for topic, keywords in topics.items():
            if any(keyword in message_lower for keyword in keywords):
                return topic

        return "general"

    def _refine_communication_style(self, profile: Dict):
        """Refine communication style based on interaction patterns"""
        history = profile.get("conversation_history", [])
        if len(history) < 3:
            return  # Need more data

        # Analyze which styles led to longer conversations
        style_effectiveness = {}

        for i, interaction in enumerate(history[:-1]):  # Exclude current
            style = interaction.get("style_used")
            if style:
                # Check if next interaction was soon after (engaged)
                if i + 1 < len(history):
                    time_gap = self._calculate_time_gap(
                        interaction["timestamp"],
                        history[i + 1]["timestamp"]
                    )
                    if time_gap < 3600:  # Responded within hour
                        style_effectiveness[style] = style_effectiveness.get(style, 0) + 1

        # Update to most effective style
        if style_effectiveness:
            best_style = max(style_effectiveness.items(), key=lambda x: x[1])[0]
            profile["communication_style"] = best_style

    def _calculate_time_gap(self, timestamp1: str, timestamp2: str) -> float:
        """Calculate time gap between two timestamps in seconds"""
        try:
            t1 = datetime.fromisoformat(timestamp1)
            t2 = datetime.fromisoformat(timestamp2)
            return abs((t2 - t1).total_seconds())
        except Exception as e:
            logger.warning(f"Error calculating time gap: {str(e)}")
            return float('inf')

    def learn_preference(self, user_id: str, preference_type: str, preference_value: str):
        """Learn explicit user preference"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = self._create_initial_profile(user_id)

        profile = self.user_profiles[user_id]
        profile["explicit_preferences"][preference_type] = preference_value

        # Update inferred traits if relevant
        if preference_type == "name":
            # Nothing to infer from name
            pass
        elif preference_type == "communication_style":
            profile["communication_style"] = preference_value

    def get_personalization_summary(self, user_id: str) -> Dict:
        """Get summary of personalization for this user"""
        profile = self.get_user_profile(user_id)

        if not profile:
            return {"error": "No profile found"}

        return {
            "user_id": user_id,
            "communication_style": profile.get("communication_style", "balanced"),
            "interaction_count": profile.get("interaction_count", 0),
            "inferred_traits": profile.get("inferred_traits", {}),
            "explicit_preferences": profile.get("explicit_preferences", {}),
            "recent_topics": [h.get("topic") for h in profile.get("conversation_history", [])[-5:]],
            "personalization_level": "high" if profile.get("interaction_count", 0) > 5 else "medium" if profile.get("interaction_count", 0) > 2 else "low"
        }

    def generate_personalized_recommendations(self, user_id: str, context: Dict) -> List[str]:
        """Generate personalized recommendations based on user profile"""
        profile = self.get_user_profile(user_id)
        if not profile:
            return ["Start by telling me about your real estate goals!"]

        recommendations = []
        traits = profile.get("inferred_traits", {})
        experience = traits.get("experience_level", "")
        emotional_state = traits.get("emotional_state", "")

        # Experience-based recommendations
        if experience == "novice":
            recommendations.append("Check out our first-time homebuyer guide for Ontario")
            recommendations.append("Schedule a free homebuyer education session")
        elif experience == "expert":
            recommendations.append("Review advanced investment property analysis tools")
            recommendations.append("Explore portfolio building strategies")

        # Emotion-based recommendations
        if emotional_state == "anxious":
            recommendations.append("Read success stories from people in similar situations")
            recommendations.append("Try our step-by-step planning tool")
        elif emotional_state == "confident":
            recommendations.append("Explore market data for your target areas")
            recommendations.append("Calculate potential investment returns")

        # Always include these
        recommendations.append("Get pre-approved to understand your buying power")
        recommendations.append("Save your search criteria for automatic alerts")

        return recommendations[:4]  # Limit to 4 recommendations
