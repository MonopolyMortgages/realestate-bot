"""
Fast Rule-Based Intent Classifier
Replaces slow LLM-based intent detection with pattern matching
"""

import re
import logging
from typing import Dict, List, Optional, Tuple
from collections import Counter

logger = logging.getLogger(__name__)


class IntentClassifier:
    """Fast intent detection without LLM - rule-based pattern matching"""
    
    # Comprehensive intent patterns (ordered by priority)
    INTENT_PATTERNS = {
        'greeting': [
            r'\b(hello|hi|hey|good morning|good afternoon|good evening|good night|morning|afternoon|evening|greetings|howdy)\b',
            r'^(hello|hi|hey)[!?.,]*$',
            r'what\'?s up|whats up|sup'
        ],
        
        'renewal': [
            r'\b(renew|renewal|renewing|mortgage ending|mortgage matures?|maturity date|current mortgage|existing mortgage)\b',
            r'\b(mortgage expires?|mortgage due|when.*mortgage.*end|mortgage.*coming.*end)\b',
            r'\b(blend and extend|blend extend|renew.*option|renewal option)\b'
        ],
        
        'affordability': [
            r'\b(how much.*qualify|qualify for|afford|affordability|maximum.*borrow|max.*loan)\b',
            r'\b(what.*can.*afford|how much.*can.*buy|prequalify|pre-qualify)\b',
            r'\b(income.*mortgage|salary.*mortgage|down payment.*income)\b'
        ],
        
        'rates': [
            r'\b(rate|rates|interest rate|mortgage rate|current rate|today\'?s rate|prime rate)\b',
            r'\b(apr|annual percentage rate|fixed rate|variable rate)\b',
            r'\b(what.*rate|rate.*now|best rate|lowest rate|what.*are.*rate)\b',
            r'\b(current.*rate|today.*rate)\b'
        ],
        
        'refinance': [
            r'\b(refinanc|refi)\w*\b',  # Match refinance, refinancing, refi, etc.
            r'\b(cash.?out|cashout|home equity|heloc)\b',
            r'\b(switch.*lender|change.*mortgage|new mortgage|better rate)\b',
            r'\b(lower.*payment|reduce.*payment|save.*money|pay less)\b'
        ],
        
        'renovation': [
            r'\b(reno|renovation|renovate|home reno|home improvement|remodel|remodeling)\b',
            r'\b(upgrade.*home|fix.*up|home repair|home project)\b',
            r'\b(finance.*renovation|pay.*renovation|fund.*renovation)\b'
        ],
        
        'breakdown': [
            r'\b(break.*down|breakdown|explain|walk.*through|guide|show.*how|steps)\b',
            r'\b(how.*work|how.*process|what.*involve|tell.*about)\b',
            r'\b(detail|details|more.*info|information|explain.*more)\b'
        ],
        
        'application': [
            r'\b(apply|application|form|submit|get.*started|begin|sign.*up)\b',
            r'\b(pre.?approval|preapproval|pre.?qualify|prequalify)\b',
            r'\b(mortgage application|apply.*mortgage|start.*process)\b'
        ],
        
        'penalty': [
            r'\b(penalty|prepayment|break.*mortgage|early.*payment|pay.*off.*early)\b',
            r'\b(discharge|close.*early|terminate.*mortgage|exit.*mortgage)\b',
            r'\b(how.*much.*penalty|penalty.*cost|break.*contract)\b'
        ],
        
        'closing_costs': [
            r'\b(closing.*cost|closing.*fee|cost.*close|fee.*close)\b',
            r'\b(land transfer tax|ltt|title.*insurance|appraisal.*fee)\b',
            r'\b(how.*much.*close|total.*cost|all.*cost|expense)\b'
        ],
        
        'cmhc': [
            r'\b(cmhc|mortgage.*insurance|default.*insurance|high.*ratio)\b',
            r'\b(down.*payment.*less|less.*than.*20|under.*20.*percent)\b',
            r'\b(insurance.*premium|mortgage.*insurance.*cost)\b'
        ],
        
        'difficult_situation': [
            r'\b(struggling|can\'?t afford|financial hardship|difficulty|behind.*payment)\b',
            r'\b(job loss|unemployed|divorce|health.*issue|grief|foreclosure)\b',
            r'\b(missed.*payment|can\'?t pay|tight budget|money.*problem|financial.*trouble)\b',
            r'\b(barely.*making|scraping.*by|financial.*crisis|emergency)\b'
        ],
        
        'private_lending': [
            r'\b(private.*lend|private.*loan|private.*mortgage|alternative.*lending)\b',
            r'\b(monopoly.*mortgage|hard.*money|bridge.*loan|short.*term.*loan)\b',
            r'\b(need.*quick|fast.*approval|non.*traditional|non.*conventional)\b'
        ],
        
        'investment': [
            r'\b(invest|investment|roi|return.*investment|passive.*income)\b',
            r'\b(equity.*invest|capital.*invest|wealth.*vision|investment.*opportunity)\b',
            r'\b(high.*return|yield|dividend|portfolio)\b'
        ]
    }
    
    # Intent priority (higher priority intents checked first)
    INTENT_PRIORITY = [
        'greeting',
        'renewal',
        'affordability',
        'refinance',
        'renovation',
        'rates',
        'breakdown',
        'application',
        'penalty',
        'closing_costs',
        'cmhc',
        'difficult_situation',
        'private_lending',
        'investment'
    ]
    
    def __init__(self):
        """Initialize intent classifier"""
        # Compile regex patterns for faster matching
        self.compiled_patterns = {}
        for intent, patterns in self.INTENT_PATTERNS.items():
            self.compiled_patterns[intent] = [
                re.compile(pattern, re.IGNORECASE) for pattern in patterns
            ]
    
    def classify(
        self, 
        text: str, 
        conversation_history: Optional[List[Dict]] = None
    ) -> Dict[str, any]:
        """
        Classify intent from text using rule-based patterns
        
        Args:
            text: User's question/text
            conversation_history: Previous conversation messages for context
            
        Returns:
            Dict with:
                - primary_intent: Main intent detected
                - intents: List of all detected intents with confidence
                - confidence: Overall confidence (high/medium/low)
        """
        text_lower = text.lower().strip()
        
        # Combine with conversation history for context
        full_text = text_lower
        if conversation_history:
            # Use last 3 user messages for context
            for msg in conversation_history[-6:]:
                if msg.get('role') == 'user':
                    full_text += " " + msg.get('content', '').lower()
        
        detected_intents = []
        
        # Check patterns in priority order
        for intent in self.INTENT_PRIORITY:
            patterns = self.compiled_patterns.get(intent, [])
            matches = []
            
            for pattern in patterns:
                if pattern.search(full_text):
                    matches.append(pattern.pattern)
            
            if matches:
                # Calculate confidence based on number of matches
                confidence = 'high' if len(matches) >= 2 else 'medium'
                detected_intents.append({
                    'intent': intent,
                    'confidence': confidence,
                    'matches': len(matches),
                    'patterns_matched': matches[:2]  # Store first 2 patterns
                })
        
        # Determine primary intent (first detected, highest priority)
        primary_intent = None
        overall_confidence = 'low'
        
        if detected_intents:
            primary_intent = detected_intents[0]['intent']
            overall_confidence = detected_intents[0]['confidence']
            
            # Special handling: if multiple intents detected, use most specific
            if len(detected_intents) > 1:
                # Prioritize specific intents over general ones
                specific_intents = ['renewal', 'affordability', 'refinance', 'renovation', 'penalty']
                for intent_data in detected_intents:
                    if intent_data['intent'] in specific_intents:
                        primary_intent = intent_data['intent']
                        overall_confidence = intent_data['confidence']
                        break
        
        return {
            'primary_intent': primary_intent,
            'intents': detected_intents,
            'confidence': overall_confidence,
            'text_analyzed': text_lower[:100]  # Store first 100 chars for debugging
        }
    
    def is_renewal(self, text: str, conversation_history: Optional[List] = None) -> bool:
        """Quick check if this is a renewal question"""
        result = self.classify(text, conversation_history)
        return result['primary_intent'] == 'renewal'
    
    def is_affordability(self, text: str) -> bool:
        """Quick check if this is an affordability question"""
        result = self.classify(text)
        return result['primary_intent'] == 'affordability'
    
    def is_rate_question(self, text: str) -> bool:
        """Quick check if this is a rate question"""
        result = self.classify(text)
        return result['primary_intent'] == 'rates'
    
    def is_refinance(self, text: str, conversation_history: Optional[List] = None) -> bool:
        """Quick check if this is a refinance question"""
        result = self.classify(text, conversation_history)
        return result['primary_intent'] == 'refinance'
    
    def is_renovation(self, text: str, conversation_history: Optional[List] = None) -> bool:
        """Quick check if this is a renovation question"""
        result = self.classify(text, conversation_history)
        return result['primary_intent'] == 'renovation'
    
    def is_difficult_situation(self, text: str, conversation_history: Optional[List] = None) -> bool:
        """Quick check if this indicates a difficult situation"""
        result = self.classify(text, conversation_history)
        return result['primary_intent'] == 'difficult_situation'
    
    def is_cashout_renos(
        self, 
        text: str, 
        conversation_history: Optional[List] = None,
        extracted_info: Optional[Dict] = None
    ) -> bool:
        """
        Check if this is a cash-out refinance for renovations
        Combines renovation + refinance intents
        """
        result = self.classify(text, conversation_history)
        intents = [i['intent'] for i in result['intents']]
        
        # Check if both renovation and refinance are present
        has_renovation = 'renovation' in intents
        has_refinance = 'refinance' in intents or 'refinanc' in text.lower()
        
        # Also check extracted info for goal
        if extracted_info and extracted_info.get('goal') == 'home renos':
            has_renovation = True
        
        # Check for finance-through-mortgage keywords
        finance_keywords = [
            'finance through mortgage', 'finance through', 
            'roll into mortgage', 'cash-out', 'cash out'
        ]
        has_finance_keyword = any(kw in text.lower() for kw in finance_keywords)
        
        if conversation_history:
            for msg in conversation_history[-3:]:
                content = msg.get('content', '').lower()
                if any(kw in content for kw in finance_keywords):
                    has_finance_keyword = True
                    break
        
        return (has_renovation and has_refinance) or (has_renovation and has_finance_keyword)
    
    def get_all_intents(self, text: str, conversation_history: Optional[List] = None) -> List[str]:
        """Get all detected intents (not just primary)"""
        result = self.classify(text, conversation_history)
        return [i['intent'] for i in result['intents']]

