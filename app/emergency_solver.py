# app/emergency_solver.py

import json
from datetime import datetime
from typing import Dict, List, Optional


class EmergencySolver:
    def __init__(self):
        self.emergency_solutions = {
            "job_loss": {
                "title": "Job Loss Emergency",
                "immediate_actions": [
                    "Contact your mortgage lender immediately - don't wait for missed payments",
                    "Ask about payment deferral or forbearance options",
                    "Apply for Employment Insurance (EI) immediately at canada.ca/ei",
                    "Review your mortgage insurance policy for job loss coverage"
                ],
                "step_by_step": [
                    "Day 1: Call lender, explain situation",
                    "Week 1: Gather documents (termination letter, EI application)",
                    "Week 2: Submit formal payment deferral request",
                    "Month 1: Review budget, prioritize essential expenses"
                ],
                "resources": [
                    "Credit Counselling Society: 1-888-527-8999",
                    "Employment Insurance: 1-800-206-7218",
                    "Canada Mortgage Benefit Program",
                    "Ontario Works (if eligible)"
                ]
            },

            "divorce": {
                "title": "Divorce or Separation",
                "immediate_actions": [
                    "Consult with a real estate attorney specializing in divorce",
                    "Get the house appraised immediately",
                    "Review mortgage documents for joint liability",
                    "Contact lender about assumption possibilities"
                ],
                "options": [
                    "Sell and split proceeds",
                    "One party buys out the other (requires refinancing)",
                    "Co-ownership with formal agreement",
                    "Rental income to cover payments during transition"
                ]
            },

            "medical_emergency": {
                "title": "Medical Emergency/Disability",
                "immediate_actions": [
                    "Check mortgage for disability insurance rider",
                    "Contact hospital social worker for housing assistance programs",
                    "Apply for CPP Disability benefits",
                    "Review ODSP (Ontario Disability Support Program) eligibility"
                ],
                "programs": [
                    "Mortgage Payment Deferral for Medical Hardship",
                    "Interest-Only Payments (temporary)",
                    "Amortization Extension to Reduce Payments",
                    "Critical Illness Insurance Claims"
                ]
            }
        }

        self.emergency_keywords = {
            "job_loss": ["lost my job", "laid off", "unemployed", "terminated", "fired", "job loss"],
            "divorce": ["divorce", "separating", "splitting up", "marriage ending", "separation"],
            "medical_emergency": ["hospital", "sick", "disabled", "medical bills", "surgery", "disability", "illness"]
        }

    def detect_emergency(self, user_message: str) -> Optional[str]:
        """Detect if user is describing an emergency situation"""
        user_message_lower = user_message.lower()

        for emergency_type, keywords in self.emergency_keywords.items():
            for keyword in keywords:
                if keyword in user_message_lower:
                    return emergency_type

        return None

    def get_emergency_plan(self, emergency_type: str) -> Dict:
        """Get comprehensive emergency plan"""
        if emergency_type in self.emergency_solutions:
            return self.emergency_solutions[emergency_type]

        return {
            "title": "Financial/Mortgage Emergency",
            "immediate_actions": [
                "STAY CALM - Most mortgage problems have solutions",
                "Contact your mortgage servicer TODAY",
                "Answer all calls and letters from your lender",
                "Gather your financial documents"
            ]
        }

    def generate_emergency_response(self, emergency_type: str) -> str:
        """Generate a compassionate emergency response"""
        plan = self.get_emergency_plan(emergency_type)

        response = f"🚨 **{plan['title']}** 🚨\n\n"
        response += "I understand this is stressful. Here's exactly what to do:\n\n"

        # Immediate actions
        response += "**IMMEDIATE ACTIONS (Next 24-48 hours):**\n"
        for i, action in enumerate(plan.get('immediate_actions', []), 1):
            response += f"{i}. {action}\n"

        # Additional resources if available
        if 'resources' in plan:
            response += "\n**RESOURCES:**\n"
            for resource in plan['resources']:
                response += f"• {resource}\n"

        # Add encouragement
        response += "\n💪 **You can get through this.** Most homeowners facing hardship eventually recover."
        response += "\n📞 **Call your lender TODAY** - they have more options than you think."

        return response

