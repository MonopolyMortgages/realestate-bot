"""
Real-Time Market Alerts System
Monitor and alert on market changes, interest rates, and new listings
Comprehensive version with market analysis and reporting
"""

import logging
import requests
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import json

logger = logging.getLogger(__name__)


class MarketAlerts:
    """Monitor market conditions and send alerts to users."""

    def __init__(self):
        self.alert_triggers = {
            "interest_rate_change": {
                "threshold": 0.25,  # percentage points
                "notification": "Interest rates have changed significantly",
                "priority": "high"
            },
            "price_drop_area": {
                "threshold": 5,  # percentage
                "notification": "Price drop in your target area",
                "priority": "medium"
            },
            "new_listing_match": {
                "criteria": ["price_range", "bedrooms", "location"],
                "notification": "New listing matches your criteria",
                "priority": "high"
            },
            "market_trend_change": {
                "threshold": 10,  # percentage change in days on market
                "notification": "Market conditions are changing",
                "priority": "medium"
            },
            "program_availability": {
                "programs": ["first_time_buyer", "down_payment_assistance"],
                "notification": "New program available in your area",
                "priority": "medium"
            }
        }

        # Cache for market data to avoid repeated API calls
        self.market_data_cache = {}
        self.cache_duration = 3600  # 1 hour in seconds

    def check_alerts(self, new_data: Dict, user_preferences: Dict = None) -> List[Dict]:
        """
        Check for market alerts based on new data and user preferences
        """
        alerts = []

        # Check interest rate changes
        if 'interest_rates' in new_data:
            rate_alerts = self._check_interest_rate_alerts(
                new_data['interest_rates'],
                user_preferences
            )
            alerts.extend(rate_alerts)

        # Check price changes in target areas
        if 'market_data' in new_data and user_preferences:
            price_alerts = self._check_price_alerts(
                new_data['market_data'],
                user_preferences
            )
            alerts.extend(price_alerts)

        # Check for new programs
        if 'programs' in new_data:
            program_alerts = self._check_program_alerts(
                new_data['programs'],
                user_preferences
            )
            alerts.extend(program_alerts)

        # Check market trends
        if 'market_trends' in new_data:
            trend_alerts = self._check_trend_alerts(
                new_data['market_trends']
            )
            alerts.extend(trend_alerts)

        # Sort alerts by priority
        alerts.sort(key=lambda x: self._get_priority_value(x.get('priority', 'low')))

        return alerts

    def _check_interest_rate_alerts(self, rate_data: Dict, user_preferences: Dict = None) -> List[Dict]:
        """Check for interest rate change alerts"""
        alerts = []

        current_rates = rate_data.get('current', {})
        previous_rates = rate_data.get('previous', {})

        if not previous_rates:
            return alerts

        # Check 5-year fixed rate changes (most common in Canada)
        current_5yr = current_rates.get('5_year_fixed')
        previous_5yr = previous_rates.get('5_year_fixed')

        if current_5yr and previous_5yr:
            change = abs(current_5yr - previous_5yr)
            if change >= self.alert_triggers['interest_rate_change']['threshold']:
                alert = {
                    'type': 'interest_rate_change',
                    'priority': self.alert_triggers['interest_rate_change']['priority'],
                    'message': f"Mortgage rates changed by {change:.2f}%. Current 5-year fixed rate: {current_5yr}%",
                    'data': {
                        'current_rate': current_5yr,
                        'previous_rate': previous_5yr,
                        'change': change,
                        'direction': 'up' if current_5yr > previous_5yr else 'down'
                    },
                    'timestamp': datetime.now().isoformat(),
                    'action': 'Review your mortgage options'
                }
                alerts.append(alert)

        # Check user-specific rate locks
        if user_preferences and 'rate_lock' in user_preferences:
            locked_rate = user_preferences['rate_lock'].get('rate')
            lock_expiry = user_preferences['rate_lock'].get('expiry')

            if locked_rate and current_5yr:
                rate_difference = current_5yr - locked_rate
                if rate_difference >= 0.5:  # Rates increased significantly
                    alert = {
                        'type': 'rate_lock_advantage',
                        'priority': 'high',
                        'message': f"Your locked rate at {locked_rate}% is now {rate_difference:.2f}% below market!",
                        'data': {
                            'locked_rate': locked_rate,
                            'current_market_rate': current_5yr,
                            'savings_per_100k': self._calculate_monthly_savings(locked_rate, current_5yr, 100000)
                        },
                        'timestamp': datetime.now().isoformat(),
                        'action': 'Consider moving forward with your purchase'
                    }
                    alerts.append(alert)

        return alerts

    def _check_price_alerts(self, market_data: Dict, user_preferences: Dict) -> List[Dict]:
        """Check for price change alerts in user's target areas"""
        alerts = []

        if not user_preferences.get('target_areas'):
            return alerts

        target_areas = user_preferences['target_areas']

        for area in target_areas:
            area_name = area.get('name')
            price_range = area.get('price_range')

            if not area_name or not price_range:
                continue

            # Get market data for this area
            area_data = market_data.get(area_name, {})
            if not area_data:
                continue

            # Check for price drops
            current_median = area_data.get('median_price')
            previous_median = area_data.get('previous_median_price')

            if current_median and previous_median:
                price_change_pct = ((current_median - previous_median) / previous_median) * 100

                # Alert for significant price drops
                if price_change_pct <= -self.alert_triggers['price_drop_area']['threshold']:
                    alert = {
                        'type': 'price_drop',
                        'priority': 'medium',
                        'message': f"Prices in {area_name} dropped by {abs(price_change_pct):.1f}%",
                        'data': {
                            'area': area_name,
                            'current_median': current_median,
                            'previous_median': previous_median,
                            'change_pct': price_change_pct,
                            'your_budget': price_range
                        },
                        'timestamp': datetime.now().isoformat(),
                        'action': f"Review properties in {area_name}"
                    }
                    alerts.append(alert)

            # Check for new listings matching criteria
            new_listings = area_data.get('new_listings', [])
            if new_listings and price_range:
                matching_listings = self._find_matching_listings(
                    new_listings,
                    user_preferences,
                    area_name
                )

                if matching_listings:
                    alert = {
                        'type': 'new_listing_match',
                        'priority': 'high',
                        'message': f"{len(matching_listings)} new properties in {area_name} match your criteria",
                        'data': {
                            'area': area_name,
                            'matching_listings': matching_listings[:3],  # Limit to top 3
                            'total_matches': len(matching_listings)
                        },
                        'timestamp': datetime.now().isoformat(),
                        'action': 'View new listings'
                    }
                    alerts.append(alert)

        return alerts

    def _check_program_alerts(self, program_data: Dict, user_preferences: Dict = None) -> List[Dict]:
        """Check for new assistance programs"""
        alerts = []

        new_programs = program_data.get('new', [])
        if not new_programs:
            return alerts

        for program in new_programs:
            # Check if program matches user profile
            if self._program_matches_user(program, user_preferences):
                alert = {
                    'type': 'program_availability',
                    'priority': 'medium',
                    'message': f"New program available: {program.get('name')}",
                    'data': {
                        'program_name': program.get('name'),
                        'description': program.get('description', ''),
                        'eligibility': program.get('eligibility', {}),
                        'benefits': program.get('benefits', [])
                    },
                    'timestamp': datetime.now().isoformat(),
                    'action': 'Learn about this program'
                }
                alerts.append(alert)

        return alerts

    def _check_trend_alerts(self, trend_data: Dict) -> List[Dict]:
        """Check for significant market trend changes"""
        alerts = []

        # Check days on market trends
        dom_change = trend_data.get('days_on_market_change')
        if dom_change and abs(dom_change) >= self.alert_triggers['market_trend_change']['threshold']:
            direction = "increasing" if dom_change > 0 else "decreasing"
            alert = {
                'type': 'market_trend_change',
                'priority': 'medium',
                'message': f"Days on market are {direction} by {abs(dom_change):.1f}%",
                'data': {
                    'metric': 'days_on_market',
                    'change_pct': dom_change,
                    'implication': 'Buyers market' if dom_change > 0 else 'Sellers market'
                },
                'timestamp': datetime.now().isoformat(),
                'action': 'Adjust your strategy'
            }
            alerts.append(alert)

        # Check inventory changes
        inventory_change = trend_data.get('inventory_change')
        if inventory_change and abs(inventory_change) >= 15:  # 15% inventory change
            direction = "increasing" if inventory_change > 0 else "decreasing"
            implication = "More options for buyers" if inventory_change > 0 else "Less competition for sellers"

            alert = {
                'type': 'inventory_change',
                'priority': 'medium',
                'message': f"Home inventory is {direction} by {abs(inventory_change):.1f}%",
                'data': {
                    'metric': 'inventory',
                    'change_pct': inventory_change,
                    'implication': implication
                },
                'timestamp': datetime.now().isoformat(),
                'action': 'Review current market conditions'
            }
            alerts.append(alert)

        return alerts

    def _calculate_monthly_savings(self, rate1: float, rate2: float, loan_amount: float) -> float:
        """Calculate monthly payment difference between two rates"""
        # Simplified calculation for Canadian mortgages (semi-annual compounding)
        # Using monthly payment formula
        monthly_rate1 = rate1 / 100 / 12
        monthly_rate2 = rate2 / 100 / 12
        num_payments = 300  # 25 years = 300 months (common in Canada)

        if monthly_rate1 == 0:
            monthly1 = loan_amount / num_payments
        else:
            monthly1 = (loan_amount * monthly_rate1 * (1 + monthly_rate1) ** num_payments) / \
                      ((1 + monthly_rate1) ** num_payments - 1)

        if monthly_rate2 == 0:
            monthly2 = loan_amount / num_payments
        else:
            monthly2 = (loan_amount * monthly_rate2 * (1 + monthly_rate2) ** num_payments) / \
                      ((1 + monthly_rate2) ** num_payments - 1)

        return abs(monthly1 - monthly2)

    def _find_matching_listings(self, listings: List[Dict], user_preferences: Dict, area: str) -> List[Dict]:
        """Find listings that match user criteria"""
        matches = []

        criteria = {
            'price_range': user_preferences.get('price_range'),
            'bedrooms': user_preferences.get('bedrooms'),
            'bathrooms': user_preferences.get('bathrooms'),
            'property_type': user_preferences.get('property_type')
        }

        for listing in listings:
            if self._listing_matches_criteria(listing, criteria):
                matches.append({
                    'address': listing.get('address'),
                    'price': listing.get('price'),
                    'bedrooms': listing.get('bedrooms'),
                    'bathrooms': listing.get('bathrooms'),
                    'url': listing.get('url', '#'),
                    'days_on_market': listing.get('days_on_market', 0)
                })

        return matches

    def _listing_matches_criteria(self, listing: Dict, criteria: Dict) -> bool:
        """Check if a listing matches user criteria"""
        # Price check
        if criteria.get('price_range'):
            min_price, max_price = self._parse_price_range(criteria['price_range'])
            listing_price = listing.get('price', 0)
            if not (min_price <= listing_price <= max_price):
                return False

        # Bedrooms check
        if criteria.get('bedrooms'):
            listing_beds = listing.get('bedrooms', 0)
            if listing_beds < criteria['bedrooms']:
                return False

        # Property type check
        if criteria.get('property_type'):
            listing_type = listing.get('property_type', '').lower()
            target_type = criteria['property_type'].lower()
            if target_type not in listing_type and listing_type not in target_type:
                return False

        return True

    def _parse_price_range(self, price_range: str) -> tuple:
        """Parse price range string into min and max"""
        try:
            if 'k' in price_range.lower() or 'm' in price_range.lower():
                # Handle formats like "$500k-$600k" or "500k-600k"
                parts = price_range.replace('$', '').replace(',', '').split('-')
                min_price = self._convert_to_number(parts[0])
                max_price = self._convert_to_number(parts[1]) if len(parts) > 1 else min_price * 1.2
            else:
                # Handle numeric ranges
                parts = price_range.replace('$', '').replace(',', '').split('-')
                min_price = float(parts[0])
                max_price = float(parts[1]) if len(parts) > 1 else min_price * 1.2

            return (min_price, max_price)
        except Exception as e:
            logger.warning(f"Error parsing price range '{price_range}': {str(e)}")
            return (0, 1000000)  # Default range

    def _convert_to_number(self, value: str) -> float:
        """Convert string with k/m suffix to number"""
        value = value.strip().lower()
        if 'k' in value:
            return float(value.replace('k', '')) * 1000
        elif 'm' in value:
            return float(value.replace('m', '')) * 1000000
        else:
            return float(value)

    def _program_matches_user(self, program: Dict, user_preferences: Dict) -> bool:
        """Check if a program matches user's profile"""
        if not user_preferences:
            return False

        eligibility = program.get('eligibility', {})

        # Check income eligibility
        if 'income_limit' in eligibility and 'income' in user_preferences:
            if user_preferences['income'] > eligibility['income_limit']:
                return False

        # Check first-time buyer status
        if 'first_time_buyer' in eligibility and 'first_time_buyer' in user_preferences:
            if eligibility['first_time_buyer'] and not user_preferences['first_time_buyer']:
                return False

        # Check location eligibility
        if 'locations' in eligibility and 'target_areas' in user_preferences:
            user_areas = [area.get('name', '').lower() for area in user_preferences['target_areas']]
            program_areas = [loc.lower() for loc in eligibility['locations']]

            # Check if any user area matches program areas
            if not any(area in program_areas for area in user_areas):
                return False

        return True

    def _get_priority_value(self, priority: str) -> int:
        """Convert priority string to numeric value for sorting"""
        priority_map = {
            'critical': 0,
            'high': 1,
            'medium': 2,
            'low': 3
        }
        return priority_map.get(priority, 3)

    def fetch_market_data(self, location: str, force_refresh: bool = False) -> Optional[Dict]:
        """Fetch market data for a location (template for API integration)"""
        cache_key = f"market_data_{location}"

        # Check cache first
        if not force_refresh and cache_key in self.market_data_cache:
            cached_data = self.market_data_cache[cache_key]
            cache_time = cached_data.get('timestamp')
            if cache_time:
                try:
                    cache_age = (datetime.now() - datetime.fromisoformat(cache_time)).total_seconds()
                    if cache_age < self.cache_duration:
                        return cached_data['data']
                except Exception as e:
                    logger.warning(f"Error checking cache: {str(e)}")

        # In production, this would make API calls to:
        # - MLS/IDX feeds
        # - CREA (Canadian Real Estate Association) data
        # - Local market data providers
        # - CMHC housing data
        # - Statistics Canada housing data

        # Template response
        market_data = {
            'median_price': 650000,  # Typical Ontario price
            'average_days_on_market': 45,
            'inventory_count': 125,
            'months_of_supply': 3.2,
            'price_per_sqft': 450,  # Typical Ontario price per sqft
            'year_over_year_change': 3.5,
            'new_listings': [
                {
                    'address': '123 Main St',
                    'price': 625000,
                    'bedrooms': 3,
                    'bathrooms': 2,
                    'sqft': 1800,
                    'days_on_market': 2
                }
            ]
        }

        # Cache the data
        self.market_data_cache[cache_key] = {
            'data': market_data,
            'timestamp': datetime.now().isoformat()
        }

        return market_data

    def create_market_report(self, location: str) -> Dict:
        """Create a comprehensive market report"""
        market_data = self.fetch_market_data(location)

        if not market_data:
            return {"error": "Could not fetch market data"}

        report = {
            'location': location,
            'generated_at': datetime.now().isoformat(),
            'summary': self._generate_market_summary(market_data),
            'indicators': {
                'market_temperature': self._calculate_market_temperature(market_data),
                'buyer_seller_balance': self._calculate_market_balance(market_data),
                'price_trend': self._determine_price_trend(market_data),
                'investment_opportunity': self._assess_investment_opportunity(market_data)
            },
            'recommendations': self._generate_market_recommendations(market_data),
            'data_points': market_data
        }

        return report

    def _generate_market_summary(self, market_data: Dict) -> str:
        """Generate human-readable market summary"""
        median_price = market_data.get('median_price', 0)
        dom = market_data.get('average_days_on_market', 0)
        yoy_change = market_data.get('year_over_year_change', 0)

        summary = f"Median price: ${median_price:,.0f}. "
        summary += f"Homes sell in {dom} days on average. "

        if yoy_change > 0:
            summary += f"Prices up {yoy_change:.1f}% from last year."
        else:
            summary += f"Prices down {abs(yoy_change):.1f}% from last year."

        return summary

    def _calculate_market_temperature(self, market_data: Dict) -> str:
        """Calculate market temperature (hot, warm, cool, cold)"""
        dom = market_data.get('average_days_on_market', 60)
        months_supply = market_data.get('months_of_supply', 6)

        if dom < 30 and months_supply < 3:
            return "Hot"
        elif dom < 45 and months_supply < 4:
            return "Warm"
        elif dom < 60 and months_supply < 6:
            return "Balanced"
        else:
            return "Cool"

    def _calculate_market_balance(self, market_data: Dict) -> str:
        """Calculate buyer/seller market balance"""
        months_supply = market_data.get('months_of_supply', 6)

        if months_supply < 4:
            return "Sellers Market"
        elif months_supply > 7:
            return "Buyers Market"
        else:
            return "Balanced Market"

    def _determine_price_trend(self, market_data: Dict) -> str:
        """Determine price trend direction"""
        yoy_change = market_data.get('year_over_year_change', 0)

        if yoy_change > 5:
            return "Strongly Appreciating"
        elif yoy_change > 2:
            return "Modestly Appreciating"
        elif yoy_change > -2:
            return "Stable"
        elif yoy_change > -5:
            return "Modestly Declining"
        else:
            return "Significantly Declining"

    def _assess_investment_opportunity(self, market_data: Dict) -> str:
        """Assess investment opportunity level"""
        yoy_change = market_data.get('year_over_year_change', 0)
        months_supply = market_data.get('months_of_supply', 6)

        if yoy_change > 8 and months_supply < 3:
            return "Speculative (High risk/reward)"
        elif yoy_change > 4 and months_supply < 5:
            return "Good (Moderate appreciation expected)"
        elif months_supply > 7:
            return "Opportunistic (Good deals available)"
        else:
            return "Neutral (Steady returns expected)"

    def _generate_market_recommendations(self, market_data: Dict) -> List[str]:
        """Generate market-specific recommendations"""
        recommendations = []

        market_temp = self._calculate_market_temperature(market_data)
        balance = self._calculate_market_balance(market_data)
        price_trend = self._determine_price_trend(market_data)

        if market_temp == "Hot":
            recommendations.append("Be prepared for multiple offers and bidding wars")
            recommendations.append("Get pre-approved before viewing properties")

        if balance == "Buyers Market":
            recommendations.append("Take your time and negotiate aggressively")
            recommendations.append("Consider asking for seller concessions")

        if price_trend in ["Strongly Appreciating", "Modestly Appreciating"]:
            recommendations.append("Consider buying sooner to capture appreciation")

        if price_trend in ["Significantly Declining", "Modestly Declining"]:
            recommendations.append("Wait for market to stabilize or find motivated sellers")

        return recommendations
