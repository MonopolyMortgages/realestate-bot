"""
Lead Capture and Consultation Trigger System
"""

from typing import Dict, List
from datetime import datetime
import json
import os


class LeadCapture:
    """Handles lead capture and consultation triggers"""
    
    def __init__(self, leads_file: str = "leads.json"):
        self.leads_file = leads_file
        self.leads = self._load_leads()
    
    def _load_leads(self) -> List[Dict]:
        """Load existing leads from file"""
        if os.path.exists(self.leads_file):
            try:
                with open(self.leads_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def _save_leads(self):
        """Save leads to file"""
        with open(self.leads_file, 'w') as f:
            json.dump(self.leads, f, indent=2)
    
    def capture_lead(
        self,
        email: str,
        name: str = "",
        phone: str = "",
        question: str = "",
        answer: str = "",
        trigger_reason: str = "",
        metadata: Dict = None
    ) -> Dict:
        """
        Capture a new lead
        
        Returns:
            Lead record with ID
        """
        lead = {
            "id": len(self.leads) + 1,
            "timestamp": datetime.now().isoformat(),
            "email": email,
            "name": name,
            "phone": phone,
            "question": question,
            "answer_preview": answer[:200] if answer else "",
            "trigger_reason": trigger_reason,
            "status": "new",
            "metadata": metadata or {}
        }
        
        self.leads.append(lead)
        self._save_leads()
        
        return lead
    
    def get_consultation_message(self, trigger_reason: str) -> str:
        """Generate personalized consultation offer message"""
        
        messages = {
            "specific_numbers": """Based on the specific numbers you've shared, I'd love to run this through actual lender guidelines and give you a precise pre-approval estimate. Would you like me to:

1. Calculate your exact buying power with current rates
2. Show you 3 different loan program options
3. Get you a pre-approval letter (takes 15 minutes)

Let's make sure you're looking at the right price range.""",
            
            "timeline_mentioned": """Since you're looking to move forward soon, timing is everything. I can help you:

1. Get pre-approved today (most offers require this)
2. Understand current market conditions
3. Position your offer to be competitive

Would you like to schedule a quick 15-minute call to discuss your timeline?""",
            
            "complex_scenario": """This is a nuanced situation that deserves a personalized review. I specialize in complex scenarios like yours. 

Would you like me to:
1. Model this exact scenario with current lender guidelines
2. Show you specific programs that might work
3. Walk through the documentation you'll need

I can email you a detailed analysis if you'd like.""",
            
            "default": """I'd love to help you get a personalized mortgage plan. Based on your question, I can:

1. Run your specific numbers through current lender guidelines
2. Show you the best loan programs for your situation
3. Get you pre-approved (takes about 15 minutes)

Would you like to schedule a free consultation?"""
        }
        
        return messages.get(trigger_reason, messages["default"])
    
    def get_all_leads(self) -> List[Dict]:
        """Get all captured leads"""
        return self.leads
    
    def update_lead_status(self, lead_id: int, status: str):
        """Update lead status (new, contacted, booked, closed)"""
        for lead in self.leads:
            if lead["id"] == lead_id:
                lead["status"] = status
                lead["last_updated"] = datetime.now().isoformat()
                self._save_leads()
                return True
        return False
    
    def create_conversation_summary(
        self,
        conversation_history: List[Dict],
        difficult_situation: Dict = None,
        info_collected: Dict = None
    ) -> str:
        """
        Create a summary of the conversation for Mandy to review before calling
        """
        summary_parts = []
        
        # Add difficult situation context if detected
        if difficult_situation and difficult_situation.get("detected"):
            situation_type = difficult_situation.get("type", "unknown")
            situation_names = {
                "financial_hardship": "Financial Hardship",
                "job_loss": "Job Loss/Unemployment",
                "divorce": "Divorce/Separation",
                "health_issues": "Health Issues",
                "foreclosure": "Foreclosure Risk",
                "credit_problems": "Credit Problems",
                "death_grief": "Death/Grief"
            }
            summary_parts.append(f"⚠️ DIFFICULT SITUATION: {situation_names.get(situation_type, situation_type)}")
            summary_parts.append("")
        
        # Add collected information
        if info_collected:
            collected_info = []
            if info_collected.get("has_income"):
                collected_info.append("Income information")
            if info_collected.get("has_mortgage_amount"):
                collected_info.append("Mortgage amount")
            if info_collected.get("has_timeline"):
                collected_info.append("Timeline/urgency")
            if info_collected.get("has_specific_need"):
                collected_info.append("Specific needs/concerns")
            
            if collected_info:
                summary_parts.append(f"📋 Information Collected: {', '.join(collected_info)}")
                summary_parts.append("")
        
        # Add key conversation points (last 6-8 messages)
        if conversation_history:
            summary_parts.append("💬 Conversation Highlights:")
            # Get last 6-8 messages (3-4 exchanges)
            recent_messages = conversation_history[-8:] if len(conversation_history) > 8 else conversation_history
            
            for msg in recent_messages:
                role = msg.get("role", "")
                content = msg.get("content", "")
                if role == "user":
                    # Truncate long messages
                    if len(content) > 150:
                        content = content[:150] + "..."
                    summary_parts.append(f"   User: {content}")
                elif role == "assistant":
                    # Only include key assistant responses (first 100 chars)
                    if len(content) > 100:
                        content = content[:100] + "..."
                    summary_parts.append(f"   AI: {content}")
        
        # Add metadata notes if available
        summary_parts.append("")
        summary_parts.append("📝 Notes for Mandy:")
        summary_parts.append("- Review full conversation history in metadata for complete context")
        summary_parts.append("- Be empathetic and supportive given the situation")
        summary_parts.append("- Reference specific details mentioned in conversation")
        
        return "\n".join(summary_parts)

