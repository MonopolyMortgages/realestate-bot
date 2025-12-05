# app/success_stories.py

from typing import Dict, List
import random


class SuccessStories:
    def __init__(self):
        self.success_cases = [
            {
                "title": "Teacher Couple Buys First Home with 5% Down",
                "client": "Married teachers, combined income $95k",
                "challenge": "Competitive market, limited down payment",
                "solution": "CMHC-insured mortgage + Ontario first-time buyer programs",
                "outcome": "Purchased $450k home with only $22,500 down",
                "lesson": "Government programs + personal touch = success"
            },
            {
                "title": "Single Mom Builds 3-Property Portfolio",
                "client": "Single mother, nurse, $85k income",
                "challenge": "Single income, wanted passive income",
                "solution": "House hacking with CMHC-insured -> Portfolio method",
                "outcome": "Now owns 3 properties, $2,800/month cash flow",
                "lesson": "Start small, house hack, scale with equity"
            },
            {
                "title": "Retirees Downsize, Unlock $300k for Retirement",
                "client": "Retired couple, empty nesters",
                "challenge": "Too much house, needed retirement income",
                "solution": "Downsize + CHIP reverse mortgage strategy",
                "outcome": "$1,200/month dividend income + credit line",
                "lesson": "Right-size housing to fund retirement goals"
            },
            {
                "title": "First-Time Buyer Gets Toronto Condo with LTT Rebate",
                "client": "Young professional, $75k income, $30k savings",
                "challenge": "Toronto prices, wanted to stay in city",
                "solution": "5% down + Toronto double LTT rebate + RRSP HBP",
                "outcome": "Purchased $450k condo, saved $8k on LTT",
                "lesson": "Toronto rebates + RRSP HBP make city living affordable"
            },
            {
                "title": "Hamilton Investor Builds Portfolio with HELOC",
                "client": "Engineer, $100k income, owns primary residence",
                "challenge": "Wanted investment properties without selling primary",
                "solution": "HELOC on primary + investment property mortgages",
                "outcome": "3 rental properties, $3,200/month positive cash flow",
                "lesson": "Leverage existing equity to build portfolio"
            }
        ]

    def get_random_story(self) -> str:
        """Get a random success story"""
        story = random.choice(self.success_cases)

        response = f"🌟 **{story['title']}** 🌟\n\n"
        response += f"**Client:** {story['client']}\n"
        response += f"**Challenge:** {story['challenge']}\n"
        response += f"**Solution:** {story['solution']}\n"
        response += f"**Outcome:** {story['outcome']}\n"
        response += f"**Key Lesson:** {story['lesson']}\n"

        return response

    def get_stories_by_keyword(self, keyword: str) -> List[str]:
        """Get stories matching keyword"""
        keyword = keyword.lower()
        matching_stories = []

        for story in self.success_cases:
            if (keyword in story['title'].lower() or
                keyword in story['client'].lower() or
                keyword in story['challenge'].lower()):
                matching_stories.append(story)

        if not matching_stories:
            return [self.get_random_story()]

        responses = []
        for story in matching_stories[:2]:  # Max 2 stories
            response = f"📖 **{story['title']}**\n"
            response += f"• {story['outcome']}\n"
            response += f"• Lesson: {story['lesson']}\n"
            responses.append(response)

        return responses

