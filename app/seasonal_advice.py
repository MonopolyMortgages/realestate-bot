# app/seasonal_advice.py

from datetime import datetime
from typing import Dict, List


class SeasonalAdvisor:
    def __init__(self):
        self.seasonal_strategies = {
            "winter": {
                "buying_advantages": [
                    "Fewer buyers = less competition",
                    "Sellers more motivated",
                    "Better negotiation power",
                    "Can identify insulation/heating issues"
                ],
                "buying_strategies": [
                    "Offer to close before year-end for seller tax benefits",
                    "Request seller-paid closing costs",
                    "Look for vacant properties"
                ],
                "mortgage_tips": [
                    "Lenders less busy = faster processing",
                    "Year-end lender quotas may mean better rates"
                ]
            },

            "spring": {
                "buying_advantages": [
                    "Largest inventory of the year",
                    "Perfect weather for viewing",
                    "See landscaping/gardens in bloom"
                ],
                "buying_strategies": [
                    "Be pre-approved BEFORE looking",
                    "Look at new listings within 24 hours",
                    "Consider 'offer review date' strategy"
                ],
                "mortgage_tips": [
                    "Rates often rise in spring due to demand",
                    "Lock rates early - processing times longer"
                ]
            },

            "summer": {
                "buying_advantages": [
                    "Families motivated to settle before school",
                    "Good weather for inspections",
                    "See neighborhood activity"
                ],
                "buying_strategies": [
                    "Target homes listed 30+ days",
                    "Look for relocation sellers",
                    "Check AC systems thoroughly"
                ]
            },

            "fall": {
                "buying_advantages": [
                    "Motivated sellers (didn't sell in spring/summer)",
                    "Less competition from families",
                    "Year-end tax planning opportunities"
                ],
                "buying_strategies": [
                    "Lowball offers more acceptable",
                    "Look for vacant properties",
                    "Ask for seller to pay closing costs"
                ]
            }
        }

        self.month_to_season = {
            1: "winter", 2: "winter", 3: "spring",
            4: "spring", 5: "spring", 6: "summer",
            7: "summer", 8: "summer", 9: "fall",
            10: "fall", 11: "fall", 12: "winter"
        }

    def get_current_season_advice(self) -> str:
        """Get advice for current season"""
        current_month = datetime.now().month
        season = self.month_to_season.get(current_month, "spring")
        return self.get_seasonal_advice(season)

    def get_seasonal_advice(self, season: str = None) -> str:
        """Get formatted seasonal advice"""
        if not season:
            season = self.month_to_season.get(datetime.now().month, "spring")

        if season not in self.seasonal_strategies:
            season = "spring"

        strategy = self.seasonal_strategies[season]

        response = f"**{season.upper()} REAL ESTATE STRATEGIES**\n\n"

        response += "**Buying Advantages:**\n"
        for advantage in strategy['buying_advantages'][:3]:
            response += f"• {advantage}\n"

        response += "\n**Top Buying Tips:**\n"
        for tip in strategy['buying_strategies'][:2]:
            response += f"• {tip}\n"

        if 'mortgage_tips' in strategy:
            response += "\n**Mortgage Tips:**\n"
            for tip in strategy['mortgage_tips']:
                response += f"• {tip}\n"

        return response

