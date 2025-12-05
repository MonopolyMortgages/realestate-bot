"""
Competitor Rate Comparison Engine
Compares rates across big banks, monoline lenders, credit unions, and alternatives
Comprehensive version with detailed lender profiles and personalized recommendations
"""

from datetime import datetime
import json
import logging
from typing import Dict, Optional

logger = logging.getLogger(__name__)


class RateComparison:
    """Compare mortgage rates across different lender types."""

    # Current market rates (would be updated regularly)
    CURRENT_RATES = {
        "date_updated": "2024-12-03",
        "sources": ["Industry data", "Ratehub.ca", "Bank websites"],
        "rates": {
            "big_banks": {
                "rbc": {
                    "5_year_fixed": 5.24,
                    "3_year_fixed": 5.34,
                    "variable": "Prime - 0.50%",
                    "prime_rate": 7.00,
                    "features": ["Full service banking", "Branch access", "Multi-product discounts"],
                    "qualification": "Strict income verification, 680+ credit score",
                    "best_for": "Customers wanting one-stop banking, first-time buyers wanting guidance"
                },
                "td": {
                    "5_year_fixed": 5.34,
                    "3_year_fixed": 5.44,
                    "variable": "Prime - 0.45%",
                    "prime_rate": 7.00,
                    "features": ["Flexible payment options", "Prepayment privileges", "Portability"],
                    "qualification": "Standard income docs, 680+ credit score",
                    "best_for": "Existing TD customers, those wanting branch support"
                },
                "scotia": {
                    "5_year_fixed": 5.29,
                    "3_year_fixed": 5.39,
                    "variable": "Prime - 0.55%",
                    "prime_rate": 7.00,
                    "features": ["Step mortgage option", "Professional banking", "Rewards programs"],
                    "qualification": "Standard verification, 680+ credit score",
                    "best_for": "Step mortgage seekers, reward program enthusiasts"
                },
                "bmo": {
                    "5_year_fixed": 5.19,
                    "3_year_fixed": 5.29,
                    "variable": "Prime - 0.60%",
                    "prime_rate": 7.00,
                    "features": ["Cashback offers", "Family banking", "US dollar options"],
                    "qualification": "Standard requirements, 680+ credit score",
                    "best_for": "First-time buyers, those wanting cash incentives"
                },
                "cibc": {
                    "5_year_fixed": 5.22,
                    "3_year_fixed": 5.32,
                    "variable": "Prime - 0.52%",
                    "prime_rate": 7.00,
                    "features": ["HomePower Plan", "Collateral charge option", "Quick close"],
                    "qualification": "Standard verification, 680+ credit score",
                    "best_for": "HELOC users, quick closing needs"
                }
            },
            "monoline_lenders": {
                "mcap": {
                    "5_year_fixed": 4.94,
                    "3_year_fixed": 5.04,
                    "variable": "Prime - 0.90%",
                    "prime_rate": 7.00,
                    "features": ["Competitive rates", "Broker access only", "Flexible terms"],
                    "qualification": "Standard to slightly flexible, 660+ credit score",
                    "best_for": "Rate-focused borrowers, broker clients"
                },
                "first_national": {
                    "5_year_fixed": 4.99,
                    "3_year_fixed": 5.09,
                    "variable": "Prime - 0.85%",
                    "prime_rate": 7.00,
                    "features": ["No-frills low rates", "Broker access", "Good service"],
                    "qualification": "Standard requirements, 660+ credit score",
                    "best_for": "Simple mortgage needs, rate shoppers"
                },
                "rmg": {
                    "5_year_fixed": 5.04,
                    "3_year_fixed": 5.14,
                    "variable": "Prime - 0.80%",
                    "prime_rate": 7.00,
                    "features": ["Quick approvals", "Broker network", "Various products"],
                    "qualification": "Standard to flexible, 650+ credit score",
                    "best_for": "Quick closing needs, various property types"
                },
                "cmls": {
                    "5_year_fixed": 5.09,
                    "3_year_fixed": 5.19,
                    "variable": "Prime - 0.75%",
                    "prime_rate": 7.00,
                    "features": ["Commercial options", "Broker access", "Portfolio lending"],
                    "qualification": "Flexible for strong applications",
                    "best_for": "Investors, commercial properties"
                }
            },
            "credit_unions": {
                "meridian": {
                    "5_year_fixed": 5.14,
                    "3_year_fixed": 5.24,
                    "variable": "Prime - 0.70%",
                    "prime_rate": 7.00,
                    "features": ["Member-owned", "Community focus", "Flexible underwriting"],
                    "qualification": "Membership required, slightly flexible",
                    "best_for": "Community-minded borrowers, Ontario residents"
                },
                "duca": {
                    "5_year_fixed": 5.09,
                    "3_year_fixed": 5.19,
                    "variable": "Prime - 0.75%",
                    "prime_rate": 7.00,
                    "features": ["Ethical banking", "Member rewards", "Flexible criteria"],
                    "qualification": "Membership required, community-focused",
                    "best_for": "Ethical banking supporters, GTA residents"
                },
                "libro": {
                    "5_year_fixed": 5.19,
                    "3_year_fixed": 5.29,
                    "variable": "Prime - 0.65%",
                    "prime_rate": 7.00,
                    "features": ["Ontario-focused", "Member profits shared", "Community grants"],
                    "qualification": "Membership required, Ontario focus",
                    "best_for": "Ontario residents wanting community impact"
                }
            },
            "alternative_lenders": {
                "b_lenders": {
                    "rate_range": "7.00% - 9.00%",
                    "typical_rate": 8.00,
                    "features": ["Credit issues OK", "Quick funding", "Short terms"],
                    "qualification": "Flexible - credit issues, self-employed OK",
                    "best_for": "Credit challenges, quick closing needs, bridge financing",
                    "examples": ["Home Trust", "Equitable Bank", "ICICI Bank"]
                },
                "private_lenders": {
                    "rate_range": "8.00% - 12.00%",
                    "typical_rate": 10.00,
                    "features": ["Very flexible", "Asset-based", "Quick close"],
                    "qualification": "Based on property equity, minimal income verification",
                    "best_for": "Credit issues, unique properties, quick funding",
                    "examples": ["Private investors", "Mortgage investment corporations"]
                }
            }
        }
    }

    @staticmethod
    def compare_lenders_for_borrower(borrower_profile: dict) -> dict:
        """
        Compare lenders based on borrower profile.

        Args:
            borrower_profile: {
                "credit_score": 700,
                "down_payment_pct": 20,
                "property_type": "primary_residence",
                "income_type": "employed",
                "mortgage_amount": 500000,
                "preferences": ["lowest_rate", "flexibility", "service"]
            }
        """
        credit_score = borrower_profile.get("credit_score", 700)
        down_payment = borrower_profile.get("down_payment_pct", 20)
        property_type = borrower_profile.get("property_type", "primary_residence")
        income_type = borrower_profile.get("income_type", "employed")
        mortgage_amount = borrower_profile.get("mortgage_amount", 500000)
        preferences = borrower_profile.get("preferences", ["lowest_rate"])

        recommendations = {
            "best_overall": None,
            "best_rate": None,
            "best_flexibility": None,
            "best_service": None,
            "lenders_by_category": {},
            "monthly_savings_vs_banks": 0
        }

        # Filter eligible lenders
        eligible_lenders = []

        # Big Banks (strictest)
        if credit_score >= 680 and down_payment >= 5 and income_type in ["employed", "government"]:
            for lender, data in RateComparison.CURRENT_RATES["rates"]["big_banks"].items():
                eligible_lenders.append({
                    "type": "big_bank",
                    "name": lender.upper(),
                    "rate_5yr": data["5_year_fixed"],
                    "features": data["features"],
                    "qualification": data["qualification"],
                    "best_for": data["best_for"],
                    "monthly_payment": RateComparison._calculate_monthly_payment(mortgage_amount, data["5_year_fixed"])
                })

        # Monoline Lenders (slightly more flexible)
        if credit_score >= 660 and down_payment >= 5:
            for lender, data in RateComparison.CURRENT_RATES["rates"]["monoline_lenders"].items():
                eligible_lenders.append({
                    "type": "monoline",
                    "name": lender.replace("_", " ").title(),
                    "rate_5yr": data["5_year_fixed"],
                    "features": data["features"],
                    "qualification": data["qualification"],
                    "best_for": data["best_for"],
                    "monthly_payment": RateComparison._calculate_monthly_payment(mortgage_amount, data["5_year_fixed"])
                })

        # Credit Unions
        if credit_score >= 650 and down_payment >= 10:
            for lender, data in RateComparison.CURRENT_RATES["rates"]["credit_unions"].items():
                eligible_lenders.append({
                    "type": "credit_union",
                    "name": lender.title(),
                    "rate_5yr": data["5_year_fixed"],
                    "features": data["features"],
                    "qualification": data["qualification"],
                    "best_for": data["best_for"],
                    "monthly_payment": RateComparison._calculate_monthly_payment(mortgage_amount, data["5_year_fixed"])
                })

        # Alternative lenders (if others don't qualify)
        if not eligible_lenders:
            b_lender_data = RateComparison.CURRENT_RATES["rates"]["alternative_lenders"]["b_lenders"]
            eligible_lenders.append({
                "type": "alternative",
                "name": "B-Lender",
                "rate_5yr": b_lender_data["typical_rate"],
                "features": b_lender_data["features"],
                "qualification": b_lender_data["qualification"],
                "best_for": b_lender_data["best_for"],
                "monthly_payment": RateComparison._calculate_monthly_payment(mortgage_amount, b_lender_data["typical_rate"])
            })

        # Sort by rate
        eligible_lenders.sort(key=lambda x: x["rate_5yr"])

        # Find best in each category
        if eligible_lenders:
            recommendations["best_overall"] = eligible_lenders[0]
            recommendations["best_rate"] = eligible_lenders[0]

            # Find best flexibility
            flexible_lenders = [l for l in eligible_lenders if "flexible" in l["qualification"].lower()]
            if flexible_lenders:
                recommendations["best_flexibility"] = min(flexible_lenders, key=lambda x: x["rate_5yr"])

            # Find best service
            service_lenders = [l for l in eligible_lenders if "service" in str(l["features"]).lower() or "full service" in str(l["features"]).lower()]
            if service_lenders:
                recommendations["best_service"] = min(service_lenders, key=lambda x: x["rate_5yr"])
            else:
                # Default to big banks for service
                big_banks = [l for l in eligible_lenders if l["type"] == "big_bank"]
                if big_banks:
                    recommendations["best_service"] = min(big_banks, key=lambda x: x["rate_5yr"])

            # Calculate savings vs typical bank rate
            if len(eligible_lenders) > 1:
                bank_rate = next((l["rate_5yr"] for l in eligible_lenders if l["type"] == "big_bank"), None)
                best_rate = eligible_lenders[0]["rate_5yr"]
                if bank_rate:
                    monthly_savings = RateComparison._calculate_monthly_payment(mortgage_amount, bank_rate) - RateComparison._calculate_monthly_payment(mortgage_amount, best_rate)
                    recommendations["monthly_savings_vs_banks"] = round(monthly_savings, 2)

        # Group by type
        for lender_type in ["big_bank", "monoline", "credit_union", "alternative"]:
            type_lenders = [l for l in eligible_lenders if l["type"] == lender_type]
            if type_lenders:
                recommendations["lenders_by_category"][lender_type] = type_lenders

        return recommendations

    @staticmethod
    def _calculate_monthly_payment(principal: float, annual_rate: float, years: int = 25) -> float:
        """Calculate monthly mortgage payment."""
        monthly_rate = annual_rate / 100 / 12
        months = years * 12

        if monthly_rate == 0:
            return principal / months

        payment = principal * (monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
        return round(payment, 2)

    @staticmethod
    def generate_comparison_table(borrower_profile: dict) -> str:
        """Generate comparison table for borrower."""
        recommendations = RateComparison.compare_lenders_for_borrower(borrower_profile)

        if not recommendations["best_overall"]:
            return "No lenders match your profile. Consider speaking with Mandy about alternative options."

        table = ["# Mortgage Lender Comparison", ""]

        # Summary
        table.append("## 🎯 Best Options For You")
        table.append("")

        if recommendations["best_overall"]:
            best = recommendations["best_overall"]
            table.append(f"**⭐ Best Overall:** {best['name']} ({best['type'].replace('_', ' ').title()})")
            table.append(f"  - Rate: {best['rate_5yr']}% 5-year fixed")
            table.append(f"  - Monthly Payment: ${best['monthly_payment']:,.0f}")
            table.append(f"  - Best For: {best['best_for']}")
            table.append("")

        if recommendations["best_rate"] and recommendations["best_rate"] != recommendations["best_overall"]:
            best_rate = recommendations["best_rate"]
            table.append(f"**💰 Lowest Rate:** {best_rate['name']} ({best_rate['type'].replace('_', ' ').title()})")
            table.append(f"  - Rate: {best_rate['rate_5yr']}% 5-year fixed")
            table.append("")

        if recommendations["best_service"]:
            best_service = recommendations["best_service"]
            table.append(f"**👨‍💼 Best Service:** {best_service['name']} ({best_service['type'].replace('_', ' ').title()})")
            table.append(f"  - Rate: {best_service['rate_5yr']}% 5-year fixed")
            table.append("")

        # Savings calculation
        if recommendations["monthly_savings_vs_banks"] > 0:
            savings = recommendations["monthly_savings_vs_banks"]
            table.append(f"**💸 Potential Savings:**")
            table.append(f"  - Monthly: **${savings:,.0f}**")
            table.append(f"  - Annual: **${savings * 12:,.0f}**")
            table.append(f"  - Over 5 years: **${savings * 12 * 5:,.0f}**")
            table.append(f"  *(vs typical big bank rates)*")
            table.append("")

        # Detailed comparison by category
        table.append("## 📊 Detailed Comparison")
        table.append("")

        for category, lenders in recommendations.get("lenders_by_category", {}).items():
            category_name = category.replace("_", " ").title()
            table.append(f"### {category_name}")
            table.append("")

            for lender in lenders[:3]:  # Show top 3 in each category
                table.append(f"**{lender['name']}**")
                table.append(f"- Rate: {lender['rate_5yr']}% 5-year fixed")
                table.append(f"- Payment: ${lender['monthly_payment']:,.0f}/month")

                # Highlight key features
                features = lender['features']
                if isinstance(features, list):
                    key_features = [f for f in features if any(word in f.lower() for word in ['flexible', 'quick', 'low', 'discount', 'service'])]
                    if key_features:
                        table.append(f"- Key Features: {', '.join(key_features[:2])}")

                table.append(f"- Qualification: {lender['qualification'][:50]}...")
                table.append("")

        # Advice based on profile
        table.append("## 💡 Recommendations")
        table.append("")

        credit_score = borrower_profile.get("credit_score", 700)
        down_payment = borrower_profile.get("down_payment_pct", 20)

        if credit_score >= 720 and down_payment >= 20:
            table.append("✅ **Excellent profile** - You qualify for the best rates from all lenders.")
            table.append("   Focus on getting multiple quotes and negotiating.")
        elif credit_score >= 680:
            table.append("✅ **Good profile** - You qualify for most lenders.")
            table.append("   Consider monoline lenders for better rates.")
        elif credit_score >= 650:
            table.append("⚠️ **Fair profile** - You may need to shop around.")
            table.append("   Credit unions and some monolines may offer better terms.")
        else:
            table.append("🔧 **Challenged profile** - Consider credit repair or alternative lenders.")
            table.append("   B-lenders can help while you improve your credit.")

        table.append("")
        table.append("## 📞 Next Steps")
        table.append("")
        table.append("1. **Get pre-approved** with your top choice")
        table.append("2. **Compare full offers** (not just rates)")
        table.append("3. **Consider features** like prepayment privileges")
        table.append("4. **Lock in your rate** for 90-120 days")
        table.append("")
        table.append("Mandy can help you navigate all these options!")

        return "\n".join(table)

    @staticmethod
    def get_rate_trends() -> dict:
        """Get historical rate trends."""
        # This would connect to a database in production
        trends = {
            "5_year_fixed": {
                "current": 4.94,
                "1_month_ago": 5.04,
                "3_months_ago": 5.14,
                "6_months_ago": 5.34,
                "1_year_ago": 5.54,
                "direction": "decreasing",
                "change_6mo": -0.40,
                "forecast": "Stable to slightly decreasing over next 3 months"
            },
            "variable": {
                "current": 6.10,  # Prime - 0.90
                "1_month_ago": 6.20,
                "3_months_ago": 6.40,
                "6_months_ago": 6.60,
                "1_year_ago": 6.80,
                "direction": "decreasing",
                "change_6mo": -0.50,
                "forecast": "Potential decreases if Bank of Canada cuts rates"
            },
            "prime_rate": {
                "current": 7.00,
                "last_change": "2024-07-01",
                "direction": "holding",
                "next_announcement": "Bank of Canada meetings: Jan 22, Mar 5, Apr 9, 2025"
            }
        }

        return trends

    @staticmethod
    def generate_rate_alert(borrower_profile: dict, threshold_change: float = 0.25) -> Optional[str]:
        """Generate rate alert if rates change significantly."""
        trends = RateComparison.get_rate_trends()

        # Check if rates dropped significantly
        if trends["5_year_fixed"]["change_6mo"] <= -threshold_change:
            current_best = RateComparison.compare_lenders_for_borrower(borrower_profile)

            if current_best["best_overall"]:
                best_rate = current_best["best_overall"]["rate_5yr"]
                old_rate = best_rate + abs(trends["5_year_fixed"]["change_6mo"])

                monthly_savings = RateComparison._calculate_monthly_payment(
                    borrower_profile.get("mortgage_amount", 500000),
                    old_rate
                ) - RateComparison._calculate_monthly_payment(
                    borrower_profile.get("mortgage_amount", 500000),
                    best_rate
                )

                return f"""🚨 **RATE ALERT**



Rates have dropped {abs(trends['5_year_fixed']['change_6mo']):.2f}% in the last 6 months!



**For your situation:**

• Old rate (6 months ago): {old_rate:.2f}%

• Current best rate: {best_rate:.2f}%

• Monthly savings: **${monthly_savings:,.0f}**

• Annual savings: **${monthly_savings * 12:,.0f}**



**Recommendation:** Consider locking in now before rates potentially rise again.



Book with Mandy to secure this rate!"""

        return None

    @staticmethod
    def compare_fixed_vs_variable(borrower_profile: dict) -> str:
        """Compare fixed vs variable rates for borrower."""
        mortgage_amount = borrower_profile.get("mortgage_amount", 500000)

        # Get best fixed rate
        fixed_recommendation = RateComparison.compare_lenders_for_borrower(borrower_profile)
        best_fixed = fixed_recommendation["best_overall"]["rate_5yr"] if fixed_recommendation["best_overall"] else 5.0

        # Get variable rate (approximate)
        variable_rate = 6.10  # Prime - 0.90

        # Calculate payments
        fixed_payment = RateComparison._calculate_monthly_payment(mortgage_amount, best_fixed)
        variable_payment = RateComparison._calculate_monthly_payment(mortgage_amount, variable_rate)

        # Historical analysis
        trends = RateComparison.get_rate_trends()

        comparison = f"""# Fixed vs Variable Rate Comparison



**For ${mortgage_amount:,.0f} mortgage:**



## 📊 Current Rates

• **5-Year Fixed:** {best_fixed:.2f}% → **${fixed_payment:,.0f}/month**

• **Variable Rate:** {variable_rate:.2f}% → **${variable_payment:,.0f}/month**

• **Difference:** ${variable_payment - fixed_payment:,.0f}/month



## 📈 Historical Context

• Fixed rates have {trends['5_year_fixed']['direction']} by {abs(trends['5_year_fixed']['change_6mo']):.2f}% in 6 months

• Variable rates typically beat fixed **80% of the time** over 25 years

• Current spread: {variable_rate - best_fixed:.2f}% (historical average: 1.5%)



## ✅ Fixed Rate Advantages

• Predictable payments for entire term

• Protection against rate increases

• Easier budgeting

• Best for: Risk-averse, first-time buyers, fixed income



## 📉 Variable Rate Advantages

• Lower initial rate (currently {variable_rate - best_fixed:.2f}% lower)

• Payment decreases if rates drop

• Lower break penalty (3 months interest)

• Best for: Risk-tolerant, short-term holders, rate-cut believers



## 💡 Recommendation

{"**Consider variable** - Rates expected to decrease, initial savings significant" if variable_rate < best_fixed + 0.5 else "**Consider fixed** - Small premium for certainty in uncertain times"}



**Next Step:** Mandy can run personalized projections for your situation."""

        return comparison


# ============================================================================
# BACKWARD COMPATIBILITY FUNCTIONS
# ============================================================================

COMPETITOR_RATES = {
    "big_banks": {
        "rbc": {"5_year_fixed": 5.24, "variable": "Prime - 0.50"},
        "td": {"5_year_fixed": 5.34, "variable": "Prime - 0.45"},
        "scotia": {"5_year_fixed": 5.29, "variable": "Prime - 0.55"},
        "notes": "Strict qualification, often highest rates"
    },
    "monoline_lenders": {
        "mcap": {"5_year_fixed": 4.94, "variable": "Prime - 0.90"},
        "first_national": {"5_year_fixed": 4.99, "variable": "Prime - 0.85"},
        "rmg": {"5_year_fixed": 5.04, "variable": "Prime - 0.80"},
        "notes": "Lower rates, broker-access only"
    },
    "credit_unions": {
        "meridian": {"5_year_fixed": 5.14, "variable": "Prime - 0.70"},
        "duca": {"5_year_fixed": 5.09, "variable": "Prime - 0.75"},
        "notes": "Member-focused, community-based"
    },
    "alternative_lenders": {
        "b_lenders": {"rate_range": "7-9%", "notes": "Credit issues OK"},
        "private": {"rate_range": "8-12%", "notes": "Quick funding, short term"}
    }
}


def calculate_payment(principal: float, annual_rate: float, years: int) -> float:
    """Backward compatibility wrapper for payment calculation."""
    return RateComparison._calculate_monthly_payment(principal, annual_rate, years)


def get_rate_comparison(user_profile: dict) -> str:
    """Backward compatibility wrapper for rate comparison."""
    # Convert old format to new format
    borrower_profile = {
        "credit_score": user_profile.get("credit_score", 700),
        "down_payment_pct": user_profile.get("down_payment_pct", 20),
        "mortgage_amount": user_profile.get("mortgage_amount", 500000),
        "property_type": user_profile.get("property_type", "primary_residence"),
        "income_type": user_profile.get("income_type", "employed")
    }
    
    recommendations = RateComparison.compare_lenders_for_borrower(borrower_profile)
    
    if not recommendations["best_overall"]:
        return "Consider credit unions or alternative A-lenders. Rates 5.5-6.5%."
    
    best = recommendations["best_overall"]
    mortgage_amount = borrower_profile["mortgage_amount"]
    
    # Get bank rate for comparison
    bank_rate = 5.24  # RBC default
    savings = RateComparison._calculate_monthly_payment(mortgage_amount, bank_rate) - RateComparison._calculate_monthly_payment(mortgage_amount, best["rate_5yr"])
    
    return f"""**Rate Comparison for You:**

🏦 **Big Banks**: 5.24-5.34% (RBC/TD)
⭐ **Monoline Lenders**: 4.94-5.04% (MCAP/First National)
👥 **Credit Unions**: 5.09-5.14% (DUCA/Meridian)

**Your Best Option**: {best['name']} ({best['type'].replace('_', ' ').title()})

**Monthly Savings**: ~${abs(savings):,.0f} on ${mortgage_amount:,.0f} mortgage

**Why**: Brokers access 30+ lenders, banks only offer their own products

Mandy can get you the {best['rate_5yr']}% rate with full feature mortgage."""


def format_rate_comparison_table() -> str:
    """Backward compatibility wrapper for rate comparison table."""
    response = "**📊 Current Rate Comparison:**\n\n"
    
    response += "**Big Banks:**\n"
    response += "• RBC: 5.24% (5-year fixed)\n"
    response += "• TD: 5.34% (5-year fixed)\n"
    response += "• Scotia: 5.29% (5-year fixed)\n\n"
    
    response += "**Monoline Lenders (Broker Access):**\n"
    response += "• MCAP: 4.94% (5-year fixed) ⭐ Best Rate\n"
    response += "• First National: 4.99% (5-year fixed)\n"
    response += "• RMG: 5.04% (5-year fixed)\n\n"
    
    response += "**Credit Unions:**\n"
    response += "• DUCA: 5.09% (5-year fixed)\n"
    response += "• Meridian: 5.14% (5-year fixed)\n\n"
    
    response += "**💡 Pro Tip**: Monoline lenders offer best rates but require broker access. Mandy can get you these rates!"
    
    return response
