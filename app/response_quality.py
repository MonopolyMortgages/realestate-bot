"""
Response Quality Enforcer
Ensures responses meet quality standards: length limits, no generic responses,
natural flow, tone matching, and Ontario disclaimer logic
"""

import re
import logging
from typing import Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)


class ResponseQuality:
    """
    Enforces response quality standards:
    - Length limits: Max 3 sentences for simple questions
    - No generic responses: Bans "What specific information would you like to know?"
    - Natural flow: Ensures conversational, not robotic
    - Tone matching: Casual ↔ Formal based on user's style
    - Ontario disclaimer: Only adds when giving actual financial advice
    """
    
    # Banned generic responses
    BANNED_PHRASES = [
        r'what specific information would you like to know',
        r'what would you like to know',
        r'how can i help you',
        r'what can i help you with',
        r'is there anything else',
        r'what else would you like',
        r'i apologize.*couldn.*t process',
        r'i.*m sorry.*couldn.*t',
        r'couldn.*t process',
        r'had trouble',
        r'encountered an error',
    ]
    
    # Banned overused starters (for statements, not questions)
    BANNED_STARTERS = [
        r'^got it!',
        r'^great!',
        r'^awesome!',
        r'^perfect!',
        r'^got it\s',
        r'^great\s',
        r'^awesome\s',
        r'^perfect\s',
    ]
    
    # Context-appropriate acknowledgments
    QUESTION_ACKNOWLEDGMENTS = [
        "Good question!",
        "Thanks for asking!",
        "Let me clarify...",
        "I can help with that!",
        "Great question!",
        "That's a good question.",
    ]
    
    STATEMENT_ACKNOWLEDGMENTS = [
        "I can help with that!",
        "Let's explore that!",
        "I understand.",
        "I see.",
        "Understood.",
        "That makes sense.",
    ]
    
    UNCERTAINTY_ACKNOWLEDGMENTS = [
        "No problem!",
        "That's okay!",
        "Perfectly understandable.",
        "That's completely fine.",
        "No worries!",
        "That's totally normal.",
    ]
    
    # Robotic phrases to avoid
    ROBOTIC_PHRASES = [
        r'as an ai',
        r'as a language model',
        r'i am an ai',
        r'i am a language model',
        r'based on my training',
        r'in my knowledge base',
    ]
    
    # Ontario disclaimer triggers (when to add disclaimer)
    ONTARIO_DISCLAIMER_TRIGGERS = [
        'rate', 'interest rate', 'mortgage rate',
        'qualify', 'qualification', 'afford',
        'calculation', 'calculate', 'estimate',
        'payment', 'monthly payment',
        'refinance', 'renewal',
    ]
    
    # Ontario disclaimer text
    ONTARIO_DISCLAIMER = (
        "\n\n*Note: This information is for Ontario, Canada. "
        "Rates and regulations may vary by province."
    )
    
    def __init__(self):
        """Initialize response quality enforcer"""
        # Compile banned phrase patterns
        self.banned_patterns = [
            re.compile(pattern, re.IGNORECASE) for pattern in self.BANNED_PHRASES
        ]
        
        # Compile banned starter patterns
        self.banned_starter_patterns = [
            re.compile(pattern, re.IGNORECASE) for pattern in self.BANNED_STARTERS
        ]
        
        # Compile robotic phrase patterns
        self.robotic_patterns = [
            re.compile(pattern, re.IGNORECASE) for pattern in self.ROBOTIC_PHRASES
        ]
        
        # Track acknowledgments used in conversation (to avoid repetition)
        self.used_acknowledgments = set()
    
    def enforce(
        self,
        response: str,
        user_tone: Optional[str] = None,
        intent: Optional[str] = None,
        is_simple_question: bool = False,
        requires_ontario_disclaimer: bool = False,
        is_question: bool = False,
        has_uncertainty: bool = False
    ) -> Dict[str, any]:
        """
        Enforce quality standards on response
        
        Args:
            response: Raw response text
            user_tone: User's tone (casual/formal)
            intent: Detected intent
            is_simple_question: Whether this is a simple question (should be short)
            requires_ontario_disclaimer: Whether to add Ontario disclaimer
            
        Returns:
            Dict with:
                - response: Enforced/improved response
                - issues_found: List of issues found
                - fixes_applied: List of fixes applied
        """
        issues_found = []
        fixes_applied = []
        improved_response = response
        
        # Check for banned overused starters (especially for questions)
        if self._has_banned_starter(improved_response):
            issues_found.append("Banned overused starter detected")
            improved_response = self._replace_banned_starter(
                improved_response,
                is_question,
                has_uncertainty
            )
            fixes_applied.append("Replaced banned starter with context-appropriate acknowledgment")
        
        # Check for banned phrases
        if self._has_banned_phrases(improved_response):
            issues_found.append("Banned generic phrase detected")
            improved_response = self._replace_banned_phrases(improved_response)
            fixes_applied.append("Replaced banned phrases")
        
        # Check for robotic phrases
        if self._has_robotic_phrases(improved_response):
            issues_found.append("Robotic phrase detected")
            improved_response = self._remove_robotic_phrases(improved_response)
            fixes_applied.append("Removed robotic phrases")
        
        # Enforce length limits for simple questions
        if is_simple_question:
            sentence_count = self._count_sentences(improved_response)
            if sentence_count > 3:
                issues_found.append(f"Too long for simple question ({sentence_count} sentences)")
                improved_response = self._truncate_to_sentences(improved_response, max_sentences=3)
                fixes_applied.append("Truncated to 3 sentences")
        
        # Match tone
        if user_tone:
            tone_match = self._check_tone_match(improved_response, user_tone)
            if not tone_match:
                issues_found.append(f"Tone mismatch (user: {user_tone}, response: {self._detect_response_tone(improved_response)})")
                # Note: Tone adjustment is complex, so we just flag it
                # In practice, the LLM should handle tone matching
        
        # Add Ontario disclaimer if needed
        if requires_ontario_disclaimer and not self._has_ontario_disclaimer(improved_response):
            improved_response = self._add_ontario_disclaimer(improved_response)
            fixes_applied.append("Added Ontario disclaimer")
        
        # Ensure natural flow
        if not self._has_natural_flow(improved_response):
            issues_found.append("Response lacks natural flow")
            # Note: Natural flow improvement is complex, so we just flag it
        
        return {
            'response': improved_response,
            'issues_found': issues_found,
            'fixes_applied': fixes_applied
        }
    
    def _has_banned_starter(self, text: str) -> bool:
        """Check if response starts with banned overused starter"""
        for pattern in self.banned_starter_patterns:
            if pattern.match(text.strip()):
                return True
        return False
    
    def _replace_banned_starter(
        self,
        text: str,
        is_question: bool,
        has_uncertainty: bool
    ) -> str:
        """Replace banned starter with context-appropriate acknowledgment"""
        # Remove banned starter
        for pattern in self.banned_starter_patterns:
            text = pattern.sub('', text).strip()
        
        # Select appropriate acknowledgment based on context
        if has_uncertainty:
            acknowledgments = [a for a in self.UNCERTAINTY_ACKNOWLEDGMENTS 
                             if a not in self.used_acknowledgments]
        elif is_question:
            acknowledgments = [a for a in self.QUESTION_ACKNOWLEDGMENTS 
                             if a not in self.used_acknowledgments]
        else:
            acknowledgments = [a for a in self.STATEMENT_ACKNOWLEDGMENTS 
                             if a not in self.used_acknowledgments]
        
        # If all acknowledgments used, reset and use any
        if not acknowledgments:
            self.used_acknowledgments.clear()
            if has_uncertainty:
                acknowledgments = self.UNCERTAINTY_ACKNOWLEDGMENTS
            elif is_question:
                acknowledgments = self.QUESTION_ACKNOWLEDGMENTS
            else:
                acknowledgments = self.STATEMENT_ACKNOWLEDGMENTS
        
        # Select random acknowledgment
        import random
        selected = random.choice(acknowledgments)
        self.used_acknowledgments.add(selected)
        
        # Prepend to response
        return f"{selected} {text}".strip()
    
    def _has_banned_phrases(self, text: str) -> bool:
        """Check if response contains banned phrases"""
        for pattern in self.banned_patterns:
            if pattern.search(text):
                return True
        return False
    
    def _replace_banned_phrases(self, text: str) -> str:
        """Replace banned phrases with better alternatives"""
        replacements = {
            r'what specific information would you like to know': 'What would you like to know about your mortgage?',
            r'what would you like to know': 'What mortgage questions do you have?',
            r'how can i help you': 'How can I help with your mortgage?',
            r'what can i help you with': 'What mortgage questions can I answer?',
            r'i apologize.*couldn.*t process': "I want to make sure I understand correctly. Could you rephrase that?",
            r'i.*m sorry.*couldn.*t': "Let me help clarify. Could you provide a bit more detail?",
        }
        
        improved = text
        for pattern, replacement in replacements.items():
            improved = re.sub(pattern, replacement, improved, flags=re.IGNORECASE)
        
        return improved
    
    def _has_robotic_phrases(self, text: str) -> bool:
        """Check if response contains robotic phrases"""
        for pattern in self.robotic_patterns:
            if pattern.search(text):
                return True
        return False
    
    def _remove_robotic_phrases(self, text: str) -> str:
        """Remove robotic phrases from response"""
        improved = text
        for pattern in self.robotic_patterns:
            improved = pattern.sub('', improved)
        
        # Clean up extra whitespace
        improved = re.sub(r'\s+', ' ', improved).strip()
        return improved
    
    def _count_sentences(self, text: str) -> int:
        """Count number of sentences in text"""
        # Simple sentence counting (period, exclamation, question mark)
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        return len(sentences)
    
    def _truncate_to_sentences(self, text: str, max_sentences: int = 3) -> str:
        """Truncate text to max_sentences sentences"""
        sentences = re.split(r'([.!?]+)', text)
        
        # Reconstruct sentences
        result = []
        sentence_count = 0
        
        for i in range(0, len(sentences) - 1, 2):
            if sentence_count >= max_sentences:
                break
            sentence = sentences[i].strip()
            if i + 1 < len(sentences):
                sentence += sentences[i + 1]
            if sentence:
                result.append(sentence)
                sentence_count += 1
        
        return ' '.join(result)
    
    def _check_tone_match(self, response: str, user_tone: str) -> bool:
        """Check if response tone matches user tone"""
        response_tone = self._detect_response_tone(response)
        return response_tone == user_tone
    
    def _detect_response_tone(self, text: str) -> str:
        """Detect tone of response (casual vs formal)"""
        text_lower = text.lower()
        
        # Formal indicators
        formal_phrases = [
            'please', 'would you', 'could you', 'i would like to',
            'i require', 'i am seeking', 'assistance', 'information'
        ]
        
        # Casual indicators
        casual_phrases = [
            'hey', 'yeah', 'yep', 'sure', 'ok', 'okay', 'cool',
            "i'm", "don't", "can't", "won't", "it's", "that's"
        ]
        
        formal_count = sum(1 for phrase in formal_phrases if phrase in text_lower)
        casual_count = sum(1 for phrase in casual_phrases if phrase in text_lower)
        
        # Check for contractions (casual)
        contractions = re.findall(r"\b(i'm|don't|can't|won't|it's|that's|you're|we're|they're)\b", text_lower)
        casual_count += len(contractions)
        
        if formal_count > casual_count and formal_count > 0:
            return 'formal'
        elif casual_count > formal_count or casual_count > 0:
            return 'casual'
        else:
            return 'casual' if len(text.split()) <= 10 else 'formal'
    
    def _has_ontario_disclaimer(self, text: str) -> bool:
        """Check if response already has Ontario disclaimer"""
        return 'ontario' in text.lower() and ('note' in text.lower() or 'disclaimer' in text.lower())
    
    def _add_ontario_disclaimer(self, text: str) -> str:
        """Add Ontario disclaimer to response"""
        if self._has_ontario_disclaimer(text):
            return text
        
        return text + self.ONTARIO_DISCLAIMER
    
    def _has_natural_flow(self, text: str) -> bool:
        """
        Check if response has natural conversational flow
        
        Returns:
            True if response seems natural
        """
        # Check for very short responses (might be too terse)
        if len(text.split()) < 3:
            return False
        
        # Check for very long sentences (might be robotic)
        sentences = re.split(r'[.!?]+', text)
        for sentence in sentences:
            if len(sentence.split()) > 30:
                return False
        
        # Check for excessive punctuation (might be robotic)
        if text.count('!') > 3 or text.count('?') > 3:
            return False
        
        return True
    
    def should_add_ontario_disclaimer(
        self,
        response: str,
        intent: Optional[str] = None,
        extracted_info: Optional[Dict] = None
    ) -> bool:
        """
        Determine if Ontario disclaimer should be added
        
        Args:
            response: Response text
            intent: Detected intent
            extracted_info: Extracted information
            
        Returns:
            True if disclaimer should be added
        """
        # Check if response contains disclaimer triggers
        response_lower = response.lower()
        has_trigger = any(trigger in response_lower for trigger in self.ONTARIO_DISCLAIMER_TRIGGERS)
        
        # Check if intent requires disclaimer
        intents_requiring_disclaimer = ['rates', 'affordability', 'qualification', 'refinance', 'renewal']
        intent_requires = intent in intents_requiring_disclaimer
        
        # Check if we're giving financial advice
        financial_advice_keywords = ['rate', 'qualify', 'afford', 'payment', 'calculate', 'estimate']
        is_financial_advice = any(keyword in response_lower for keyword in financial_advice_keywords)
        
        return (has_trigger or intent_requires or is_financial_advice) and not self._has_ontario_disclaimer(response)
    
    def reset_acknowledgments(self):
        """Reset used acknowledgments (call at start of new conversation)"""
        self.used_acknowledgments.clear()

