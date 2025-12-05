"""
Timeline & Checklist Generator
Generates personalized timelines for homebuyers, investors, and renewals
Comprehensive version with detailed phases, tasks, and milestones
"""

from datetime import datetime, timedelta
import calendar
import logging
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)


class TimelineGenerator:
    """Generate personalized timelines for homebuying journeys."""

    @staticmethod
    def first_time_buyer_timeline(target_date: str = None, current_stage: str = "just_starting") -> dict:
        """
        Generate first-time buyer timeline.

        Args:
            target_date: Target closing date (YYYY-MM-DD) or None for 6-month default
            current_stage: "just_starting", "pre_approved", "house_hunting", "offer_made"
        """
        if target_date:
            try:
                target = datetime.strptime(target_date, "%Y-%m-%d")
                today = datetime.now()
                total_days = (target - today).days
                months_out = max(1, total_days // 30)
            except:
                months_out = 6
                target = datetime.now() + timedelta(days=180)
        else:
            months_out = 6
            target = datetime.now() + timedelta(days=180)

        # Adjust based on current stage
        if current_stage == "pre_approved":
            months_out = max(3, months_out - 2)
        elif current_stage == "house_hunting":
            months_out = max(2, months_out - 4)
        elif current_stage == "offer_made":
            months_out = 1

        timeline = {
            "target_date": target.strftime("%B %d, %Y"),
            "months_out": months_out,
            "current_stage": current_stage,
            "phases": []
        }

        # Phase 1: Preparation (1-2 months before starting search)
        if months_out >= 6 and current_stage in ["just_starting", "pre_approved"]:
            prep_phase = {
                "name": "Preparation & Financial Readiness",
                "timeline": "Month 1-2",
                "completed": current_stage != "just_starting",
                "tasks": [
                    {
                        "task": "Credit Check & Improvement",
                        "details": "Pull reports from Equifax & TransUnion. Aim for 680+ score.",
                        "duration": "2-4 weeks",
                        "priority": "high",
                        "resources": ["CreditKarma", "Borrowell (free reports)"]
                    },
                    {
                        "task": "Down Payment Verification",
                        "details": "Ensure 90-day paper trail for all down payment funds.",
                        "duration": "Immediate",
                        "priority": "high",
                        "resources": ["Bank statements", "Gift letter template if applicable"]
                    },
                    {
                        "task": "Budget Finalization",
                        "details": "Calculate total budget including 1.5-2% for closing costs.",
                        "duration": "1 week",
                        "priority": "high",
                        "resources": ["Closing cost calculator", "Property tax estimator"]
                    },
                    {
                        "task": "Pre-Approval Process",
                        "details": "Get fully pre-approved with rate hold (90-120 days).",
                        "duration": "1-3 days",
                        "priority": "high",
                        "resources": ["Document checklist", "Income verification documents"]
                    },
                    {
                        "task": "Realtor Selection",
                        "details": "Interview 2-3 agents, sign buyer representation agreement.",
                        "duration": "1-2 weeks",
                        "priority": "medium",
                        "resources": ["Agent interview questions", "Representation agreement template"]
                    }
                ],
                "milestones": [
                    "Pre-approval letter in hand",
                    "Clear budget established",
                    "Realtor selected"
                ]
            }
            timeline["phases"].append(prep_phase)

        # Phase 2: House Hunting
        if months_out >= 4 and current_stage in ["just_starting", "pre_approved", "house_hunting"]:
            hunt_start = 2 if current_stage == "just_starting" else 0
            hunt_phase = {
                "name": "Active House Hunting",
                "timeline": f"Month {hunt_start + 1}-{hunt_start + 3}",
                "completed": current_stage == "offer_made",
                "tasks": [
                    {
                        "task": "Property Search Setup",
                        "details": "Set up MLS alerts, download HouseSigma/Realtor.ca apps.",
                        "duration": "1 week",
                        "priority": "high",
                        "resources": ["HouseSigma app", "Realtor.ca alerts"]
                    },
                    {
                        "task": "Neighborhood Research",
                        "details": "Visit target areas at different times, check schools, amenities.",
                        "duration": "2-3 weeks",
                        "priority": "medium",
                        "resources": ["School rankings", "Crime maps", "Transit maps"]
                    },
                    {
                        "task": "Property Viewings",
                        "details": "View 10-15 properties minimum, attend open houses.",
                        "duration": "4-8 weeks",
                        "priority": "high",
                        "resources": ["Viewing checklist", "Measurement app"]
                    },
                    {
                        "task": "Offer Strategy Development",
                        "details": "Review recent comparables, develop negotiation strategy.",
                        "duration": "Ongoing",
                        "priority": "medium",
                        "resources": ["Sold property data", "Market analysis reports"]
                    }
                ],
                "milestones": [
                    "Found 3-5 strong contender properties",
                    "Understand market value in target areas",
                    "Ready to make competitive offer"
                ]
            }
            timeline["phases"].append(hunt_phase)

        # Phase 3: Offer & Due Diligence
        if months_out >= 2:
            due_diligence_phase = {
                "name": "Offer, Inspection & Financing",
                "timeline": "Month 4-5",
                "completed": False,
                "tasks": [
                    {
                        "task": "Offer Preparation & Submission",
                        "details": "Submit offer with appropriate conditions (financing, inspection).",
                        "duration": "1-3 days",
                        "priority": "high",
                        "resources": ["Offer template", "Deposit instructions"]
                    },
                    {
                        "task": "Home Inspection",
                        "details": "Schedule within 5-7 days of accepted offer. Budget $500-800.",
                        "duration": "2-4 hours inspection + report",
                        "priority": "high",
                        "resources": ["Certified home inspector", "Inspection checklist"]
                    },
                    {
                        "task": "Financing Finalization",
                        "details": "Submit all documents for final approval, property appraisal.",
                        "duration": "5-10 business days",
                        "priority": "high",
                        "resources": ["Final approval document checklist", "Appraisal process guide"]
                    },
                    {
                        "task": "Lawyer Engagement",
                        "details": "Lawyer reviews title, prepares documents, handles closing.",
                        "duration": "2-3 weeks",
                        "priority": "high",
                        "resources": ["Real estate lawyer", "Title insurance information"]
                    },
                    {
                        "task": "Home Insurance Arrangement",
                        "details": "Secure insurance binder required for closing.",
                        "duration": "1-2 days",
                        "priority": "high",
                        "resources": ["Insurance quotes", "Coverage checklist"]
                    }
                ],
                "milestones": [
                    "Firm deal (all conditions removed)",
                    "Final mortgage approval received",
                    "Closing date confirmed"
                ]
            }
            timeline["phases"].append(due_diligence_phase)

        # Phase 4: Closing & Move-In
        closing_phase = {
            "name": "Closing & Possession",
            "timeline": "Month 6/Final Month",
            "completed": False,
            "tasks": [
                {
                    "task": "Final Walkthrough",
                    "details": "Inspect property 24-48 hours before closing.",
                    "duration": "1-2 hours",
                    "priority": "high",
                    "resources": ["Final walkthrough checklist", "Camera for documentation"]
                },
                {
                    "task": "Closing Funds Preparation",
                    "details": "Obtain bank draft for down payment + closing costs.",
                    "duration": "1-2 days before closing",
                    "priority": "high",
                    "resources": ["Closing cost statement from lawyer", "Bank draft instructions"]
                },
                {
                    "task": "Key Exchange & Possession",
                    "details": "Receive keys after 2:00 PM typically on closing day.",
                    "duration": "Closing day",
                    "priority": "high",
                    "resources": ["Key receipt confirmation", "Property tax account setup"]
                },
                {
                    "task": "Utilities Transfer",
                    "details": "Arrange transfer of hydro, gas, water, internet services.",
                    "duration": "1-2 weeks before closing",
                    "priority": "medium",
                    "resources": ["Utility contact list", "Transfer request templates"]
                },
                {
                    "task": "Move-In Planning",
                    "details": "Book movers, arrange mail forwarding, change address.",
                    "duration": "2-4 weeks before closing",
                    "priority": "medium",
                    "resources": ["Mover checklist", "Canada Post forwarding"]
                }
            ],
            "milestones": [
                "Keys in hand",
                "Successfully moved in",
                "All utilities transferred"
            ]
        }
        timeline["phases"].append(closing_phase)

        return timeline

    @staticmethod
    def investor_timeline(property_type: str = "residential_rental", experience_level: str = "beginner") -> dict:
        """Generate investor property timeline."""

        timelines = {
            "beginner": {
                "education_phase": "1-2 months",
                "search_phase": "2-3 months",
                "closing_phase": "1-2 months",
                "rental_phase": "1 month"
            },
            "intermediate": {
                "education_phase": "2-4 weeks",
                "search_phase": "1-2 months",
                "closing_phase": "3-4 weeks",
                "rental_phase": "2-3 weeks"
            },
            "experienced": {
                "education_phase": "1-2 weeks",
                "search_phase": "3-6 weeks",
                "closing_phase": "2-3 weeks",
                "rental_phase": "1-2 weeks"
            }
        }

        timeline = timelines.get(experience_level, timelines["beginner"])

        phases = [
            {
                "name": "Education & Strategy",
                "duration": timeline["education_phase"],
                "tasks": [
                    "Define investment strategy (cash flow vs appreciation)",
                    "Learn local market fundamentals",
                    "Understand financing options for investors",
                    "Create investment criteria checklist",
                    "Set up financial tracking system"
                ],
                "key_decisions": [
                    "Target cap rate range",
                    "Preferred property type",
                    "Financing approach",
                    "Management strategy (self vs professional)"
                ]
            },
            {
                "name": "Deal Sourcing & Analysis",
                "duration": timeline["search_phase"],
                "tasks": [
                    "Set up MLS/property alerts",
                    "Analyze 20+ potential deals",
                    "Run detailed cash flow projections",
                    "Visit top 5-10 properties",
                    "Network with other investors/agents"
                ],
                "key_decisions": [
                    "Offer price strategy",
                    "Financing terms",
                    "Offer conditions",
                    "Due diligence scope"
                ]
            },
            {
                "name": "Due Diligence & Closing",
                "duration": timeline["closing_phase"],
                "tasks": [
                    "Property inspection",
                    "Rent comparables verification",
                    "Financing finalization",
                    "Legal review",
                    "Insurance arrangement"
                ],
                "key_decisions": [
                    "Final purchase decision",
                    "Financing acceptance",
                    "Property management selection",
                    "Insurance coverage"
                ]
            },
            {
                "name": "Rental Preparation",
                "duration": timeline["rental_phase"],
                "tasks": [
                    "Minor repairs/upgrades",
                    "Professional photos",
                    "Marketing & tenant screening",
                    "Lease preparation",
                    "Move-in coordination"
                ],
                "key_decisions": [
                    "Rental price",
                    "Tenant selection",
                    "Lease terms",
                    "Move-in date"
                ]
            }
        ]

        return {
            "experience_level": experience_level,
            "property_type": property_type,
            "total_timeline": f"{sum(int(t.split()[0]) for t in timeline.values() if t.split()[0].isdigit())} months",
            "phases": phases,
            "success_metrics": [
                "Positive cash flow from Day 1",
                "Cap rate meets target",
                "Quality tenant secured",
                "All systems operational"
            ]
        }

    @staticmethod
    def refinance_timeline(current_situation: str = "rate_shopping", days_until_renewal: int = 120) -> dict:
        """Generate mortgage refinance/renewal timeline."""

        if days_until_renewal <= 30:
            urgency = "urgent"
        elif days_until_renewal <= 60:
            urgency = "moderate"
        else:
            urgency = "planned"

        phases = []

        # Phase 1: Assessment
        phases.append({
            "name": "Current Situation Assessment",
            "timeline": "Immediate",
            "tasks": [
                "Review current mortgage statement",
                "Calculate break penalty (if applicable)",
                "Assess current equity position",
                "Check current credit score",
                "Gather recent income documentation"
            ],
            "documents_needed": [
                "Current mortgage statement",
                "Property tax assessment",
                "Recent pay stubs/T4s",
                "Current home insurance policy"
            ]
        })

        # Phase 2: Market Research
        research_duration = "1-2 weeks" if urgency == "planned" else "3-5 days"
        phases.append({
            "name": "Rate & Option Research",
            "timeline": research_duration,
            "tasks": [
                "Shop current lender's renewal offer",
                "Compare 3+ other lenders/brokers",
                "Analyze blend & extend options",
                "Calculate total cost comparison",
                "Consider changing mortgage type/terms"
            ],
            "comparison_points": [
                "Interest rate",
                "Features & flexibility",
                "Break penalties",
                "Total cost over term"
            ]
        })

        # Phase 3: Application
        app_duration = "2-3 weeks" if urgency == "planned" else "1-2 weeks"
        phases.append({
            "name": "Application & Approval",
            "timeline": app_duration,
            "tasks": [
                "Submit formal application",
                "Property appraisal (if required)",
                "Credit check",
                "Finalize new mortgage terms",
                "Receive formal approval"
            ],
            "documents_needed": [
                "Application forms",
                "Income verification",
                "Property information",
                "Identification"
            ]
        })

        # Phase 4: Closing
        closing_duration = "2-3 weeks" if days_until_renewal > 30 else "As soon as possible"
        phases.append({
            "name": "Closing & Transition",
            "timeline": closing_duration,
            "tasks": [
                "Sign new mortgage documents",
                "Pay break penalty (if applicable)",
                "Set up new payment schedule",
                "Cancel old mortgage payments",
                "Update property tax/insurance"
            ],
            "final_checks": [
                "All terms as agreed",
                "Payment amounts correct",
                "Start date confirmed",
                "Penalty calculation verified"
            ]
        })

        return {
            "urgency": urgency,
            "days_until_renewal": days_until_renewal,
            "recommended_start": f"{max(14, days_until_renewal - 30)} days before renewal",
            "total_estimated_duration": f"{min(60, max(30, days_until_renewal))} days",
            "phases": phases,
            "key_considerations": [
                f"Start at least {max(60, days_until_renewal)} days before renewal for best rates",
                "Consider break penalty vs long-term savings",
                "Evaluate if changing lenders is worthwhile",
                "Review all features, not just rate"
            ]
        }

    @staticmethod
    def generate_timeline_summary(timeline_data: dict, format: str = "text") -> str:
        """Generate human-readable timeline summary."""

        if format == "text":
            summary = [f"# {timeline_data.get('name', 'Home Buying Timeline')}"]

            if 'target_date' in timeline_data:
                summary.append(f"**Target Date:** {timeline_data['target_date']}")
                summary.append(f"**Time Remaining:** {timeline_data['months_out']} months")

            summary.append("")

            for phase in timeline_data.get('phases', []):
                summary.append(f"## {phase['name']} ({phase.get('timeline', 'Timeline')})")

                if phase.get('completed'):
                    summary.append("✅ **COMPLETED**")

                summary.append("**Tasks:**")
                for task in phase.get('tasks', []):
                    if isinstance(task, dict):
                        task_text = f"- {task['task']}"
                        if 'priority' in task and task['priority'] == 'high':
                            task_text += " ⭐"
                        if 'duration' in task:
                            task_text += f" ({task['duration']})"
                        summary.append(task_text)
                    else:
                        summary.append(f"- {task}")

                if 'milestones' in phase:
                    summary.append("")
                    summary.append("**Milestones:**")
                    for milestone in phase['milestones']:
                        summary.append(f"✓ {milestone}")

                summary.append("")

            if 'success_metrics' in timeline_data:
                summary.append("## Success Metrics")
                for metric in timeline_data['success_metrics']:
                    summary.append(f"• {metric}")

            return "\n".join(summary)

        elif format == "markdown":
            # Return as markdown
            return TimelineGenerator.generate_timeline_summary(timeline_data, "text")

        else:
            return str(timeline_data)

    @staticmethod
    def get_next_action(timeline_data: dict, current_date: datetime = None) -> str:
        """Get the next immediate action from timeline."""
        if not current_date:
            current_date = datetime.now()

        for phase in timeline_data.get('phases', []):
            if not phase.get('completed', False):
                tasks = phase.get('tasks', [])
                if tasks:
                    if isinstance(tasks[0], dict):
                        next_task = tasks[0]['task']
                        details = tasks[0].get('details', '')
                        return f"**Next Action:** {next_task}\n\n{details}"
                    else:
                        return f"**Next Action:** {tasks[0]}"

        return "All phases completed! 🎉"

    @staticmethod
    def calculate_days_until(target_date: str) -> int:
        """Calculate days until target date."""
        try:
            target = datetime.strptime(target_date, "%Y-%m-%d")
            today = datetime.now()
            return (target - today).days
        except:
            return 0

    @staticmethod
    def generate_monthly_calendar(target_date: str) -> list:
        """Generate monthly calendar from now until target date."""
        try:
            target = datetime.strptime(target_date, "%Y-%m-%d")
            today = datetime.now()

            months = []
            current = today.replace(day=1)

            while current <= target:
                month_data = {
                    "month": current.strftime("%B %Y"),
                    "weeks": []
                }

                # Get calendar for month
                cal = calendar.monthcalendar(current.year, current.month)

                for week in cal:
                    week_days = []
                    for day in week:
                        if day == 0:
                            week_days.append(None)
                        else:
                            date_str = f"{current.year}-{current.month:02d}-{day:02d}"
                            week_days.append({
                                "day": day,
                                "date": date_str,
                                "is_past": datetime(current.year, current.month, day) < today,
                                "is_target": date_str == target_date
                            })
                    month_data["weeks"].append(week_days)

                months.append(month_data)
                # Move to next month
                if current.month == 12:
                    current = current.replace(year=current.year + 1, month=1)
                else:
                    current = current.replace(month=current.month + 1)

            return months
        except:
            return []


    # ============================================================================
    # BACKWARD COMPATIBILITY METHODS
    # ============================================================================
    
    @staticmethod
    def first_time_buyer(months_out: int = 6) -> dict:
        """Backward compatibility wrapper for first_time_buyer."""
        timeline_data = TimelineGenerator.first_time_buyer_timeline(current_stage="just_starting")
        
        # Convert to old format
        result = {}
        
        if months_out >= 6:
            result["months_6_5"] = []
            for phase in timeline_data.get("phases", []):
                if phase["name"] == "Preparation & Financial Readiness":
                    for task in phase.get("tasks", []):
                        if isinstance(task, dict):
                            result["months_6_5"].append(f"📊 **{task['task']}**: {task.get('details', '')[:50]}")
        
        if months_out >= 4:
            result["months_4_3"] = []
            for phase in timeline_data.get("phases", []):
                if phase["name"] == "Active House Hunting":
                    for task in phase.get("tasks", []):
                        if isinstance(task, dict):
                            result["months_4_3"].append(f"👀 **{task['task']}**: {task.get('details', '')[:50]}")
        
        if months_out >= 2:
            result["months_2_1"] = []
            for phase in timeline_data.get("phases", []):
                if phase["name"] == "Offer, Inspection & Financing":
                    for task in phase.get("tasks", []):
                        if isinstance(task, dict):
                            result["months_2_1"].append(f"🤝 **{task['task']}**: {task.get('details', '')[:50]}")
        
        result["closing_week"] = []
        for phase in timeline_data.get("phases", []):
            if phase["name"] == "Closing & Possession":
                for task in phase.get("tasks", []):
                    if isinstance(task, dict):
                        result["closing_week"].append(f"✅ **{task['task']}**: {task.get('details', '')[:50]}")
        
        return result

    @staticmethod
    def format_timeline(timeline: dict, buyer_type: str = "first_time") -> str:
        """Backward compatibility wrapper for format_timeline."""
        if buyer_type == "first_time":
            response = "**🏠 First-Time Buyer Timeline:**\n\n"
            
            for phase, tasks in timeline.items():
                phase_name = phase.replace("_", " ").title()
                response += f"**{phase_name}:**\n"
                for task in tasks:
                    response += f"{task}\n"
                response += "\n"
            
            return response
        
        elif buyer_type == "investor":
            response = "**📊 Investor Property Timeline:**\n\n"
            
            for phase, tasks in timeline.items():
                phase_name = phase.replace("_", " ").title()
                response += f"**{phase_name}:**\n"
                for task in tasks:
                    response += f"{task}\n"
                response += "\n"
            
            return response
        
        elif buyer_type == "renewal":
            response = "**🔄 Mortgage Renewal Timeline:**\n\n"
            for step in timeline:
                response += f"{step}\n"
            
            return response
        
        return ""

    @staticmethod
    def renewal_timeline(months_before: int = 4) -> list:
        """Backward compatibility wrapper for renewal_timeline."""
        days_until = months_before * 30
        timeline_data = TimelineGenerator.refinance_timeline(days_until_renewal=days_until)
        
        steps = []
        if months_before >= 4:
            steps.append("**4 months out**: Review current rate vs market")
        if months_before >= 3:
            steps.append("**3 months out**: Shop 3+ lenders via Mandy")
        if months_before >= 2:
            steps.append("**2 months out**: Negotiate with current lender")
        if months_before >= 1:
            steps.append("**1 month out**: Sign renewal or switch lenders")
        
        steps.append("**Pro Tip**: Start 120 days before term ends for best rates")
        
        return steps
