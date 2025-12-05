"""
Business Tools Integration Module
Integrates with CRM, Calendly, email, and other business tools
"""

import logging
from typing import Dict, List

logger = logging.getLogger(__name__)


class BusinessIntegrations:
    """Integrate with your business tools."""

    @staticmethod
    def create_crm_entry(user_data: dict, conversation_summary: str) -> dict:
        """Create CRM entry for follow-up."""
        # Template for your CRM (adjust based on your CRM)
        crm_entry = {
            "contact": {
                "name": user_data.get("name", "Chat User"),
                "email": user_data.get("email"),
                "phone": user_data.get("phone"),
                "source": "AI Chatbot",
                "tags": ["ai_lead", "mortgage_inquiry"]
            },
            "opportunity": {
                "type": user_data.get("inquiry_type", "mortgage"),
                "stage": "new_lead",
                "value": user_data.get("budget", 0),
                "next_action": "Call from Mandy"
            },
            "conversation_summary": conversation_summary,
            "ai_notes": {
                "interest_level": "high" if user_data.get("engaged", False) else "medium",
                "timeline": user_data.get("timeline", "unknown"),
                "budget_range": f"${user_data.get('min_budget', 0):,.0f}-${user_data.get('max_budget', 0):,.0f}",
                "property_type": user_data.get("property_type", "residential")
            }
        }

        # Here you would connect to your actual CRM
        # Options: Salesforce, HubSpot, Zoho, custom API
        return crm_entry

    @staticmethod
    def schedule_calendly(contact_info: dict, appointment_type: str = "30min_consultation") -> dict:
        """Schedule Calendly appointment."""
        # Your Calendly booking link
        base_url = "https://calendly.com/mlee-monopolymortgages"

        appointment_links = {
            "30min_consultation": f"{base_url}/30min",
            "pre_approval": f"{base_url}/preapproval",
            "refinance_review": f"{base_url}/refinance",
            "investment_analysis": f"{base_url}/investment"
        }

        link = appointment_links.get(appointment_type, f"{base_url}/30min")

        return {
            "link": link,
            "message": f"Book your {appointment_type.replace('_', ' ')}: {link}",
            "embed_code": f'<iframe src="{link}" width="100%" height="650" frameborder="0"></iframe>'
        }

    @staticmethod
    def send_followup_email(contact: dict, content_type: str) -> dict:
        """Send automated follow-up email."""
        templates = {
            "first_time_buyer": {
                "subject": "Your First-Time Home Buyer Guide from Monopoly Mortgages",
                "body": """Hi {name},

Following our chat, here's your First-Time Home Buyer Guide:

1. **Programs Checklist** - What you qualify for

2. **Budget Worksheet** - Calculate what you can afford  

3. **Timeline Planner** - 6-month buying plan

4. **Next Steps** - How to get pre-approved

Book your consultation: {calendly_link}

Best,

The Monopoly Mortgages Team"""
            },
            "rate_quote": {
                "subject": "Current Mortgage Rates & Analysis",
                "body": """Hi {name},

Here are the current rates we discussed:

5-Year Fixed: 4.94-5.44%

Variable: Prime - 0.90%

Personalized analysis for your situation attached.

Book rate lock: {calendly_link}"""
            }
        }

        template = templates.get(content_type, templates["first_time_buyer"])
        return template

    @staticmethod
    def prepare_document_checklist(inquiry_type: str) -> List[str]:
        """Generate document checklist."""
        checklists = {
            "pre_approval": [
                "Photo ID (Driver's license/passport)",
                "Latest pay stubs (last 30 days)",
                "T4 slips (last 2 years)",
                "NOA Notice of Assessment (last 2 years)",
                "Bank statements (90 days, all pages)",
                "Down payment proof (90-day history)"
            ],
            "refinance": [
                "Current mortgage statement",
                "Property tax assessment",
                "Home insurance policy",
                "All of the pre-approval documents",
                "Appraisal (if ordered)"
            ],
            "investment": [
                "All pre-approval documents",
                "Rental property address/details",
                "Lease agreements (if existing)",
                "Property tax statements",
                "Income/expense statements"
            ]
        }

        return checklists.get(inquiry_type, checklists["pre_approval"])

