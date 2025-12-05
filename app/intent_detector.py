"""
Enhanced Intent Detection System
Comprehensive intent detection with context-awareness, uncertainty detection,
slang/casual detection, follow-up detection, and typo tolerance
"""

import re
import logging
from typing import Dict, List, Optional, Tuple
from collections import Counter
from difflib import SequenceMatcher

logger = logging.getLogger(__name__)


class IntentDetector:
    """
    Enhanced intent detection system with 50+ patterns, context-awareness,
    uncertainty detection, slang/casual detection, follow-up detection, and typo tolerance
    """
    
    # Comprehensive intent patterns (50+ patterns)
    INTENT_PATTERNS = {
        # Social/Greeting Intents (checked first)
        'greeting': [
            r'\b(hello|hi|hey|good morning|good afternoon|good evening|good night)\b',
            r'^(hello|hi|hey)[!?.,]*$',
            # Slang/casual greetings
            r'\b(sup|yo|howdy|wassup|what\'?s up|whats up|what\'?s good|whats good)\b',
            r'\b(hey there|hiya|greetings|aloha|hola|g\'?day|gday)\b',
            r'\b(what\'?s happening|whats happening|what\'?s going on|whats going on)\b',
            r'\b(morning|afternoon|evening)\b',
        ],
        
        'how_are_you': [
            r'\b(how are you|how are u|how\'?s it going|how you doing|how are things)\b',
            r'\b(how do you do|how\'?s everything|how\'?s life)\b',
            r'\b(what\'?s up|how have you been|how ya doing|how you been)\b',
            r'\b(how is everything|how are things going|how\'?s your day)\b',
        ],
        
        'thanks': [
            r'\b(thank you|thanks|appreciate it|thank you so much|thanks a lot)\b',
            r'\b(much appreciated|appreciate|grateful|ty|thx)\b',
        ],
        
        'goodbye': [
            r'\b(bye|goodbye|see you|talk later|have a good day|take care)\b',
            r'\b(see ya|later|gotta go|talk to you later)\b',
        ],
        
        # Business Intents
        'refinance': [
            r'\b(refinanc|refi)\w*\b',
            r'\b(cash.?out|cashout|home equity|heloc)\b',
            r'\b(switch.*lender|change.*mortgage|new mortgage|better rate)\b',
            r'\b(lower.*payment|reduce.*payment|save.*money|pay less)\b',
            r'\b(equity.*take|take.*equity|access.*equity)\b',
        ],
        
        'renovation': [
            r'\b(reno|renovation|renovate|home reno|home improvement|remodel|remodeling)\b',
            r'\b(upgrade.*home|fix.*up|home repair|home project)\b',
            r'\b(finance.*renovation|pay.*renovation|fund.*renovation)\b',
            r'\b(borrow.*reno|loan.*reno|mortgage.*reno)\b',
        ],
        
        'renewal': [
            r'\b(renew|renewal|renewing|mortgage ending|mortgage matures?|maturity date)\b',
            r'\b(mortgage.*renewing.*soon|renewal.*checklist|renewal.*advice)\b',
            r'\b(break.*penalty|mortgage.*penalty|ird|interest.*rate.*differential)\b',
            r'\b(blend.*extend|switch.*lender.*renewal)\b',
            r'\b(mortgage expires?|mortgage due|when.*mortgage.*end|mortgage.*coming.*end)\b',
            r'\b(blend and extend|blend extend|renew.*option|renewal option)\b',
            r'\b(current mortgage|existing mortgage|my mortgage)\b',
        ],
        
        'affordability': [
            r'\b(how much.*qualify|qualify for|afford|affordability|maximum.*borrow|max.*loan)\b',
            r'\b(what.*can.*afford|how much.*can.*buy|prequalify|pre-qualify)\b',
            r'\b(income.*mortgage|salary.*mortgage|down payment.*income)\b',
            r'\b(how much.*house|what.*price.*range|budget.*home)\b',
            r'\b(mortgage.*affordability.*calculator|calculate.*what.*i.*can.*afford)\b',
            r'\b(income.*to.*mortgage.*ratio|debt.*service.*ratio|gds|tds.*calculation)\b',
            r'\b(how much.*house.*can.*i.*qualify|mortgage.*qualification|stress.*test.*calculator)\b',
        ],
        
        'what_if_scenario': [
            r'\b(what if|what.*happen.*if|if.*rate|if.*down payment|if.*amortization)\b',
            r'\b(what.*if.*rate.*(?:go|goes|increase|rise|up|drop|decrease|down|change))\b',
            r'\b(what.*if.*(?:put|putting).*down payment|if.*put.*\d+%.*down)\b',
            r'\b(what.*if.*(?:extend|extending).*amortization|if.*amortize.*\d+.*years)\b',
            r'\b(how.*would.*change|how.*would.*affect|impact.*if|difference.*if)\b',
        ],
        
        'down_payment': [
            r'\b(how much.*down payment|minimum.*down payment|down payment.*requirement)\b',
            r'\b(5%.*down payment|first home.*down payment|save.*for.*down payment)\b',
            r'\b(down payment.*assistance|can i buy.*5%.*down|20%.*down payment.*required)\b',
            r'\b(less than.*20%.*down payment|down payment.*enough|down payment.*need)\b',
        ],
        
        'pre_approval': [
            r'\b(get.*pre.?approved|mortgage.*pre.?approval|how.*to.*get.*pre.?approved)\b',
            r'\b(pre.?approval.*letter|mortgage.*pre.?qualification|how.*long.*pre.?approval)\b',
            r'\b(what.*needed.*for.*pre.?approval|pre.?approval.*amount|is.*pre.?approval.*guaranteed)\b',
            r'\b(soft.*credit.*check.*pre.?approval|pre.?approval.*process)\b',
        ],
        
        'first_time_buyer': [
            r'\b(first.?time.*homebuyer|first.?time.*buyer|first.?time.*home.*buyer)\b',
            r'\b(first.?time.*homebuyer|first.?time.*buyer)\b',
            r'\b(buying.*first.*home|buying.*my.*first|never.*owned.*home|never.*owned.*house)\b',
            r'\b(new.*homebuyer|new.*buyer|first.*purchase|first.*property)\b',
            r'\b(never.*bought|never.*purchased|first.*time.*purchasing)\b',
            # Additional training phrases
            r'\b(first time buyer.*ontario|first.?time.*buyer.*in.*ontario)\b',
            r'\b(first.?time.*homebuyer.*programs|first.?time.*buyer.*incentives)\b',
            r'\b(what help.*first time buyer|help.*for.*first time buyer)\b',
            r'\b(first home purchase.*assistance|new homebuyer.*ontario)\b',
            r'\b(never bought.*house.*before|never.*owned.*home.*before)\b',
        ],
        
        'buy': [
            r'\b(buy|purchase|buying|new home|new house|first home|first house)\b',
            r'\b(looking.*buy|want.*buy|interested.*buy|planning.*buy)\b',
            r'\b(house.*hunting|home.*search|property.*search)\b',
        ],
        
        'rates': [
            r'\b(rate|rates|interest rate|mortgage rate|current rate|today\'?s rate|prime rate)\b',
            r'\b(apr|annual percentage rate|fixed rate|variable rate)\b',
            r'\b(what.*rate|rate.*now|best rate|lowest rate|what.*are.*rate)\b',
            r'\b(current.*rate|today.*rate|rate.*today)\b',
            # Additional training phrases
            r'\b(current.*mortgage.*rates|today.*s.*rates|what.*are.*today.*s.*rates)\b',
            r'\b(best.*mortgage.*rates.*ontario|lowest.*mortgage.*rate)\b',
            r'\b(fixed.*vs.*variable.*rates|5 year.*fixed.*rate)\b',
            r'\b(variable.*rate.*mortgage|interest.*rates.*today)\b',
            r'\b(bank.*mortgage.*rates|compare.*mortgage.*rates)\b',
        ],
        
        'mortgage_types': [
            r'\b(fixed.*vs.*variable|variable.*vs.*fixed|which.*rate.*better)\b',
            r'\b(open.*vs.*closed.*mortgage|open.*mortgage|closed.*mortgage)\b',
            r'\b(conventional.*mortgage|high.?ratio.*mortgage|insured.*vs.*uninsured)\b',
            r'\b(convertible.*mortgage|collateral.*mortgage|standard.*charge)\b',
            r'\b(what.*type.*mortgage|which.*mortgage.*type|mortgage.*options)\b',
        ],
        
        'second_mortgage': [
            r'\b(second.*mortgage|second.*mortgage.*vs.*refinance)\b',
            r'\b(heloc|home.*equity.*line.*of.*credit|home.*equity.*loan)\b',
            r'\b(debt.*consolidation.*second|investment.*property.*second)\b',
            r'\b(bridge.*financing|private.*second.*mortgage)\b',
            r'\b(second.*mortgage.*or.*refinance|which.*better.*second.*refinance)\b',
        ],
        
        'reverse_mortgage': [
            r'\b(reverse.*mortgage|chip.*reverse|home.*equity.*conversion)\b',
            r'\b(reverse.*mortgage.*vs.*heloc|reverse.*mortgage.*calculator)\b',
            r'\b(estate.*planning.*reverse|reverse.*mortgage.*interest.*rate)\b',
            r'\b(how.*much.*reverse.*mortgage|reverse.*mortgage.*amount)\b',
            r'\b(pros.*cons.*reverse.*mortgage|reverse.*mortgage.*advantages)\b',
        ],
        
        'investment_property': [
            r'\b(rental.*property.*financing|investment.*property.*mortgage)\b',
            r'\b(down.*payment.*investment.*property|investment.*property.*down.*payment)\b',
            r'\b(stress.*test.*rental|cash.*flow.*positive.*property)\b',
            r'\b(mortgage.*interest.*deductibility|portfolio.*vs.*conventional)\b',
            r'\b(rental.*property.*qualification|how.*qualify.*rental.*property)\b',
        ],
        
        'commercial_mortgage': [
            r'\b(commercial.*mortgage|commercial.*vs.*residential.*lending)\b',
            r'\b(debt.*coverage.*ratio|dcr|loan.*to.*value.*commercial)\b',
            r'\b(bridge.*financing.*commercial|construction.*financing)\b',
            r'\b(cmhc.*multi.?unit.*insurance|commercial.*property.*mortgage)\b',
        ],
        
        'private_mortgage': [
            r'\b(private.*mortgage|when.*use.*private.*mortgage)\b',
            r'\b(private.*mortgage.*rates|private.*vs.*b.?lending)\b',
            r'\b(exit.*strategy.*private|mortgage.*investment.*corporation|mic)\b',
            r'\b(private.*lending|alternative.*financing|hard.*money)\b',
        ],
        
        'application': [
            r'\b(apply|application|form|submit|get.*started|begin|sign.*up)\b',
            r'\b(pre.?approval|preapproval|pre.?qualify|prequalify)\b',
            r'\b(mortgage application|apply.*mortgage|start.*process)\b',
        ],
        
        'penalty': [
            r'\b(penalty|prepayment|break.*mortgage|early.*payment|pay.*off.*early)\b',
            r'\b(discharge|close.*early|terminate.*mortgage|exit.*mortgage)\b',
            r'\b(how.*much.*penalty|penalty.*cost|break.*contract)\b',
        ],
        
        'closing_costs': [
            r'\b(closing.*cost|closing.*fee|cost.*close|fee.*close)\b',
            r'\b(land transfer tax|ltt|title.*insurance|appraisal.*fee)\b',
            r'\b(how.*much.*close|total.*cost|all.*cost|expense)\b',
        ],
        
        'cmhc': [
            r'\b(cmhc|mortgage.*insurance|default.*insurance|high.*ratio)\b',
            r'\b(down.*payment.*less|less.*than.*20|under.*20.*percent)\b',
            r'\b(insurance.*premium|mortgage.*insurance.*cost)\b',
            r'\b(what.*is.*cmhc.*insurance|cmhc.*premiums.*calculator|do.*i.*need.*cmhc)\b',
            r'\b(cmhc.*rates|mortgage.*insurance.*cost|avoid.*cmhc.*insurance)\b',
            r'\b(cmhc.*vs.*genworth|high.*ratio.*mortgage.*insurance)\b',
        ],
        
        'difficult_situation': [
            r'\b(struggling|can\'?t afford|financial hardship|difficulty|behind.*payment)\b',
            r'\b(job loss|unemployed|divorce|health.*issue|grief|foreclosure)\b',
            r'\b(missed.*payment|can\'?t pay|tight budget|money.*problem|financial.*trouble)\b',
            r'\b(barely.*making|scraping.*by|financial.*crisis|emergency)\b',
        ],
        
        'private_lending': [
            r'\b(private.*lend|private.*loan|private.*mortgage|alternative.*lending)\b',
            r'\b(monopoly.*mortgage|hard.*money|bridge.*loan|short.*term.*loan)\b',
            r'\b(need.*quick|fast.*approval|non.*traditional|non.*conventional)\b',
        ],
        
        'investment': [
            r'\b(invest|investment|roi|return.*investment|passive.*income)\b',
            r'\b(equity.*invest|capital.*invest|wealth.*vision|investment.*opportunity)\b',
            r'\b(high.*return|yield|dividend|portfolio)\b',
        ],
        
        'breakdown': [
            r'\b(break.*down|breakdown|explain|walk.*through|guide|show.*how|steps)\b',
            r'\b(how.*work|how.*process|what.*involve|tell.*about)\b',
            r'\b(detail|details|more.*info|information|explain.*more)\b',
        ],
        
        'qualification': [
            r'\b(qualif|eligible|can i qualify|will i qualify|do i qualify)\b',
            r'\b(qualify.*mortgage|mortgage.*qualify|meet.*requirement)\b',
        ],
        
        'geography': [
            r'\b(states|usa|us|united states|america|american)\b',
            r'\b(cater.*states|cater.*usa|serve.*states|serve.*usa)\b',
            r'\b(do you.*states|can you.*states|are you.*states)\b',
            r'\b(ontario only|only ontario|just ontario)\b',
        ],
        
        # Real Estate Intents
        'buying_process': [
            r'\b(steps.*buy.*house|how.*buy.*house|buying.*process|home.*buying.*steps)\b',
            r'\b(what.*steps.*buy|process.*buy.*home|buy.*house.*ontario)\b',
            r'\b(home.*viewing|property.*viewing|what.*look.*viewing)\b',
            r'\b(strong.*offer|competitive.*offer|multiple.*offers|bidding.*war)\b',
            r'\b(make.*offer|writing.*offer|offer.*preparation)\b',
        ],
        
        'selling_process': [
            r'\b(prepare.*home.*sell|staging.*home|home.*preparation|sell.*top.*dollar)\b',
            r'\b(best.*time.*sell|when.*sell.*house|market.*timing)\b',
            r'\b(handle.*multiple.*offers|multiple.*offer.*strategy|offer.*review)\b',
            r'\b(pricing.*strategy|price.*home|home.*valuation|what.*home.*worth)\b',
            r'\b(selling.*process|steps.*sell.*house|how.*sell.*house)\b',
        ],
        
        'market_analysis': [
            r'\b(what.*home.*worth|property.*value|home.*valuation|market.*value)\b',
            r'\b(comparable.*sales|comps|recent.*sales|similar.*properties)\b',
            r'\b(investment.*areas|good.*investment|where.*invest|hotspots)\b',
            r'\b(market.*trends|market.*analysis|real.*estate.*market)\b',
            r'\b(days.*market|dom|sale.*list.*ratio|inventory)\b',
        ],
        
        'condo_knowledge': [
            r'\b(status.*certificate|condo.*status|review.*status.*certificate)\b',
            r'\b(condo.*fees|reserve.*fund|special.*assessment)\b',
            r'\b(condo.*rules|condo.*bylaws|condo.*restrictions)\b',
            r'\b(condo.*vs.*freehold|condo.*freehold|which.*better)\b',
            r'\b(what.*check.*condo|condo.*red.*flags|condo.*issues)\b',
        ],
        
        'real_estate_legal': [
            r'\b(agreement.*purchase.*sale|aps|purchase.*agreement)\b',
            r'\b(important.*clauses|key.*clauses|offer.*clauses)\b',
            r'\b(buyer.*representation|seller.*representation|realtor.*agreement)\b',
            r'\b(disclosure|seller.*disclosure|latent.*defects)\b',
            r'\b(deposit|earnest.*money|offer.*deposit)\b',
        ],
        
        'negotiation': [
            r'\b(negotiate.*price|negotiation.*strategy|how.*negotiate)\b',
            r'\b(best.*price|get.*deal|negotiate.*offer)\b',
            r'\b(anchoring|concession|negotiation.*tactics)\b',
        ],
        
        'real_estate_investment': [
            r'\b(analyze.*rental|rental.*analysis|investment.*property.*analysis)\b',
            r'\b(cash.*flow|cap.*rate|cash.*on.*cash|grm|gross.*rent.*multiplier)\b',
            r'\b(irr|internal.*rate.*return|debt.*coverage.*ratio|dcr)\b',
            r'\b(rental.*yield|investment.*metrics|property.*investment)\b',
        ],
        
        # Integrated Real Estate Intents
        'property_search': [
            r'\b(what.*can.*buy.*for|homes.*for.*\$\d+|properties.*budget)\b',
            r'\b(homes.*in|properties.*in|houses.*in|condos.*in)\b',
            r'\b(condos.*vs.*townhouses|townhouse.*vs.*condo|what.*type.*property)\b',
            r'\b(best.*neighborhoods|good.*areas|where.*live|neighborhood.*recommendations)\b',
            r'\b(property.*search|looking.*for.*house|find.*home|search.*properties)\b',
            r'\b(what.*buy|what.*afford|affordable.*areas)\b',
        ],
        
        'selling_advice': [
            r'\b(how.*sell.*house|prepare.*home.*sale|selling.*my.*house)\b',
            r'\b(what.*home.*worth|home.*value|property.*value|worth.*sell)\b',
            r'\b(selling.*timeline|how.*long.*sell|time.*sell.*house)\b',
            r'\b(real.*estate.*commission|realtor.*commission|agent.*fees)\b',
            r'\b(staging.*home|prepare.*sell|get.*ready.*sell)\b',
        ],
        
        'market_conditions': [
            r'\b(current.*real.*estate.*market|housing.*market|real.*estate.*market)\b',
            r'\b(is.*good.*time.*buy|good.*time.*sell|market.*timing)\b',
            r'\b(housing.*market.*trends|market.*trends|price.*trends)\b',
            r'\b(price.*predictions|market.*forecast|where.*prices.*going)\b',
            r'\b(bubble.*concerns|market.*bubble|overvalued|crash)\b',
            r'\b(buyers.*market|sellers.*market|balanced.*market)\b',
        ],
        
        'affordability_integrated': [
            r'\b(how.*much.*house.*afford|what.*can.*afford|affordability)\b',
            r'\b(how.*much.*home.*afford|budget.*house|price.*range.*afford)\b',
            r'\b(what.*price.*home|maximum.*price|affordable.*price)\b',
        ],
        
        'question': [
            r'\b(you don\'?t|you dont|you do not)\b.*\?',
            r'\b(do you|can you|are you|will you|would you)\b.*\?',
            r'\b(is it|does it|will it|can it)\b.*\?',
            r'^.*\?$',  # Any sentence ending with ?
        ],
        
        'out_of_scope': [
            # Tax advice - MORE SPECIFIC patterns (must be clearly tax-related, not mortgage-related)
            r'\b(tax.*advice|tax.*professional|tax.*accountant|tax.*advisor)\b',
            r'\b(income.*tax.*return|tax.*form|t4|t5|tax.*bracket)\b',
            r'\b(capital.*gains.*tax|tax.*deductible|write.?off.*tax)\b',
            r'\b(cra.*question|irs.*question|tax.*filing|file.*taxes)\b',
            # DO NOT match: property tax, land transfer tax, tax rebate, tax credit (these are mortgage topics!)
            r'\b(should.*invest|invest.*stock|invest.*stocks|investing.*stock)\b',  # Investment advice patterns
            # Legal advice - catch "lawyer" even with mortgage context
            r'\b(need.*lawyer|recommend.*lawyer|lawyer.*for|attorney.*for)\b',
            r'\b(legal.*advice|attorney|contract.*dispute|sue|lawsuit|legal.*issue)\b',
            r'\b(contract.*review|legal.*document|legal.*matter)\b',
            # Investment advice - more patterns
            r'\b(stock.*market|invest.*stock|invest.*stocks|crypto|bitcoin|ethereum|rrsp|tfsa|etf|mutual fund)\b',
            r'\b(investment.*advice|portfolio|trading|securities|should.*invest)\b',
            # Home repair (non-mortgage related) - catch recommendations
            r'\b(recommend.*contractor|good.*contractor|contractor.*recommendation)\b',
            r'\b(contractor|plumber|electrician|roofer|hvac|home.*repair|appliance.*repair)\b',
            r'\b(renovation.*cost|repair.*cost|maintenance.*cost)\b',
            # Insurance (non-mortgage related) - catch "best" insurance questions
            r'\b(best.*life.*insurance|best.*car.*insurance|best.*auto.*insurance|best.*health.*insurance)\b',
            r'\b(life.*insurance|car.*insurance|auto.*insurance|health.*insurance)\b',
            r'\b(insurance.*coverage|insurance.*policy|insurance.*claim)\b',
            # Other finance (non-mortgage)
            r'\b(credit.*card|debt.*consolidation|car.*loan|auto.*loan|personal.*loan)\b',
            r'\b(student.*loan|line.*of.*credit|credit.*score.*improvement)\b',
            # Personal advice
            r'\b(should.*divorce|get.*divorce|getting.*divorce|relationship.*advice|marriage.*counseling|divorce.*advice|family.*advice)\b',
            r'\b(personal.*advice|life.*advice|counseling)\b',
            # Emotional support
            r'\b(sad|depressed|anxious|stressed|worried|afraid|scared|fearful)\b',
            r'\b(happy|excited|emotional|feeling|mental.*health|therapy|counselor|psychologist)\b',
            # Personal/philosophical
            r'\b(life.*meaning|meaning.*of.*life|purpose.*in.*life|find.*purpose|my.*purpose|philosophy|existential)\b',
            r'\b(happiness|success|future|destiny|god|religion|spiritual|faith)\b',
            # Small talk
            r'\b(weather|sports|movie|movies|music|tv.*show|celebrity|actor|actress)\b',
            r'\b(food|restaurant|travel|vacation|trip|hobby|hobbies|game|gaming)\b',
        ],
    }
    
    # Intent priority (higher priority checked first)
    # CRITICAL: Mortgage-specific intents MUST come BEFORE out_of_scope
    INTENT_PRIORITY = [
        # Level 1: Social intents (highest priority for greetings)
        'greeting', 'how_are_you', 'thanks', 'goodbye',
        
        # Level 2: What-if scenarios (high priority - specific calculations)
        'what_if_scenario',
        
        # Level 3: Mortgage-specific intents (MUST come before out_of_scope)
        # More specific intents first, then general ones
        'first_time_buyer',  # First-time buyer has highest priority among mortgage intents
        'down_payment', 'pre_approval', 'cmhc',  # Specific mortgage topics
        'rates', 'affordability',  # Rate and affordability queries
        'mortgage_types', 'second_mortgage', 'reverse_mortgage',  # Mortgage product types
        'investment_property', 'commercial_mortgage', 'private_mortgage',  # Property types
        'renewal',  # Renewal has high priority (common question)
        'affordability_integrated',  # Integrated mortgage + real estate (highest priority for affordability)
        'buying_process', 'selling_process', 'market_analysis',  # Real estate processes
        'property_search', 'selling_advice', 'market_conditions',  # Integrated real estate intents
        'condo_knowledge', 'real_estate_legal', 'negotiation',  # Real estate specific
        'real_estate_investment',  # Real estate investment analysis
        'affordability',  # Basic affordability (fallback)
        'buy', 'refinance', 'renovation',  # General mortgage actions
        'application', 'penalty', 'closing_costs',  # Process-related
        'qualification', 'breakdown', 'difficult_situation', 'private_lending',
        
        # Level 3: Questions and geography
        'question', 'geography',
        
        # Level 4: Out-of-scope (checked LAST, after all mortgage intents)
        'out_of_scope',
        
        # Level 5: Investment (separate from out_of_scope for now)
        'investment'
    ]
    
    # Uncertainty phrases
    UNCERTAINTY_PATTERNS = [
        r'\b(unsure|not sure|don\'?t know|dont know|uncertain|not certain)\b',
        r'\b(unsure if|wondering if|don\'?t know if|dont know if)\b',
        r'\b(maybe|might|possibly|perhaps|i wonder|wondering)\b',
        r'\b(confused|confusion|unclear|not clear)\b',
        r'\b(idk|i have no idea|no idea|not really sure)\b',
    ]
    
    # Slang/casual indicators
    SLANG_PATTERNS = [
        r'\b(sup|yo|howdy|wassup|what\'?s up|whats up|what\'?s good)\b',
        r'\b(hey yo|hiya|g\'?day|gday|aloha|hola)\b',
        r'\b(yeah|yep|nope|nah|sure|ok|okay|cool|awesome)\b',
        r'\b(gonna|wanna|gotta|lemme|imma)\b',
    ]
    
    # Follow-up response indicators (short, affirmative responses)
    FOLLOW_UP_PATTERNS = [
        r'^(yes|yeah|yep|sure|ok|okay|no|nope|not really|i do|i have)\b',
        r'^(yes|yeah|sure|ok).*please',
        r'^(go ahead|sure thing|absolutely|definitely)',
    ]
    
    # Common mortgage term typos (for fuzzy matching)
    MORTGAGE_TYPO_MAP = {
        'refinanc': ['refinance', 'refinancing', 'refi', 'refin'],
        'reno': ['renovation', 'renovate', 'renovating', 'renos'],
        'mortgage': ['mortage', 'mortagge', 'mortgag'],
        'qualif': ['qualify', 'qualification', 'qualifying'],
        'afford': ['affordability', 'affordable', 'affording'],
    }
    
    def __init__(self):
        """Initialize intent detector with compiled patterns"""
        # Compile regex patterns for faster matching
        self.compiled_patterns = {}
        for intent, patterns in self.INTENT_PATTERNS.items():
            self.compiled_patterns[intent] = [
                re.compile(pattern, re.IGNORECASE) for pattern in patterns
            ]
        
        # Compile uncertainty patterns
        self.uncertainty_patterns = [
            re.compile(pattern, re.IGNORECASE) for pattern in self.UNCERTAINTY_PATTERNS
        ]
        
        # Compile slang patterns
        self.slang_patterns = [
            re.compile(pattern, re.IGNORECASE) for pattern in self.SLANG_PATTERNS
        ]
        
        # Compile follow-up patterns
        self.follow_up_patterns = [
            re.compile(pattern, re.IGNORECASE) for pattern in self.FOLLOW_UP_PATTERNS
        ]
    
    def detect(
        self,
        text: str,
        conversation_history: Optional[List[Dict]] = None,
        extracted_info: Optional[Dict] = None
    ) -> Dict[str, any]:
        """
        Comprehensive intent detection with all features
        
        Args:
            text: User's input text
            conversation_history: Previous conversation messages
            extracted_info: Already extracted information
            
        Returns:
            Dict with:
                - primary_intent: Main intent detected
                - intents: List of all detected intents
                - confidence: Overall confidence
                - has_uncertainty: Whether user expresses uncertainty
                - uncertainty_type: Type of uncertainty if detected
                - is_slang: Whether user used slang/casual language
                - is_follow_up: Whether this is a follow-up response
                - is_social: Whether this is a social intent
                - tone: Detected tone (casual/formal)
        """
        text_lower = text.lower().strip()
        
        # Normalize text with typo tolerance
        normalized_text = self._normalize_with_typos(text_lower)
        
        # Detect tone
        tone = self._detect_tone(text, normalized_text)
        
        # Detect uncertainty
        uncertainty_result = self._detect_uncertainty(normalized_text)
        
        # Detect slang/casual
        is_slang = self._detect_slang(normalized_text)
        
        # Detect follow-up
        is_follow_up = self._detect_follow_up(text_lower, conversation_history)
        
        # Combine with conversation history for context
        full_text = normalized_text
        if conversation_history:
            # Use last 3 user messages for context
            for msg in conversation_history[-6:]:
                if msg.get('role') == 'user':
                    full_text += " " + self._normalize_with_typos(msg.get('content', '').lower())
        
        # Detect intents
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
                    'patterns_matched': matches[:2]
                })
        
        # Determine primary intent
        primary_intent = None
        overall_confidence = 'low'
        is_social = False
        is_first_time_buyer = False
        
        if detected_intents:
            # CRITICAL: Check mortgage intents FIRST, before out_of_scope
            # This prevents mortgage questions from being misclassified as out_of_scope
            
            # Step 1: Check for first-time buyer (highest priority mortgage intent)
            first_time_buyer_intent = next((i for i in detected_intents if i['intent'] == 'first_time_buyer'), None)
            if first_time_buyer_intent:
                primary_intent = 'first_time_buyer'
                overall_confidence = first_time_buyer_intent['confidence']
                is_first_time_buyer = True
                logger.info("✅ First-time buyer intent detected (priority override)")
            else:
                # Step 2: Check for other mortgage intents (more specific first)
                mortgage_intents = ['down_payment', 'pre_approval', 'cmhc', 'rates', 'affordability',
                                   'buy', 'refinance', 'renewal', 'renovation', 
                                   'application', 'penalty', 'closing_costs', 
                                   'qualification', 'breakdown']
                mortgage_intent = next((i for i in detected_intents if i['intent'] in mortgage_intents), None)
                if mortgage_intent:
                    primary_intent = mortgage_intent['intent']
                    overall_confidence = mortgage_intent['confidence']
                    logger.info(f"✅ Mortgage intent detected: {primary_intent}")
                else:
                    # Step 3: Only NOW check for out_of_scope (after all mortgage intents)
                    out_of_scope_intent = next((i for i in detected_intents if i['intent'] == 'out_of_scope'), None)
                    if out_of_scope_intent:
                        primary_intent = 'out_of_scope'
                        overall_confidence = out_of_scope_intent['confidence']
                        logger.info(f"⚠️ Out-of-scope detected: {out_of_scope_intent.get('intent')}")
                    else:
                        # Step 4: Use first detected intent as fallback
                        primary_intent = detected_intents[0]['intent']
                        overall_confidence = detected_intents[0]['confidence']
            
            # Check if it's a social intent
            is_social = primary_intent in ['greeting', 'how_are_you', 'thanks', 'goodbye']
            
            # Special handling: if multiple intents detected, use most specific
            # BUT: out_of_scope takes priority over everything except social
            if len(detected_intents) > 1 and primary_intent != 'out_of_scope':
                specific_intents = ['renewal', 'affordability', 'refinance', 'renovation', 'penalty']
                for intent_data in detected_intents:
                    if intent_data['intent'] in specific_intents:
                        primary_intent = intent_data['intent']
                        overall_confidence = intent_data['confidence']
                        break
        
        # Context-aware adjustments
        if conversation_history and not primary_intent:
            # Check if this is a follow-up to a specific question
            last_ai_msg = self._get_last_ai_message(conversation_history)
            if last_ai_msg:
                last_ai_lower = last_ai_msg.lower()
                if 'walk you through' in last_ai_lower or 'break down' in last_ai_lower:
                    primary_intent = 'breakdown'
                    overall_confidence = 'medium'
                elif 'finance them through' in last_ai_lower or 'renovation' in last_ai_lower:
                    primary_intent = 'renovation'
                    overall_confidence = 'medium'
                elif 'income' in last_ai_lower and is_follow_up:
                    primary_intent = 'affordability'
                    overall_confidence = 'medium'
        
        # Detect if this is a question
        is_question = self._is_question(text, normalized_text, detected_intents)
        
        # Detect out-of-scope category if out_of_scope intent detected
        out_of_scope_category = None
        if primary_intent == 'out_of_scope':
            out_of_scope_category = self._detect_out_of_scope_category(normalized_text, full_text)
        
        return {
            'primary_intent': primary_intent,
            'intents': detected_intents,
            'confidence': overall_confidence,
            'has_uncertainty': uncertainty_result['has_uncertainty'],
            'uncertainty_type': uncertainty_result['uncertainty_type'],
            'is_slang': is_slang,
            'is_follow_up': is_follow_up,
            'is_social': is_social,
            'is_question': is_question,
            'is_out_of_scope': primary_intent == 'out_of_scope',
            'out_of_scope_category': out_of_scope_category,
            'tone': tone,
            'text_analyzed': text_lower[:100]
        }
    
    def _detect_out_of_scope_category(self, normalized_text: str, full_text: str) -> Optional[str]:
        """Detect specific out-of-scope category"""
        # CRITICAL: Check for mortgage-related tax topics FIRST (these are NOT out-of-scope)
        mortgage_tax_phrases = [
            'property tax', 'land transfer tax', 'tax rebate', 'tax credit',
            'first-time buyer tax', 'home buyers plan', 'rrsp tax', 'mortgage tax'
        ]
        if any(phrase in normalized_text for phrase in mortgage_tax_phrases):
            # This is a mortgage question, not a tax question - return None to keep it in mortgage scope
            logger.info("✅ Mortgage-related tax topic detected - keeping in mortgage scope")
            return None
        
        out_of_scope_patterns = {
            'tax_advice': [
                'tax advice', 'tax professional', 'tax accountant', 'tax advisor',
                'tax return', 'income tax return', 'tax form', 't4', 't5', 'tax bracket',
                'capital gains tax', 'tax deductible', 'write-off tax', 'cra question', 'irs question',
                'file taxes', 'tax filing'
            ],
            'legal_advice': [
                'lawyer', 'attorney', 'legal', 'contract dispute', 'sue', 'lawsuit',
                'legal issue', 'contract review', 'legal document', 'legal matter'
            ],
            'investment_advice': [
                'stock', 'invest', 'crypto', 'bitcoin', 'ethereum', 'rrsp', 'tfsa', 'etf',
                'mutual fund', 'investment advice', 'portfolio', 'trading', 'securities'
            ],
            'home_repair': [
                'contractor', 'plumber', 'electrician', 'roofer', 'hvac', 'home repair',
                'appliance repair', 'renovation cost', 'repair cost', 'maintenance cost'
            ],
            'insurance': [
                'life insurance', 'car insurance', 'auto insurance', 'health insurance',
                'insurance coverage', 'insurance policy', 'insurance claim'
            ],
            'other_finance': [
                'credit card', 'debt consolidation', 'car loan', 'auto loan', 'personal loan',
                'student loan', 'line of credit', 'credit score improvement'
            ],
            'personal_advice': [
                'relationship advice', 'marriage counseling', 'divorce advice', 'family advice',
                'personal advice', 'life advice', 'counseling', 'get a divorce', 'getting a divorce',
                'should i get a divorce', 'should i divorce'
            ],
            'emotional_support': [
                'sad', 'depressed', 'anxious', 'stressed', 'worried', 'afraid', 'scared', 'fearful',
                'happy', 'excited', 'emotional', 'feeling', 'mental health', 'therapy', 'counselor',
                'psychologist', 'depression', 'anxiety', 'stress'
            ],
            'personal_philosophical': [
                'life', 'meaning', 'purpose', 'philosophy', 'existential', 'happiness', 'success',
                'future', 'destiny', 'god', 'religion', 'spiritual', 'faith', 'meaning of life',
                'purpose in life', 'find my purpose', 'find purpose', 'my purpose'
            ],
            'small_talk': [
                'weather', 'sports', 'movie', 'movies', 'music', 'tv show', 'celebrity', 'actor', 'actress',
                'food', 'restaurant', 'travel', 'vacation', 'trip', 'hobby', 'hobbies', 'game', 'gaming',
                'movies are playing', 'what movies'
            ],
        }
        
        for category, patterns in out_of_scope_patterns.items():
            for pattern in patterns:
                if pattern in normalized_text or pattern in full_text:
                    return category
        
        return 'general'
    
    def _is_question(self, text: str, normalized_text: str, detected_intents: List[Dict]) -> bool:
        """Detect if input is a question"""
        # Check if question intent was detected
        if any(intent['intent'] == 'question' for intent in detected_intents):
            return True
        
        # Check for question mark
        if '?' in text:
            return True
        
        # Check for question patterns
        question_patterns = [
            r'\b(you don\'?t|you dont|you do not)\b',
            r'\b(do you|can you|are you|will you|would you)\b',
            r'\b(is it|does it|will it|can it)\b',
            r'\b(what|where|when|who|why|how)\b',
        ]
        
        for pattern in question_patterns:
            if re.search(pattern, normalized_text, re.IGNORECASE):
                return True
        
        return False
    
    def _normalize_with_typos(self, text: str) -> str:
        """Normalize text with typo tolerance for mortgage terms"""
        normalized = text
        
        # Apply typo corrections
        for typo_pattern, correct_terms in self.MORTGAGE_TYPO_MAP.items():
            for correct_term in correct_terms:
                # Use fuzzy matching for typos
                if self._fuzzy_match(text, correct_term, threshold=0.7):
                    normalized = re.sub(
                        re.escape(correct_term),
                        correct_term,
                        normalized,
                        flags=re.IGNORECASE
                    )
        
        return normalized
    
    def _fuzzy_match(self, text: str, pattern: str, threshold: float = 0.7) -> bool:
        """Fuzzy string matching for typo tolerance"""
        # Simple fuzzy match using SequenceMatcher
        words = text.split()
        for word in words:
            similarity = SequenceMatcher(None, word.lower(), pattern.lower()).ratio()
            if similarity >= threshold:
                return True
        return False
    
    def _detect_tone(self, text: str, normalized_text: str) -> str:
        """Detect user's tone (casual vs formal)"""
        text_lower = normalized_text.lower()
        
        # Formal indicators
        formal_phrases = [
            'require', 'request', 'assistance', 'inquire', 'information',
            'please provide', 'would like to', 'i need to', 'i would like',
            'could you', 'would you', 'i require', 'i am seeking'
        ]
        
        # Casual indicators
        casual_phrases = [
            'how are you', "how's it going", "what's up", 'hey', 'hi there',
            'yeah', 'yep', 'sure', 'ok', 'okay', 'cool', 'awesome', 'thanks',
            'gonna', 'wanna', 'gotta', "i'm", "don't", "can't", "won't"
        ]
        
        formal_count = sum(1 for phrase in formal_phrases if phrase in text_lower)
        casual_count = sum(1 for phrase in casual_phrases if phrase in text_lower)
        
        # Check for contractions (casual)
        contractions = re.findall(r"\b(i'm|don't|can't|won't|it's|that's|you're|we're|they're)\b", text_lower)
        casual_count += len(contractions)
        
        # Check punctuation
        if text and text[0].isupper() and '.' in text and len(text.split()) > 5:
            formal_count += 1
        if '!' in text or (text and text[0].islower()):
            casual_count += 1
        
        # Determine tone
        if formal_count > casual_count and formal_count > 0:
            return 'formal'
        elif casual_count > formal_count or casual_count > 0:
            return 'casual'
        else:
            return 'casual' if len(text.split()) <= 5 else 'formal'
    
    def _detect_uncertainty(self, text: str) -> Dict[str, any]:
        """Detect if user expresses uncertainty"""
        has_uncertainty = False
        uncertainty_type = None
        
        for pattern in self.uncertainty_patterns:
            if pattern.search(text):
                has_uncertainty = True
                break
        
        if has_uncertainty:
            # Determine uncertainty type
            if re.search(r'\b(qualif|qualify|eligible|can i|will i)\b', text):
                uncertainty_type = 'qualification'
            elif re.search(r'\b(afford|affordability|can afford)\b', text):
                uncertainty_type = 'affordability'
            elif re.search(r'\b(refinanc|refi)\b', text):
                uncertainty_type = 'refinance'
            else:
                uncertainty_type = 'general'
        
        return {
            'has_uncertainty': has_uncertainty,
            'uncertainty_type': uncertainty_type
        }
    
    def _detect_slang(self, text: str) -> bool:
        """Detect if user used slang/casual language"""
        for pattern in self.slang_patterns:
            if pattern.search(text):
                return True
        return False
    
    def _detect_follow_up(self, text: str, conversation_history: Optional[List[Dict]]) -> bool:
        """Detect if this is a follow-up response to AI's question"""
        if not conversation_history:
            return False
        
        # Check if text matches follow-up patterns
        is_follow_up_pattern = False
        for pattern in self.follow_up_patterns:
            if pattern.match(text.strip()):
                is_follow_up_pattern = True
                break
        
        if not is_follow_up_pattern:
            return False
        
        # Check if last AI message was a question
        last_ai_msg = self._get_last_ai_message(conversation_history)
        if not last_ai_msg:
            return False
        
        # Check if last AI message was a question
        is_question = any(last_ai_msg.strip().endswith(p) for p in ['?', '...'])
        
        # Check if response is short/affirmative
        is_short = len(text.split()) <= 5
        
        return is_question and (is_short or is_follow_up_pattern)
    
    def _get_last_ai_message(self, conversation_history: List[Dict]) -> Optional[str]:
        """Get the last AI/assistant message from conversation history"""
        for msg in reversed(conversation_history):
            if msg.get('role') in ['ai', 'assistant']:
                return msg.get('content', '')
        return None

