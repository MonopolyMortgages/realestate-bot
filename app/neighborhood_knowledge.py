"""
Ontario Neighborhood Intelligence Module
Provides location-specific real estate and mortgage advice
"""

import re
from typing import Optional, List, Dict

ONTARIO_NEIGHBORHOODS = {
    "toronto": {
        "first_time_friendly": [
            {"name": "Scarborough", "avg_price": 850000, "notes": "Townhouses, family areas, good value"},
            {"name": "Etobicoke", "avg_price": 950000, "notes": "Bungalows, near airport, established"},
            {"name": "North York", "avg_price": 900000, "notes": "Condos, good transit, diverse"}
        ],
        "transit": ["Subway (Lines 1, 2)", "GO Train", "Streetcar", "Bus network"],
        "rebates": {"land_transfer": 8000, "first_time_max": 400000},
        "avg_rent": {"1_bed": 2400, "2_bed": 3200, "3_bed": 4200},
        "investment": {"cap_rate": "3-4%", "notes": "Appreciation focus"}
    },
    
    "hamilton": {
        "growth_areas": [
            {"name": "Durand/Kirkendall", "avg_price": 750000, "appreciation": "8% YoY"},
            {"name": "Westdale", "avg_price": 850000, "notes": "Near McMaster University"},
            {"name": "Corktown", "avg_price": 650000, "notes": "Revitalizing, historic"}
        ],
        "commute": {
            "to_toronto": "60-75 minutes via GO Train",
            "qew_traffic": "Peak hours: 90+ minutes"
        },
        "investment": {
            "cap_rate_range": "5-7%",
            "student_rental": "McMaster area: $700-900/room",
            "rent_vs_buy": "Buying costs ~30% less than Toronto equivalent"
        },
        "transit": ["GO Train to Toronto", "HSR bus system", "Future LRT (under construction)"],
        "first_time_friendly": [
            {"name": "Durand/Kirkendall", "avg_price": 750000, "notes": "Revitalizing, near downtown"},
            {"name": "Westdale", "avg_price": 850000, "notes": "Near university, rental demand"},
            {"name": "Corktown", "avg_price": 650000, "notes": "Historic, affordable"}
        ]
    },
    
    "mississauga": {
        "family_areas": [
            {"name": "Meadowvale", "avg_price": 1100000, "notes": "Family-oriented, parks"},
            {"name": "Streetsville", "avg_price": 1200000, "notes": "Historic village feel"},
            {"name": "Clarkson", "avg_price": 1150000, "notes": "Lakefront, GO Station"}
        ],
        "transit": ["MiWay buses", "GO Train stations", "Future Hurontario LRT"],
        "price_premium": "15-20% less than Toronto core",
        "commute": "30-45 minutes to downtown Toronto via GO",
        "first_time_friendly": [
            {"name": "Meadowvale", "avg_price": 1100000, "notes": "Family-oriented, good schools"},
            {"name": "Streetsville", "avg_price": 1200000, "notes": "Historic village feel"},
            {"name": "Clarkson", "avg_price": 1150000, "notes": "GO access, waterfront"}
        ]
    },
    
    "ottawa": {
        "stable_markets": [
            {"name": "Centretown", "avg_price": 650000, "notes": "Downtown core, government workers"},
            {"name": "Westboro", "avg_price": 850000, "notes": "Trendy, shops, families"},
            {"name": "Glebe", "avg_price": 900000, "notes": "Established, affluent"}
        ],
        "government_effect": "Steady prices, low volatility due to government jobs",
        "commute": "Most jobs within 30 minutes",
        "transit": ["OC Transpo buses", "Confederation Line LRT"],
        "bilingual": "French advantage for certain government jobs",
        "first_time_friendly": [
            {"name": "Centretown", "avg_price": 650000, "notes": "Downtown condos, walkable"},
            {"name": "Westboro", "avg_price": 850000, "notes": "Trendy, good transit"},
            {"name": "Glebe", "avg_price": 900000, "notes": "Established, family-friendly"}
        ]
    },
    
    "london": {
        "value_zones": [
            {"name": "Old North", "avg_price": 750000, "notes": "Historic, near Western University"},
            {"name": "Woodfield", "avg_price": 650000, "notes": "Character homes, walking distance to downtown"},
            {"name": "Riverbend", "avg_price": 850000, "notes": "Newer, family-oriented"}
        ],
        "university_impact": "Western University = steady rental demand",
        "healthcare_hub": "Multiple hospitals = stable employment",
        "transit": ["LTC bus system"],
        "commute": "Most areas within 20 minutes",
        "first_time_friendly": [
            {"name": "Old North", "avg_price": 750000, "notes": "Historic, character homes"},
            {"name": "Woodfield", "avg_price": 650000, "notes": "Affordable, near downtown"},
            {"name": "Riverbend", "avg_price": 850000, "notes": "Newer, family-oriented"}
        ]
    },
    
    "kitchener_waterloo": {
        "tech_corridor": [
            {"name": "Uptown Waterloo", "avg_price": 800000, "notes": "Near universities, tech offices"},
            {"name": "Doon", "avg_price": 700000, "notes": "Near Conestoga College"},
            {"name": "Forest Heights", "avg_price": 750000, "notes": "Family area, good schools"}
        ],
        "tech_impact": "Google, Shopify, tech startups = high-income buyers",
        "universities": "University of Waterloo, Wilfrid Laurier, Conestoga College",
        "transit": ["ION light rail", "GRT buses", "GO Train to Toronto"],
        "investment": {"cap_rate": "4-6%", "student_rental": "Strong demand"},
        "first_time_friendly": [
            {"name": "Uptown Waterloo", "avg_price": 800000, "notes": "Near universities, tech offices"},
            {"name": "Doon", "avg_price": 700000, "notes": "Near Conestoga College"},
            {"name": "Forest Heights", "avg_price": 750000, "notes": "Family area, good schools"}
        ]
    }
}


def extract_budget_from_message(text: str) -> Optional[float]:
    """Extract budget amount from message."""
    # Patterns like "$500k", "600k", "1.2 million", "800,000"
    patterns = [
        r'\$?(\d+\.?\d*)\s*(?:k|thousand)',
        r'\$?(\d+\.?\d*)\s*(?:mill|million|m)',
        r'\$?(\d{1,3}(?:,\d{3})+)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text.lower())
        if match:
            number_str = match.group(1).replace(',', '')
            try:
                number = float(number_str)
                
                # Convert based on suffix
                if 'k' in text.lower() or 'thousand' in text.lower():
                    return number * 1000
                elif 'mill' in text.lower() or 'million' in text.lower() or 'm' in text.lower():
                    return number * 1000000
                else:
                    # If number < 100 and talking real estate, assume thousands
                    if number < 100 and any(word in text.lower() for word in ['house', 'home', 'property', 'buy']):
                        return number * 1000
                    return number
            except ValueError:
                continue
    
    return None


def get_neighborhood_advice(city: str, budget: float = None, buyer_type: str = "first_time") -> str:
    """Get personalized neighborhood advice for a city."""
    city_data = ONTARIO_NEIGHBORHOODS.get(city.lower().replace(" ", "_"))
    
    if not city_data:
        # Try alternative spellings
        for key in ONTARIO_NEIGHBORHOODS.keys():
            if city.lower() in key or key.replace("_", " ").startswith(city.lower()):
                city_data = ONTARIO_NEIGHBORHOODS[key]
                break
    
    if not city_data:
        return f"I focus on major Ontario markets. For {city.title()}, I recommend consulting with local real estate experts familiar with that market."
    
    advice_parts = [f"**{city.replace('_', ' ').title()} Market Insights:**"]
    
    # Budget-specific advice for first-time buyers
    if budget and buyer_type == "first_time" and "first_time_friendly" in city_data:
        friendly_areas = city_data["first_time_friendly"]
        
        # Find areas within 15% of budget
        affordable_areas = []
        for area in friendly_areas:
            if area["avg_price"] <= budget * 1.15:  # Within 15% of budget
                affordable_areas.append(area)
        
        if affordable_areas:
            advice_parts.append("\n**First-time friendly areas in your budget:**")
            for area in affordable_areas[:3]:  # Show top 3 matches
                price_diff = area["avg_price"] - budget
                diff_text = f" (${abs(price_diff):,.0f} {'over' if price_diff > 0 else 'under'} budget)" if abs(price_diff) > 50000 else ""
                advice_parts.append(f"• **{area['name']}**: ~${area['avg_price']:,.0f}{diff_text} - {area.get('notes', '')}")
        
        # If no affordable areas, show closest options
        elif friendly_areas:
            advice_parts.append("\n**Closest first-time friendly areas to your budget:**")
            # Sort by price difference
            sorted_areas = sorted(friendly_areas, key=lambda x: abs(x["avg_price"] - budget))
            for area in sorted_areas[:2]:
                price_diff = area["avg_price"] - budget
                advice_parts.append(f"• **{area['name']}**: ~${area['avg_price']:,.0f} (${price_diff:,.0f} {'above' if price_diff > 0 else 'below'})")
    
    # General city insights
    if "transit" in city_data:
        if isinstance(city_data["transit"], list):
            transit_str = ", ".join(city_data["transit"])
        else:
            transit_str = city_data["transit"]
        advice_parts.append(f"\n**Transit**: {transit_str}")
    
    # Toronto-specific rebates
    if city.lower() in ["toronto", "tor"] and "rebates" in city_data:
        rebate = city_data["rebates"]["land_transfer"]
        advice_parts.append(f"\n**Toronto Bonus**: Double Land Transfer Tax rebate (up to ${rebate:,})")
    
    # Investment insights
    if buyer_type == "investor" and "investment" in city_data:
        invest_data = city_data["investment"]
        if "cap_rate" in invest_data or "cap_rate_range" in invest_data:
            cap_rate = invest_data.get("cap_rate_range", invest_data.get("cap_rate", "N/A"))
            advice_parts.append(f"\n**Investment Note**: {cap_rate} cap rates typical")
        
        if "student_rental" in invest_data and invest_data["student_rental"]:
            advice_parts.append("Strong student rental market near universities")
    
    # Commute information
    if "commute" in city_data:
        if isinstance(city_data["commute"], dict):
            for key, value in city_data["commute"].items():
                advice_parts.append(f"\n**{key.replace('_', ' ').title()}**: {value}")
        else:
            advice_parts.append(f"\n**Commute**: {city_data['commute']}")
    
    # Market character
    if "government_effect" in city_data:
        advice_parts.append(f"\n**Market Stability**: {city_data['government_effect']}")
    
    if "tech_impact" in city_data:
        advice_parts.append(f"\n**Tech Influence**: {city_data['tech_impact']}")
    
    if "university_impact" in city_data:
        advice_parts.append(f"\n**University Impact**: {city_data['university_impact']}")
    
    # If no specific advice was generated, provide general guidance
    if len(advice_parts) <= 1:  # Only has the header
        advice_parts.append(f"\nConsider {city.title()}'s transit corridors and established neighborhoods for best value.")
        advice_parts.append("Look for areas with good schools if family is in your future plans.")
    
    return "\n".join(advice_parts)


def enhance_with_location_info(response: str, user_message: str, extracted_budget: Optional[float] = None) -> str:
    """Add neighborhood advice to response if location mentioned."""
    # Use the new extract_city_from_message function for better detection
    city_key = extract_city_from_message(user_message)
    
    if city_key:
        # Get advice for the detected city
        neighborhood_advice = get_neighborhood_advice(city_key, extracted_budget)
        
        # Append to response if we have advice
        if neighborhood_advice and "Market Insights" in neighborhood_advice:
            # Don't add if "Market Insights" already in response (avoid duplicates)
            if "Market Insights" not in response:
                response += f"\n\n{neighborhood_advice}"
    
    return response


def get_city_info(city_name: str) -> Optional[Dict]:
    """Get city data for a given city name."""
    # Normalize city name (handle spaces, underscores, etc.)
    normalized = city_name.lower().strip().replace(" ", "_")
    city_data = ONTARIO_NEIGHBORHOODS.get(normalized)
    
    # If not found, try alternative spellings
    if not city_data:
        for key in ONTARIO_NEIGHBORHOODS.keys():
            if city_name.lower() in key or key.replace("_", " ").startswith(city_name.lower()):
                return ONTARIO_NEIGHBORHOODS[key]
    
    return city_data


def format_location_advice(city_name: str, user_budget: Optional[float], is_first_time: bool = False) -> str:
    """Format location-specific advice based on city, budget, and buyer type."""
    city_data = get_city_info(city_name)
    
    if not city_data:
        return f"For {city_name}, I recommend consulting with a local real estate expert for neighborhood-specific advice."
    
    advice_parts = [f"**{city_name.title()} Insights:**"]
    
    # First-time buyer specific areas
    if is_first_time and "first_time_friendly" in city_data:
        if user_budget:
            areas = [a for a in city_data["first_time_friendly"] 
                    if a["avg_price"] <= user_budget * 1.15]
        else:
            areas = city_data["first_time_friendly"][:3]
        
        if areas:
            advice_parts.append("\n**First-time friendly areas:**")
            for area in areas:
                advice_parts.append(f"• **{area['name']}**: ~${area['avg_price']:,.0f} - {area['notes']}")
    
    # Transit information
    if "transit" in city_data:
        if isinstance(city_data["transit"], list):
            advice_parts.append(f"\n**Transit**: {', '.join(city_data['transit'])}")
        else:
            advice_parts.append(f"\n**Transit**: {city_data['transit']}")
    
    # Toronto-specific rebate info
    if city_name.lower() == "toronto" and "rebates" in city_data:
        advice_parts.append(f"\n**Toronto Bonus**: Double Land Transfer Tax rebate (up to ${city_data['rebates']['land_transfer']:,})")
    
    return "\n".join(advice_parts)


def extract_city_from_message(message: str) -> Optional[str]:
    """Extract city name from user message."""
    message_lower = message.lower()
    
    # Check for each city in our database
    for city_key in ONTARIO_NEIGHBORHOODS.keys():
        city_name = city_key.replace("_", " ")
        
        # Exact match or partial match
        if city_name in message_lower:
            return city_key
        
        # Check for abbreviations
        if city_key == "toronto" and ("toronto" in message_lower or "to " in message_lower or " t.o" in message_lower):
            return "toronto"
        elif city_key == "hamilton" and ("hamilton" in message_lower or "ham" in message_lower):
            return "hamilton"
        elif city_key == "mississauga" and ("mississauga" in message_lower or "sauga" in message_lower):
            return "mississauga"
        elif city_key == "ottawa" and "ottawa" in message_lower:
            return "ottawa"
        elif city_key == "london" and "london ontario" in message_lower:
            return "london"
        elif city_key == "kitchener_waterloo" and any(word in message_lower for word in ["kitchener", "waterloo", "kw", "k-w"]):
            return "kitchener_waterloo"
    
    return None
