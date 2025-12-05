"""
Error Recovery System
Provides graceful degradation, clarification questions, alternative approaches,
and empathy for uncertainty
"""

import json
import random
import logging
import os
from typing import Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)


class ErrorRecovery:
    """
    Handles errors gracefully with:
    - Graceful degradation: Never says "I couldn't process"
    - Clarification questions: "Did you mean X?" when uncertain
    - Alternative approaches: Offers different way to get info
    - Empathy for uncertainty: Special handling for "not sure" users
    """
    
    def __init__(self, empathy_responses_path: Optional[str] = None):
        """
        Initialize error recovery system
        
        Args:
            empathy_responses_path: Path to empathy_responses.json file
        """
        self.empathy_responses = self._load_empathy_responses(empathy_responses_path)
    
    def handle_error(
        self,
        error_type: str,
        user_input: str,
        context: Optional[Dict] = None,
        conversation_state: Optional[any] = None
    ) -> Dict[str, any]:
        """
        Handle errors gracefully with appropriate recovery strategy
        
        Args:
            error_type: Type of error ('parse_failure', 'unclear_number', 'uncertainty', 'loop', 'timeout')
            user_input: User's input that caused the error
            context: Additional context (intent, extracted_info, etc.)
            conversation_state: ConversationState instance
            
        Returns:
            Dict with:
                - response: Recovery response
                - strategy: Recovery strategy used
                - requires_clarification: Whether clarification is needed
        """
        context = context or {}
        
        if error_type == 'parse_failure':
            return self._handle_parse_failure(user_input, context)
        elif error_type == 'unclear_number':
            return self._handle_unclear_number(user_input, context)
        elif error_type == 'uncertainty':
            return self._handle_uncertainty(user_input, context, conversation_state)
        elif error_type == 'loop':
            return self._handle_loop(user_input, context, conversation_state)
        elif error_type == 'timeout':
            return self._handle_timeout(user_input, context)
        else:
            return self._handle_generic_error(user_input, context)
    
    def generate_clarification(
        self,
        user_input: str,
        possible_meanings: List[str],
        context: Optional[Dict] = None
    ) -> str:
        """
        Generate clarification question
        
        Args:
            user_input: User's unclear input
            possible_meanings: List of possible interpretations
            context: Additional context
            
        Returns:
            Clarification question
        """
        if not possible_meanings:
            return "I want to make sure I understand correctly. Could you rephrase that?"
        
        if len(possible_meanings) == 1:
            return f"Just to clarify, did you mean {possible_meanings[0]}?"
        
        # Multiple possibilities
        options = ", ".join(possible_meanings[:-1]) + f", or {possible_meanings[-1]}"
        return f"I see you mentioned a number. Is that your {options}?"
    
    def offer_alternative_approach(
        self,
        question_type: str,
        context: Optional[Dict] = None
    ) -> str:
        """
        Offer alternative approach when user is stuck
        
        Args:
            question_type: Type of question (home_value, income, mortgage_balance, rate)
            context: Additional context
            
        Returns:
            Alternative approach message
        """
        alternatives = {
            'home_value': [
                "No problem! We can estimate your home value using: 1) Similar homes in your area, 2) Your purchase price plus any improvements you've made, or 3) Online estimators like HouseSigma or Zillow. Which method would work best for you?",
                "That's perfectly fine! We can work with an approximate value. Could you provide a general range for your home's value, or would you prefer I help estimate based on your location and property type?",
                "It's common not to know the precise value. We can use comparable properties, your original purchase details, or online tools to get an estimate. What's easiest for you?"
            ],
            'income': [
                "No problem! We can work with an estimate. Is your income roughly in the $50k-$100k range, or higher? Or if you'd like, I can help you estimate based on your job or industry.",
                "That's perfectly fine. We can work with an approximate range. Could you provide a general range for your annual income, such as $50,000-$100,000, or would you prefer I help estimate based on your profession or industry?",
                "It's okay not to know the exact figure. We can use a general estimate or I can help you calculate it based on your employment details."
            ],
            'mortgage_balance': [
                "No worries! We can figure out your mortgage balance a few ways: 1) Check your most recent mortgage statement, 2) Tell me when you bought and what you paid, and I'll estimate based on typical paydown, or 3) If you know your original mortgage amount and how long you've had it, I can calculate it. Which is easiest?",
                "That's fine. We can work with an estimate. If you could provide the approximate purchase price and when you purchased, I can help estimate your current balance. Alternatively, we can use typical mortgage paydown schedules.",
                "Don't stress about the exact balance. We can use your mortgage documents, original loan details, or even a general estimate based on your purchase history. What information do you have readily available?"
            ],
            'rate': [
                "No problem! We can figure out your rate a few ways: 1) Check your mortgage statement or documents, 2) Tell me roughly when you got your mortgage and I can estimate based on rates at that time, or 3) Give me a range like 3-4% or 5-6% and we'll work with that. What's easiest?",
                "That's acceptable. We can work with an approximate rate. Could you provide a general range, such as 3-4% or 5-6%, or would you prefer I help estimate based on when you obtained your mortgage?",
                "It's common to forget your exact rate. We can look at your documents, estimate based on your mortgage start date, or use a general range. Which option works best for you?"
            ],
            'general': [
                "No problem! Let's try a different approach. What information do you have readily available?",
                "That's okay! We can work with estimates or I can help you find that information another way.",
                "No worries! Let's figure this out together. What's the easiest way for you to provide this information?"
            ]
        }
        
        options = alternatives.get(question_type, alternatives['general'])
        return random.choice(options)
    
    def get_empathy_response(
        self,
        category: str,
        tone: str = 'casual'
    ) -> str:
        """
        Get empathy response for uncertainty
        
        Args:
            category: Empathy category (qualification_uncertainty, dont_know_answer, etc.)
            tone: User's tone (casual/formal)
            
        Returns:
            Empathy response
        """
        responses = self.empathy_responses.get(category, [])
        if not responses:
            # Fallback
            return "I understand - that's completely normal! Let me help you figure this out."
        
        return random.choice(responses)
    
    def _handle_parse_failure(self, user_input: str, context: Dict) -> Dict[str, any]:
        """Handle parsing failure"""
        # Check if number was mentioned but unclear
        if context.get('number_mentioned_but_unclear'):
            return {
                'response': self._handle_unclear_number(user_input, context)['response'],
                'strategy': 'clarification',
                'requires_clarification': True
            }
        
        # Generic parse failure
        return {
            'response': "I want to make sure I understand your question correctly. Could you rephrase it or provide a bit more detail?",
            'strategy': 'graceful_degradation',
            'requires_clarification': True
        }
    
    def _handle_unclear_number(self, user_input: str, context: Dict) -> Dict[str, any]:
        """Handle unclear number mention"""
        intent = context.get('intent')
        last_question = context.get('last_ai_question', '')
        
        # Infer possible meanings from context
        possible_meanings = []
        
        if 'income' in last_question.lower() or intent == 'affordability':
            possible_meanings.append('income')
        if 'home value' in last_question.lower() or 'worth' in last_question.lower():
            possible_meanings.append('home value')
        if 'mortgage' in last_question.lower() or 'balance' in last_question.lower():
            possible_meanings.append('mortgage balance')
        if 'renovation' in last_question.lower() or 'reno' in last_question.lower():
            possible_meanings.append('renovation budget')
        
        # If no context, provide general options
        if not possible_meanings:
            possible_meanings = ['home value', 'mortgage amount', 'income', 'renovation budget']
        
        response = self.generate_clarification(user_input, possible_meanings, context)
        
        return {
            'response': response,
            'strategy': 'clarification',
            'requires_clarification': True
        }
    
    def _handle_uncertainty(
        self,
        user_input: str,
        context: Dict,
        conversation_state: Optional[any]
    ) -> Dict[str, any]:
        """Handle user uncertainty"""
        uncertainty_type = context.get('uncertainty_type', 'general')
        tone = context.get('tone', 'casual')
        
        # Map uncertainty type to empathy category
        category_map = {
            'qualification': 'qualification_uncertainty',
            'affordability': 'affordability_uncertainty',
            'refinance': 'refinance_uncertainty',
            'general': 'general_uncertainty'
        }
        
        category = category_map.get(uncertainty_type, 'general_uncertainty')
        empathy = self.get_empathy_response(category, tone)
        
        # Check if we should offer alternative approach
        if conversation_state and conversation_state.should_change_approach():
            # Determine what question type we're stuck on
            last_question = conversation_state.last_question or ''
            question_type = self._infer_question_type(last_question)
            alternative = self.offer_alternative_approach(question_type, context)
            
            return {
                'response': f"{empathy} {alternative}",
                'strategy': 'alternative_approach',
                'requires_clarification': False
            }
        
        return {
            'response': empathy,
            'strategy': 'empathy',
            'requires_clarification': False
        }
    
    def _handle_loop(
        self,
        user_input: str,
        context: Dict,
        conversation_state: Optional[any]
    ) -> Dict[str, any]:
        """Handle conversation loop"""
        if not conversation_state:
            return self._handle_generic_error(user_input, context)
        
        # Get loop description
        is_loop, loop_description = conversation_state.detect_loop()
        
        if is_loop:
            # Offer alternative approach
            last_question = conversation_state.last_question or ''
            question_type = self._infer_question_type(last_question)
            alternative = self.offer_alternative_approach(question_type, context)
            
            empathy = self.get_empathy_response('repeated_not_sure', context.get('tone', 'casual'))
            
            return {
                'response': f"{empathy} {alternative}",
                'strategy': 'alternative_approach',
                'requires_clarification': False
            }
        
        return self._handle_generic_error(user_input, context)
    
    def _handle_timeout(self, user_input: str, context: Dict) -> Dict[str, any]:
        """Handle timeout error"""
        return {
            'response': "I'm having a bit of trouble processing that. Could you rephrase your question?",
            'strategy': 'graceful_degradation',
            'requires_clarification': True
        }
    
    def _handle_generic_error(self, user_input: str, context: Dict) -> Dict[str, any]:
        """Handle generic error"""
        return {
            'response': "I want to make sure I understand your question correctly. Could you rephrase it or provide more details?",
            'strategy': 'graceful_degradation',
            'requires_clarification': True
        }
    
    def _infer_question_type(self, question: str) -> str:
        """Infer question type from question text"""
        question_lower = question.lower()
        
        if 'home value' in question_lower or 'worth' in question_lower:
            return 'home_value'
        elif 'income' in question_lower or 'salary' in question_lower or 'earn' in question_lower:
            return 'income'
        elif 'mortgage' in question_lower or 'balance' in question_lower or 'owe' in question_lower:
            return 'mortgage_balance'
        elif 'rate' in question_lower or 'interest' in question_lower:
            return 'rate'
        else:
            return 'general'
    
    def _load_empathy_responses(self, path: Optional[str] = None) -> Dict[str, List[str]]:
        """Load empathy responses from JSON file"""
        if path is None:
            # Default path
            path = os.path.join(os.path.dirname(__file__), 'empathy_responses.json')
        
        try:
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            logger.warning(f"Failed to load empathy responses from {path}: {e}")
        
        # Fallback default responses
        return {
            'qualification_uncertainty': [
                "It's completely normal to be unsure about qualification! Lenders look at multiple factors.",
                "Many people are uncertain about qualification - that's why I'm here to help!",
            ],
            'dont_know_answer': [
                "No problem at all! Many homeowners aren't sure about exact numbers.",
                "That's perfectly okay! We can work with estimates or I can help you figure it out.",
            ],
            'general_uncertainty': [
                "I understand your uncertainty - that's completely normal!",
                "No worries at all! I'm here to help you figure this out.",
            ],
            'repeated_not_sure': [
                "I understand this might be difficult to answer. Let's try a different approach.",
                "No problem - let's work together to find the information we need.",
            ]
        }



