"""
Response Cache for Mortgage AI
Caches common responses to avoid LLM calls and improve performance

Features:
- Redis caching with in-memory fallback
- Pre-cached responses for common questions
- Semantic caching (similar questions → similar responses)
"""

import json
import hashlib
import logging
import time
from typing import Optional, Dict, Any, List, Tuple
from collections import OrderedDict

logger = logging.getLogger(__name__)

# Try to import Redis, but make it optional
try:
    import redis
    REDIS_AVAILABLE = True
except ImportError:
    REDIS_AVAILABLE = False
    logger.warning("Redis not available - caching will use in-memory fallback")

# Try to import embeddings for semantic caching
try:
    from langchain_community.embeddings import HuggingFaceEmbeddings
    EMBEDDINGS_AVAILABLE = True
except ImportError:
    EMBEDDINGS_AVAILABLE = False
    logger.warning("Embeddings not available - semantic caching disabled")


class ResponseCache:
    """Cache common responses to avoid LLM calls"""
    
    # Pre-cached responses for common questions (exact match)
    # Includes FREEZING SCENARIO responses to prevent AI from hanging
    COMMON_QUESTIONS = {
        # Greetings
        "hello": {
            "answer": "Hello! How can I help with your mortgage today?",
            "should_offer_consultation": False,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "greeting",
            "confidence": "low"
        },
        "hi": {
            "answer": "Hi there! How can I assist you today?",
            "should_offer_consultation": False,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "greeting",
            "confidence": "low"
        },
        "hey": {
            "answer": "Hey! What can I help you with?",
            "should_offer_consultation": False,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "greeting",
            "confidence": "low"
        },
        "good morning": {
            "answer": "Good morning! How can I assist you today?",
            "should_offer_consultation": False,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "greeting",
            "confidence": "low"
        },
        "good afternoon": {
            "answer": "Good afternoon! How can I assist you today?",
            "should_offer_consultation": False,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "greeting",
            "confidence": "low"
        },
        "good evening": {
            "answer": "Good evening! How can I assist you today?",
            "should_offer_consultation": False,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "greeting",
            "confidence": "low"
        },
        # Common questions - pre-cached
        "rates": {
            "answer": "Our current mortgage rates vary by term and product. For a 5-year fixed, we're seeing rates around 4.34%, and for variable rates, around 4.00% (Prime - 0.70%). Rates change daily, so I'd recommend checking with our specialist Mandy for the most current rates for your situation. Would you like to fill out an application to get personalized rate quotes?",
            "should_offer_consultation": True,
            "should_ask_for_application": True,
            "is_asking_for_application": True,
            "show_application_form": False,
            "trigger_reason": "rates_question",
            "confidence": "high"
        },
        "how to apply": {
            "answer": "Applying is straightforward! You can fill out our mortgage application online. I'll need some basic information from you first: your income, the property you're looking at (if you have one), and your down payment amount. Would you like to fill out the application now?",
            "should_offer_consultation": True,
            "should_ask_for_application": True,
            "is_asking_for_application": True,
            "show_application_form": False,
            "trigger_reason": "application_question",
            "confidence": "high"
        },
        "yes": {
            "answer": "Great! Let me help you with that. What specific information would you like to know?",
            "should_offer_consultation": False,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "affirmative_response",
            "confidence": "low"
        },
        "yes please": {
            "answer": "Perfect! Let me get that information for you right away.",
            "should_offer_consultation": False,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "affirmative_response",
            "confidence": "low"
        },
        # FREEZING SCENARIO PRE-CACHED RESPONSES
        # These prevent the AI from freezing on common follow-up responses
        "what is your prime rate": {
            "answer": "Our current prime rate is 4.45% from our rate sheets (Monopoly Mortgages, Uptown Financial). This is specific to our Ontario lenders.",
            "should_offer_consultation": False,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "rates",
            "confidence": "high"
        },
        "what are current rates": {
            "answer": "Current rates vary by product. Based on our Ontario rate sheets:\n- 5-year fixed: ~4.5-5.0%\n- 3-year fixed: ~4.75-5.25%\n- Variable: Prime - 0.5% to Prime + 0.5%\n\nPrime rate is 4.45%. Would you like me to check specific rates for your situation?",
            "should_offer_consultation": True,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "rates",
            "confidence": "high"
        },
        "sure": {
            "answer": "Sure thing! Let me help with that.",
            "should_offer_consultation": False,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "affirmative_response",
            "confidence": "low"
        },
        "ok": {
            "answer": "Okay, let's proceed.",
            "should_offer_consultation": False,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "affirmative_response",
            "confidence": "low"
        },
    }
    
    # FREEZING SCENARIO PATTERNS - Context-aware pre-cached responses
    # Format: "question_pattern|context_intent" -> response
    FREEZING_SCENARIO_RESPONSES = {
        # FREEZING SCENARIO 1: "yes please" after "walk you through steps"
        "yes please|breakdown": {
            "answer": """I'll walk you through the mortgage application steps:

1. **Gather Documents**: Income verification (pay stubs, tax returns), property details, and current mortgage statement if applicable.

2. **Credit Check**: We'll run a credit check (with your permission) to see what rates you qualify for.

3. **Rate Selection**: Based on your profile, I'll show you the best rates from our lenders (Monopoly Mortgages, Uptown Financial).

4. **Application**: Fill out the application form with your details.

5. **Approval**: Wait for lender approval (typically 2-5 business days).

6. **Legal Work**: Your lawyer handles the paperwork and funds transfer.

7. **Closing**: Final signing and mortgage funding.

Would you like me to provide more details on any specific step, or shall we get started with your application?""",
            "should_offer_consultation": True,
            "should_ask_for_application": True,
            "is_asking_for_application": True,
            "show_application_form": False,
            "trigger_reason": "breakdown_request",
            "confidence": "high"
        },
        
        # FREEZING SCENARIO 2: "finance through mortgage" for renovations
        "finance through mortgage|renovation": {
            "answer": """For renovation financing through your mortgage, I'll need a few details:

1. **Current Home Value**: What is your home worth approximately?
2. **Remaining Mortgage**: How much is left on your current mortgage?
3. **Renovation Budget**: What's your estimated renovation cost?

In Ontario, you can typically borrow up to 80% of your home's value (minus existing mortgage). So if your home is worth $500,000 with $200,000 remaining, you could potentially access up to $200,000 in equity ($500,000 × 80% - $200,000).

The process involves a cash-out refinance. Closing costs in Ontario are typically $1,500-$5,000.

Could you provide your home value and remaining mortgage amount?""",
            "should_offer_consultation": True,
            "should_ask_for_application": False,
            "is_asking_for_application": False,
            "show_application_form": False,
            "trigger_reason": "renovation_finance",
            "confidence": "high"
        },
    }
    
    # Semantic cache patterns (for fuzzy matching)
    SEMANTIC_PATTERNS = {
        "rates": [
            "what are your rates", "current rates", "mortgage rates", "interest rates",
            "what rate", "rate today", "today's rate", "prime rate"
        ],
        "how to apply": [
            "how do i apply", "application process", "how to get started",
            "apply for mortgage", "mortgage application", "start application"
        ],
        "yes": [
            "yeah", "yep", "yup", "sure", "ok", "okay", "alright", "absolutely",
            "definitely", "of course", "sounds good", "let's do it"
        ],
        "yes please": [
            "yes please", "sure please", "ok please", "please do", "go ahead please"
        ]
    }
    
    def __init__(self, redis_host: str = "localhost", redis_port: int = 6379, redis_db: int = 0):
        """Initialize cache with optional Redis backend and semantic caching"""
        self.redis_client = None
        self.use_redis = False
        
        if REDIS_AVAILABLE:
            try:
                self.redis_client = redis.Redis(
                    host=redis_host,
                    port=redis_port,
                    db=redis_db,
                    decode_responses=True,
                    socket_connect_timeout=2,  # Fast timeout
                    socket_timeout=2
                )
                # Test connection
                self.redis_client.ping()
                self.use_redis = True
                logger.info("✅ Redis cache connected")
            except Exception as e:
                logger.warning(f"Redis not available, using in-memory cache: {e}")
                self.redis_client = None
                self.use_redis = False
        else:
            logger.info("Redis not installed, using in-memory cache only")
        
        # In-memory fallback cache (LRU cache for efficiency)
        self.memory_cache: OrderedDict = OrderedDict()
        self.memory_cache_ttl: Dict[str, float] = {}
        self.max_memory_cache_size = 1000  # Limit memory usage
        
        # Cache statistics for monitoring
        self.cache_hits = 0
        self.cache_misses = 0
        
        # Semantic cache: store embeddings for similar question matching
        self.embeddings = None
        self.semantic_cache: Dict[str, Tuple[List[float], Dict[str, Any]]] = {}  # question_hash -> (embedding, response)
        self.semantic_similarity_threshold = 0.75  # Minimum cosine similarity for match
        self.max_semantic_cache_size = 500  # Limit semantic cache size
        
        if EMBEDDINGS_AVAILABLE:
            try:
                # Use same embedding model as RAG system for consistency
                self.embeddings = HuggingFaceEmbeddings(
                    model_name="sentence-transformers/all-MiniLM-L6-v2",
                    model_kwargs={'device': 'cpu'}
                )
                logger.info("✅ Semantic caching enabled with embeddings")
            except Exception as e:
                logger.warning(f"Failed to initialize embeddings: {e}")
                self.embeddings = None
        else:
            logger.info("Semantic caching disabled (embeddings not available)")
    
    def _generate_cache_key(self, question: str, conversation_context: Optional[Dict] = None) -> str:
        """Generate a cache key from question and context"""
        # Normalize question
        question_normalized = question.strip().lower()
        
        # Include relevant context (last 2 messages for context)
        context_str = ""
        if conversation_context:
            # Only use last 2 messages to keep cache key stable
            recent_messages = conversation_context[-2:] if len(conversation_context) > 2 else conversation_context
            context_str = json.dumps(recent_messages, sort_keys=True)
        
        # Create hash
        key_data = json.dumps({
            'question': question_normalized,
            'context': context_str
        }, sort_keys=True)
        
        return hashlib.md5(key_data.encode()).hexdigest()
    
    def _check_semantic_pattern_match(self, question: str) -> Optional[Dict[str, Any]]:
        """Check if question matches semantic patterns (fuzzy matching)"""
        question_lower = question.strip().lower()
        
        for pattern_key, patterns in self.SEMANTIC_PATTERNS.items():
            for pattern in patterns:
                if pattern in question_lower:
                    # Found a semantic match
                    if pattern_key in self.COMMON_QUESTIONS:
                        logger.debug(f"Cache hit (semantic pattern): {pattern_key}")
                        response = self.COMMON_QUESTIONS[pattern_key].copy()
                        response["cached"] = True
                        response["cache_type"] = "semantic_pattern"
                        return response
        return None
    
    def _check_embedding_similarity(self, question: str) -> Optional[Dict[str, Any]]:
        """Check semantic cache using embedding similarity"""
        if not self.embeddings or not self.semantic_cache:
            return None
        
        try:
            # Generate embedding for current question
            question_embedding = self.embeddings.embed_query(question)
            
            # Find most similar cached question
            best_match = None
            best_similarity = 0.0
            
            for cached_question_hash, (cached_embedding, cached_response) in self.semantic_cache.items():
                # Calculate cosine similarity
                similarity = self._cosine_similarity(question_embedding, cached_embedding)
                
                if similarity > best_similarity and similarity >= self.semantic_similarity_threshold:
                    best_similarity = similarity
                    best_match = cached_response.copy()
                    best_match["cached"] = True
                    best_match["cache_type"] = "semantic_embedding"
                    best_match["similarity"] = similarity
            
            if best_match:
                logger.debug(f"Cache hit (semantic embedding): similarity={best_similarity:.3f}")
                return best_match
        except Exception as e:
            logger.warning(f"Error in semantic similarity check: {e}")
        
        return None
    
    def _cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """Calculate cosine similarity between two vectors"""
        import math
        
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        magnitude1 = math.sqrt(sum(a * a for a in vec1))
        magnitude2 = math.sqrt(sum(a * a for a in vec2))
        
        if magnitude1 == 0 or magnitude2 == 0:
            return 0.0
        
        return dot_product / (magnitude1 * magnitude2)
    
    def get_cached_response(
        self, 
        question: str, 
        conversation_context: Optional[list] = None
    ) -> Optional[Dict[str, Any]]:
        """
        Get cached response if available
        
        Args:
            question: User's question
            conversation_context: Conversation history (list of messages) or context dict
            
        Returns:
            Cached response dict or None if not cached
        """
        question_key = question.strip().lower()
        
        # 1. FIRST: Check FREEZING SCENARIO patterns (context-aware) - PRIORITY for preventing freezes
        # Extract intent from conversation history if available
        current_intent = None
        if conversation_context:
            # If it's a list of messages, check last AI message for intent clues
            if isinstance(conversation_context, list) and len(conversation_context) > 0:
                last_ai_message = None
                for msg in reversed(conversation_context[-3:]):
                    if msg.get('role') == 'assistant' or msg.get('role') == 'ai':
                        last_ai_message = msg.get('content', '').lower()
                        break
                
                # Detect intent from last AI message
                if last_ai_message:
                    if "walk you through" in last_ai_message or "walk through" in last_ai_message or "steps" in last_ai_message or "guide you" in last_ai_message:
                        current_intent = "breakdown"
                    elif "finance them through your mortgage" in last_ai_message or "finance through" in last_ai_message or "renovation" in last_ai_message or "renos" in last_ai_message:
                        current_intent = "renovation"
            
            # If it's a dict, extract intent directly
            elif isinstance(conversation_context, dict):
                current_intent = conversation_context.get('intent', '')
        
        # Check freezing scenario patterns FIRST (before exact match) when context is available
        if current_intent:
            for pattern, response_data in self.FREEZING_SCENARIO_RESPONSES.items():
                if "|" in pattern:
                    question_pattern, intent_pattern = pattern.split("|", 1)
                    # Check if question matches and intent matches
                    if question_pattern in question_key and intent_pattern in current_intent:
                        self.cache_hits += 1
                        logger.info(f"Cache HIT (freezing scenario): '{question}' with intent '{current_intent}'")
                        response = response_data.copy()
                        response["cached"] = True
                        response["cache_type"] = "freezing_scenario"
                        return response
        
        # 2. SECOND: Check exact match cache (FASTEST for simple questions)
        if question_key in self.COMMON_QUESTIONS:
            self.cache_hits += 1
            logger.info(f"Cache HIT (exact match): '{question}'")
            response = self.COMMON_QUESTIONS[question_key].copy()
            response["cached"] = True
            response["cache_type"] = "exact_match"
            return response
        
        # 3. Check semantic pattern matching (fuzzy match)
        pattern_match = self._check_semantic_pattern_match(question)
        if pattern_match:
            self.cache_hits += 1
            return pattern_match
        
        # 4. Check semantic embedding similarity
        embedding_match = self._check_embedding_similarity(question)
        if embedding_match:
            self.cache_hits += 1
            return embedding_match
        
        # 5. Check exact hash cache (Redis or memory)
        cache_key = self._generate_cache_key(question, conversation_context)
        
        if self.use_redis and self.redis_client:
            try:
                cached = self.redis_client.get(f"mortgage_ai:{cache_key}")
                if cached:
                    self.cache_hits += 1
                    logger.info(f"Cache HIT (Redis): '{question[:50]}...'")
                    response = json.loads(cached)
                    response["cached"] = True
                    response["cache_type"] = "redis_hash"
                    return response
            except Exception as e:
                logger.warning(f"Redis cache read error: {e}")
        
        # 6. Check in-memory cache (LRU)
        if cache_key in self.memory_cache:
            # Check TTL
            if time.time() < self.memory_cache_ttl.get(cache_key, 0):
                self.cache_hits += 1
                logger.info(f"Cache HIT (memory): '{question[:50]}...'")
                # Move to end (most recently used)
                response = self.memory_cache.pop(cache_key)
                self.memory_cache[cache_key] = response
                response["cached"] = True
                response["cache_type"] = "memory_hash"
                return response
            else:
                # Expired, remove it
                del self.memory_cache[cache_key]
                if cache_key in self.memory_cache_ttl:
                    del self.memory_cache_ttl[cache_key]
        
        self.cache_misses += 1
        logger.info(f"Cache MISS: '{question[:50]}...'")
        return None
    
    def cache_response(
        self, 
        question: str, 
        conversation_context: Optional[list] = None,
        response: Dict[str, Any] = None,
        ttl: int = 3600
    ):
        """
        Cache a response
        
        Args:
            question: User's question
            conversation_context: Conversation history
            response: Response dict to cache
            ttl: Time to live in seconds (default 1 hour)
        """
        if not response:
            return
        
        cache_key = self._generate_cache_key(question, conversation_context)
        
        # Add cache metadata
        cached_response = response.copy()
        cached_response["cached"] = False  # Mark as not cached (this is the source)
        cached_response["cache_type"] = "semantic"
        
        # Try Redis first
        if self.use_redis and self.redis_client:
            try:
                self.redis_client.setex(
                    f"mortgage_ai:{cache_key}",
                    ttl,
                    json.dumps(cached_response)
                )
                logger.debug(f"Cached in Redis: {cache_key[:8]}... (TTL: {ttl}s)")
            except Exception as e:
                logger.warning(f"Redis cache write error: {e}")
        
        # Cache in memory (LRU)
        self.memory_cache[cache_key] = cached_response
        self.memory_cache_ttl[cache_key] = time.time() + ttl
        
        # Move to end (most recently used)
        self.memory_cache.move_to_end(cache_key)
        
        # Limit memory cache size (LRU eviction)
        while len(self.memory_cache) > self.max_memory_cache_size:
            # Remove oldest entry (first in OrderedDict)
            oldest_key = next(iter(self.memory_cache))
            del self.memory_cache[oldest_key]
            if oldest_key in self.memory_cache_ttl:
                del self.memory_cache_ttl[oldest_key]
        
        # Also cache in semantic cache if embeddings available
        if self.embeddings:
            try:
                question_embedding = self.embeddings.embed_query(question)
                question_hash = hashlib.md5(question.lower().encode()).hexdigest()
                
                # Store in semantic cache
                self.semantic_cache[question_hash] = (question_embedding, cached_response)
                
                # Limit semantic cache size
                if len(self.semantic_cache) > self.max_semantic_cache_size:
                    # Remove oldest entry (simple: remove first)
                    oldest_key = next(iter(self.semantic_cache))
                    del self.semantic_cache[oldest_key]
                
                logger.debug(f"Cached in semantic cache: {question_hash[:8]}...")
            except Exception as e:
                logger.warning(f"Error caching in semantic cache: {e}")
    
    def clear_cache(self):
        """Clear all cached responses"""
        if self.use_redis and self.redis_client:
            try:
                # Clear all mortgage_ai keys
                keys = self.redis_client.keys("mortgage_ai:*")
                if keys:
                    self.redis_client.delete(*keys)
                logger.info("Redis cache cleared")
            except Exception as e:
                logger.warning(f"Error clearing Redis cache: {e}")
        
        self.memory_cache.clear()
        self.memory_cache_ttl.clear()
        logger.info("Memory cache cleared")
    
    def get_cache_stats(self) -> Dict[str, Any]:
        """Get cache statistics"""
        total = self.cache_hits + self.cache_misses
        hit_rate = (self.cache_hits / total * 100) if total > 0 else 0
        
        stats = {
            "hits": self.cache_hits,
            "misses": self.cache_misses,
            "total_queries": total,
            "hit_rate_percent": round(hit_rate, 2),
            "redis_available": self.use_redis,
            "memory_cache_size": len(self.memory_cache),
            "exact_match_cache_size": len(self.COMMON_QUESTIONS),
            "freezing_scenario_cache_size": len(self.FREEZING_SCENARIO_RESPONSES),
            "semantic_cache_size": len(self.semantic_cache),
            "semantic_caching_enabled": self.embeddings is not None
        }
        
        if self.use_redis and self.redis_client:
            try:
                keys = self.redis_client.keys("mortgage_ai:*")
                stats["redis_cache_size"] = len(keys) if keys else 0
            except Exception as e:
                stats["redis_error"] = str(e)
        
        return stats
    
    def pre_warm_cache(self):
        """Pre-warm cache with common questions"""
        logger.info("Pre-warming cache with common questions...")
        
        common_contexts = [
            {'intent': 'greeting', 'has_income': False, 'has_mortgage_amount': False},
            {'intent': 'rates', 'has_income': False, 'has_mortgage_amount': False},
            {'intent': 'breakdown_request', 'has_income': True, 'has_mortgage_amount': True},
            {'intent': 'renovation_finance', 'has_income': True, 'has_mortgage_amount': True},
        ]
        
        # Cache common questions with different contexts
        common_questions = [
            "hello", "hi", "what are your rates?", 
            "how to apply", "mortgage help"
        ]
        
        for question in common_questions:
            for context in common_contexts:
                # Generate a simple response for caching
                response = {
                    "answer": f"Cached response for: {question}",
                    "should_offer_consultation": False,
                    "should_ask_for_application": False,
                    "is_asking_for_application": False,
                    "show_application_form": False,
                    "trigger_reason": context.get('intent', 'general'),
                    "confidence": "medium",
                    "cached": True
                }
                # Convert context dict to list format for compatibility
                context_list = [{"role": "system", "content": json.dumps(context)}]
                self.cache_response(question, context_list, response)
        
        logger.info(f"Pre-warmed cache with {len(common_questions) * len(common_contexts)} entries")


# Global cache instance (singleton pattern)
_cache_instance: Optional[ResponseCache] = None


def get_cache(redis_host: str = "localhost", redis_port: int = 6379, redis_db: int = 0) -> ResponseCache:
    """Get or create the global cache instance"""
    global _cache_instance
    if _cache_instance is None:
        _cache_instance = ResponseCache(redis_host, redis_port, redis_db)
    return _cache_instance

