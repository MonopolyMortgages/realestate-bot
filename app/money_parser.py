"""
Money Parser - Parse various money formats from user input
Handles: "1.2 million", "800k", "half million", "2mill", etc.
"""

import re
from typing import Optional, Tuple


class MoneyParser:
    """Parse money amounts from natural language"""
    
    @staticmethod
    def parse_any_budget(text: str) -> Optional[float]:
        """
        Parse budget from various formats:
        - "1.2 million" -> 1200000
        - "800k" -> 800000
        - "half million" -> 500000
        - "2mill" -> 2000000
        - "$500,000" -> 500000
        """
        if not text:
            return None
        
        text_lower = text.lower().strip()
        
        # Remove currency symbols and commas
        text_clean = re.sub(r'[$,]', '', text_lower)
        
        # Pattern 1: "X million" or "X mill" or "Xm"
        million_pattern = r'(\d+(?:\.\d+)?)\s*(?:million|mill|m\b)'
        match = re.search(million_pattern, text_clean)
        if match:
            amount = float(match.group(1))
            return amount * 1000000
        
        # Pattern 2: "X thousand" or "Xk"
        thousand_pattern = r'(\d+(?:\.\d+)?)\s*(?:thousand|k\b)'
        match = re.search(thousand_pattern, text_clean)
        if match:
            amount = float(match.group(1))
            return amount * 1000
        
        # Pattern 3: Written numbers like "half million", "quarter million"
        if "half million" in text_clean or "half a million" in text_clean:
            return 500000
        if "quarter million" in text_clean or "250k" in text_clean:
            return 250000
        
        # Pattern 4: Raw numbers (assume dollars if reasonable)
        number_pattern = r'(\d{1,3}(?:,\d{3})*(?:\.\d{2})?)'
        matches = re.findall(number_pattern, text_clean)
        if matches:
            # Take the largest number that makes sense
            for num_str in reversed(matches):
                num_str_clean = num_str.replace(',', '')
                try:
                    amount = float(num_str_clean)
                    # Sanity check: between $10K and $50M
                    if 10000 <= amount <= 50000000:
                        return amount
                except ValueError:
                    continue
        
        return None
    
    @staticmethod
    def parse_income(text: str) -> Optional[float]:
        """Parse income from text"""
        return MoneyParser.parse_any_budget(text)
    
    @staticmethod
    def format_money(amount: float) -> str:
        """Format money amount for display"""
        if amount >= 1000000:
            if amount % 1000000 == 0:
                return f"${int(amount / 1000000)}M"
            return f"${amount / 1000000:.1f}M"
        elif amount >= 1000:
            if amount % 1000 == 0:
                return f"${int(amount / 1000)}K"
            return f"${amount / 1000:.1f}K"
        else:
            return f"${int(amount):,}"

