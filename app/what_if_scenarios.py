"""
What-If Scenario Calculator
Handles "what if" questions like rate changes, down payment variations, etc.
Comprehensive version with robust error handling and user-friendly responses.
"""

import math
import re
import logging
from typing import Dict, Optional, Tuple, List

logger = logging.getLogger(__name__)


class WhatIfCalculator:
    """Calculate mortgage scenario impacts with robust error handling."""

    @staticmethod
    def calculate_monthly_payment(principal: float, annual_rate: float, years: int = 25) -> float:
        """Calculate monthly mortgage payment with validation."""
        try:
            if principal <= 0:
                return 0

            if annual_rate <= 0:
                return principal / (years * 12)

            monthly_rate = annual_rate / 100 / 12
            months = years * 12

            # Handle very small rates
            if monthly_rate < 0.000001:
                return principal / months

            payment = principal * (monthly_rate * math.pow(1 + monthly_rate, months)) / (math.pow(1 + monthly_rate, months) - 1)
            return round(payment, 2)
        except (ValueError, ZeroDivisionError, OverflowError):
            # Fallback calculation
            return round(principal / (years * 12) * (1 + annual_rate/100/12), 2)

    @staticmethod
    def rate_change_impact(current_rate: float, new_rate: float, mortgage_amount: float, years: int = 25) -> dict:
        """Calculate impact of rate change with safe defaults."""
        try:
            current_payment = WhatIfCalculator.calculate_monthly_payment(mortgage_amount, current_rate, years)
            new_payment = WhatIfCalculator.calculate_monthly_payment(mortgage_amount, new_rate, years)

            monthly_change = new_payment - current_payment

            return {
                "current_payment": current_payment,
                "new_payment": new_payment,
                "monthly_change": round(monthly_change, 2),
                "annual_change": round(monthly_change * 12, 2),
                "change_percentage": round(((new_payment / current_payment) - 1) * 100, 1) if current_payment > 0 else 0,
                "total_mortgage": mortgage_amount,
                "rate_increase": new_rate - current_rate,
                "current_rate": current_rate,
                "new_rate": new_rate,
                "rate_change": new_rate - current_rate
            }
        except Exception:
            # Fallback simple calculation
            monthly_increase = mortgage_amount * (new_rate - current_rate) / 100 / 12
            return {
                "current_payment": round(mortgage_amount * current_rate / 100 / 12, 2),
                "new_payment": round(mortgage_amount * new_rate / 100 / 12, 2),
                "monthly_change": round(monthly_increase, 2),
                "annual_change": round(monthly_increase * 12, 2),
                "change_percentage": round(((new_rate - current_rate) / current_rate) * 100, 1) if current_rate > 0 else 0,
                "total_mortgage": mortgage_amount,
                "rate_increase": new_rate - current_rate,
                "current_rate": current_rate,
                "new_rate": new_rate,
                "rate_change": new_rate - current_rate
            }

    @staticmethod
    def down_payment_analysis(price: float, current_down_pct: float, new_down_pct: float, rate: float = 5.0, years: int = 25) -> dict:
        """Analyze impact of different down payments."""
        try:
            current_down = price * (current_down_pct / 100)
            new_down = price * (new_down_pct / 100)

            current_mortgage = price - current_down
            new_mortgage = price - new_down

            current_payment = WhatIfCalculator.calculate_monthly_payment(current_mortgage, rate, years)
            new_payment = WhatIfCalculator.calculate_monthly_payment(new_mortgage, rate, years)

            # CMHC insurance premiums (2024 rates)
            cmhc_rates = {
                5: 4.00,    # 5-9.99% down
                10: 3.10,   # 10-14.99% down
                15: 2.80,   # 15-19.99% down
                20: 0.00    # 20%+ down, no insurance
            }

            # Get CMHC rate for current down payment
            current_cmhc_rate = 0
            for threshold, premium in sorted(cmhc_rates.items(), reverse=True):
                if current_down_pct >= threshold:
                    current_cmhc_rate = premium
                    break

            # Get CMHC rate for new down payment
            new_cmhc_rate = 0
            for threshold, premium in sorted(cmhc_rates.items(), reverse=True):
                if new_down_pct >= threshold:
                    new_cmhc_rate = premium
                    break

            current_cmhc_cost = current_mortgage * (current_cmhc_rate / 100)
            new_cmhc_cost = new_mortgage * (new_cmhc_rate / 100)
            cmhc_savings = current_cmhc_cost - new_cmhc_cost

            # Monthly savings including CMHC amortized over mortgage term
            monthly_payment_savings = current_payment - new_payment
            monthly_cmhc_savings = cmhc_savings / (years * 12)
            total_monthly_savings = monthly_payment_savings + monthly_cmhc_savings

            # Break-even calculation (how long to recoup extra down payment)
            extra_cash_needed = new_down - current_down
            if total_monthly_savings > 0:
                break_even_months = extra_cash_needed / total_monthly_savings
                break_even_years = break_even_months / 12
            else:
                break_even_years = float('inf')

            return {
                "price": price,
                "current_down_payment": current_down,
                "new_down_payment": new_down,
                "extra_cash_needed": round(extra_cash_needed, 2),
                "current_mortgage": current_mortgage,
                "new_mortgage": new_mortgage,
                "current_payment": current_payment,
                "new_payment": new_payment,
                "monthly_payment_savings": round(monthly_payment_savings, 2),
                "current_cmhc_cost": round(current_cmhc_cost, 2),
                "new_cmhc_cost": round(new_cmhc_cost, 2),
                "cmhc_savings": round(cmhc_savings, 2),
                "total_monthly_savings": round(total_monthly_savings, 2),
                "break_even_years": round(break_even_years, 1),
                "avoid_cmhc": new_down_pct >= 20 and current_down_pct < 20,
                # Backward compatibility fields
                "purchase_price": price,
                "current_down_percent": current_down_pct,
                "new_down_percent": new_down_pct,
                "down_payment_increase": new_down - current_down,
                "mortgage_change": new_mortgage - current_mortgage,
                "current_cmhc": current_cmhc_cost,
                "new_cmhc": new_cmhc_cost
            }
        except Exception as e:
            logger.error(f"Error in down_payment_analysis: {e}")
            # Simple fallback calculation
            extra_cash = price * (new_down_pct - current_down_pct) / 100
            monthly_savings = extra_cash * rate / 100 / 12
            return {
                "extra_cash_needed": round(extra_cash, 2),
                "monthly_payment_savings": round(monthly_savings, 2),
                "break_even_years": round(extra_cash / (monthly_savings * 12), 1) if monthly_savings > 0 else 99,
                "simple_calculation": True,
                "price": price,
                "current_down_payment": price * (current_down_pct / 100),
                "new_down_payment": price * (new_down_pct / 100)
            }

    @staticmethod
    def wait_vs_buy_analysis(current_rate: float, future_rate: float, price: float,
                           down_payment: float, rent_cost: float, months_to_wait: int = 6,
                           annual_appreciation: float = 3.0) -> dict:
        """Analyze waiting for rate drop vs buying now."""
        try:
            mortgage_amount = price - down_payment

            # Buy now scenario
            buy_now_payment = WhatIfCalculator.calculate_monthly_payment(mortgage_amount, current_rate)
            buy_now_total = buy_now_payment * months_to_wait

            # Estimate equity built (simplified: 40% of payments go to principal early on)
            equity_built = buy_now_payment * months_to_wait * 0.4

            # Wait scenario
            wait_payment = WhatIfCalculator.calculate_monthly_payment(mortgage_amount, future_rate)
            rent_total = rent_cost * months_to_wait

            # Price appreciation while waiting
            monthly_appreciation = annual_appreciation / 12 / 100
            future_price = price * math.pow(1 + monthly_appreciation, months_to_wait)
            price_increase = future_price - price

            # Future mortgage amount (higher due to price increase)
            future_mortgage = future_price - down_payment

            # Net cost comparison
            buy_now_total_cost = buy_now_total
            wait_total_cost = rent_total + price_increase

            net_difference = buy_now_total_cost - wait_total_cost

            # Breakeven calculation
            if wait_payment < buy_now_payment:
                monthly_payment_savings = buy_now_payment - wait_payment
                if monthly_payment_savings > 0:
                    breakeven_months = price_increase / monthly_payment_savings
                else:
                    breakeven_months = float('inf')
            else:
                breakeven_months = float('inf')

            return {
                "scenario": f"Wait {months_to_wait} months for {current_rate - future_rate:.1f}% rate drop",
                "buy_now": {
                    "monthly_payment": round(buy_now_payment, 2),
                    f"{months_to_wait}_month_cost": round(buy_now_total, 2),
                    "equity_built": round(equity_built, 2),
                    "interest_rate": current_rate
                },
                "wait": {
                    "monthly_payment": round(wait_payment, 2),
                    "rent_cost": round(rent_total, 2),
                    "price_increase": round(price_increase, 2),
                    "future_price": round(future_price, 2),
                    "future_mortgage": round(future_mortgage, 2),
                    "interest_rate": future_rate
                },
                "comparison": {
                    "net_difference": round(net_difference, 2),
                    "breakeven_months": round(breakeven_months, 1),
                    "total_wait_cost": round(rent_total + price_increase, 2),
                    "advantage": "buy_now" if net_difference < 0 else "wait"
                }
            }
        except Exception as e:
            logger.error(f"Error in wait_vs_buy_analysis: {e}")
            # Fallback simple comparison
            return {
                "scenario": f"Wait {months_to_wait} months analysis",
                "simple_estimate": {
                    "rent_cost": rent_cost * months_to_wait,
                    "price_increase_estimate": price * (annual_appreciation / 100) * (months_to_wait / 12),
                    "payment_savings_per_month": mortgage_amount * (current_rate - future_rate) / 100 / 12
                }
            }

    @staticmethod
    def affordability_analysis(income: float, down_payment: float, other_debt: float = 0,
                             property_tax_rate: float = 0.008, heating_estimate: float = 100) -> dict:
        """Calculate how much mortgage someone can afford."""
        try:
            # GDS ratio (max 39%): Mortgage + Property Tax + Heat + 50% Condo Fees
            # TDS ratio (max 44%): GDS + Other Debt Payments

            # Convert annual income to monthly
            monthly_income = income / 12

            # Calculate maximum GDS payment
            max_gds_payment = monthly_income * 0.39

            # Estimate other housing costs (property tax, heat)
            # We'll calculate these based on purchase price later

            # Simple rule of thumb: 4-5x income
            rule_of_thumb_max = income * 4.5

            # More precise calculation
            # Assume 5% interest rate for qualification
            qual_rate = 5.25  # Stress test rate

            # Maximum mortgage payment based on GDS
            # This is iterative, so we'll approximate
            max_mortgage_payment = monthly_income * 0.32  # Leave room for taxes/heat

            # Calculate mortgage amount from payment
            monthly_rate = qual_rate / 100 / 12
            months = 25 * 12

            max_mortgage = max_mortgage_payment * ((math.pow(1 + monthly_rate, months) - 1) / (monthly_rate * math.pow(1 + monthly_rate, months)))

            # Adjust for property taxes and heat
            adjusted_max_mortgage = max_mortgage * 0.9  # 10% adjustment

            # Total purchase price with down payment
            total_purchase_power = adjusted_max_mortgage + down_payment

            return {
                "annual_income": income,
                "monthly_income": round(monthly_income, 2),
                "down_payment": down_payment,
                "rule_of_thumb_max": round(rule_of_thumb_max, 2),
                "estimated_max_mortgage": round(adjusted_max_mortgage, 2),
                "estimated_purchase_power": round(total_purchase_power, 2),
                "gds_ratio_limit": 0.39,
                "tds_ratio_limit": 0.44,
                "stress_test_rate": qual_rate,
                "calculation_method": "GDS/TDS approximation"
            }
        except Exception as e:
            logger.error(f"Error in affordability_analysis: {e}")
            # Fallback simple calculation
            return {
                "annual_income": income,
                "down_payment": down_payment,
                "simple_max_mortgage": income * 4,
                "simple_purchase_power": (income * 4) + down_payment,
                "note": "Simple 4x income rule"
            }


class WhatIfResponseGenerator:
    """Generate user-friendly responses from what-if calculations."""

    @staticmethod
    def generate_rate_change_response(result: dict) -> str:
        """Generate response for rate change scenario."""
        increase = result.get("rate_increase", result.get("rate_change", 0))
        direction = "rise" if increase > 0 else "drop"

        response = [
            f"**If rates {direction} {abs(increase):.1f}% on ${result.get('total_mortgage', result.get('mortgage_amount', 0)):,.0f} mortgage:**",
            "",
            f"📊 **Monthly Impact:**",
            f"• Current payment ({result.get('current_rate', 5.0):.1f}%): **${result.get('current_payment', 0):,.0f}**",
            f"• New payment: **${result.get('new_payment', 0):,.0f}**",
            f"• **Change:** ${result.get('monthly_change', 0):,.0f}/month (${result.get('annual_change', 0):,.0f}/year)",
            f"• **Percentage:** {result.get('change_percentage', 0)}%",
            ""
        ]

        if increase > 0:
            response.append(f"💡 **Strategy:** Consider locking in a fixed rate if you're risk-averse.")
        else:
            response.append(f"💡 **Strategy:** Variable rates may offer savings if you believe rates will stay stable or drop further.")

        return "\n".join(response)

    @staticmethod
    def generate_down_payment_response(result: dict) -> str:
        """Generate response for down payment scenario."""
        extra_cash = result.get("extra_cash_needed", result.get("down_payment_increase", 0))

        response = [
            f"**Increasing down payment analysis:**",
            "",
            f"💰 **Financial Impact:**",
            f"• Extra cash needed: **${extra_cash:,.0f}**",
            f"• Monthly payment savings: **${result.get('monthly_payment_savings', 0):,.0f}**",
        ]

        if result.get("cmhc_savings", result.get("current_cmhc", 0) - result.get("new_cmhc", 0)) > 0:
            cmhc_savings = result.get("cmhc_savings", result.get("current_cmhc", 0) - result.get("new_cmhc", 0))
            response.append(f"• CMHC insurance savings: **${cmhc_savings:,.0f}**")

        if result.get("avoid_cmhc", False) or result.get("new_down_percent", 0) >= 20:
            response.append(f"• **Avoids CMHC insurance entirely**")

        total_savings = result.get("total_monthly_savings", result.get("monthly_payment_savings", 0))
        response.append(f"• **Total monthly savings:** ${total_savings:,.0f}")
        response.append(f"")

        break_even = result.get("break_even_years", 99)
        response.append(f"🔄 **Break-even:** {break_even} years")
        response.append(f"")

        if break_even <= 5:
            response.append(f"✅ **Worth it** - Recoup investment in {break_even} years")
        elif break_even <= 10:
            response.append(f"🤔 **Consider** - {break_even} year break-even is moderate")
        else:
            response.append(f"⚠️ **Questionable** - {break_even}+ year break-even is long")

        return "\n".join(response)

    @staticmethod
    def generate_wait_vs_buy_response(result: dict) -> str:
        """Generate response for wait vs buy analysis."""
        scenario = result.get("scenario", "Wait analysis")
        months = scenario.split(" ")[1] if " " in scenario else "6"

        response = [
            f"**{scenario}:**",
            "",
            f"🏠 **Buy Now:**",
            f"• Payment: ${result.get('buy_now', {}).get('monthly_payment', 0):,.0f}/month",
            f"• {months}-month cost: ${result.get('buy_now', {}).get(f'{months}_month_cost', 0):,.0f}",
            f"• Equity built: ~${result.get('buy_now', {}).get('equity_built', 0):,.0f}",
            "",
            f"⏳ **Wait {months} Months:**",
            f"• Rent cost: ${result.get('wait', {}).get('rent_cost', 0):,.0f}",
            f"• Price increase: ${result.get('wait', {}).get('price_increase', 0):,.0f}",
            f"• Future payment: ${result.get('wait', {}).get('monthly_payment', 0):,.0f}/month",
            "",
            f"📈 **Comparison:**",
            f"• Net difference: **${result.get('comparison', {}).get('net_difference', 0):,.0f}**",
            f"• Breakeven: {result.get('comparison', {}).get('breakeven_months', 0)} months of lower payments",
            "",
        ]

        advantage = result.get("comparison", {}).get("advantage", "unknown")
        if advantage == "buy_now":
            response.append(f"✅ **Verdict: Buy now** - Waiting costs more overall")
        else:
            response.append(f"✅ **Verdict: Consider waiting** - Potential savings if rates drop as expected")

        wait_data = result.get("wait", {})
        if wait_data.get("price_increase", 0) > 0 and wait_data.get("rent_cost", 0) > 0:
            appreciation_pct = (wait_data["price_increase"] / wait_data["rent_cost"]) * 12 * 100
            response.append(f"")
            response.append(f"⚠️ **Note:** Assumes {appreciation_pct:.1f}% annual appreciation")

        return "\n".join(response)

    @staticmethod
    def generate_affordability_response(result: dict) -> str:
        """Generate response for affordability analysis."""
        response = [
            f"**Affordability Analysis:**",
            "",
            f"📊 **Based on ${result.get('annual_income', 0):,.0f} annual income:**",
            f"• Monthly income: ${result.get('monthly_income', 0):,.0f}",
            f"• Down payment: ${result.get('down_payment', 0):,.0f}",
            "",
            f"🎯 **Purchase Power Estimates:**",
        ]

        rule_of_thumb = result.get("rule_of_thumb_max", result.get("simple_max_mortgage", 0))
        response.append(f"• Simple rule (4.5x income): **${rule_of_thumb:,.0f}**")

        if "estimated_purchase_power" in result:
            response.append(f"• GDS/TDS calculation: **${result['estimated_purchase_power']:,.0f}**")
            response.append(f"  (Includes ${result['down_payment']:,.0f} down payment)")
        else:
            response.append(f"• Including down payment: **${result.get('simple_purchase_power', 0):,.0f}**")

        response.append("")
        response.append(f"📝 **Qualification Rules:**")
        response.append(f"• GDS ratio max: {result.get('gds_ratio_limit', 0.39)*100:.0f}%")
        response.append(f"• TDS ratio max: {result.get('tds_ratio_limit', 0.44)*100:.0f}%")
        response.append(f"• Stress test rate: {result.get('stress_test_rate', 5.25)}%")

        response.append("")
        response.append("💡 **Next Steps:** Get pre-approved for exact amount")

        return "\n".join(response)


def extract_numbers_from_text(text: str) -> List[float]:
    """Extract all numbers from text, handling various formats."""
    # Remove commas for thousands
    text = text.replace(',', '')

    # Handle "1.2 million", "800k", etc.
    text_lower = text.lower()

    # Replace word numbers
    replacements = {
        'million': '000000',
        'mill': '000000',
        'm': '000000',
        'thousand': '000',
        'k': '000',
        'grand': '000'
    }

    for word, replacement in replacements.items():
        text_lower = text_lower.replace(word, replacement)

    # Extract all numbers
    numbers = re.findall(r'\d+\.?\d*', text_lower)

    # Convert to floats
    result = []
    for num in numbers:
        try:
            result.append(float(num))
        except ValueError:
            continue

    return result


def parse_what_if_question(user_message: str) -> dict:
    """Parse what-if question to extract parameters."""
    user_lower = user_message.lower()
    params = {
        "type": "unknown",
        "numbers": extract_numbers_from_text(user_message)
    }

    # Detect question type
    if any(phrase in user_lower for phrase in ["what if", "if rates", "rate change", "rate rise", "rate drop"]):
        params["type"] = "rate_change"
    elif any(phrase in user_lower for phrase in ["down payment", "put down", "downpayment"]):
        params["type"] = "down_payment"
    elif any(phrase in user_lower for phrase in ["wait", "should i wait", "timing"]):
        params["type"] = "wait_vs_buy"
    elif any(phrase in user_lower for phrase in ["afford", "qualify", "how much can i", "purchase power"]):
        params["type"] = "affordability"
    elif any(phrase in user_lower for phrase in ["calculate", "scenario", "analysis"]):
        params["type"] = "general"

    # Extract mortgage amount if mentioned
    mortgage_match = re.search(r'\$?(\d+(?:,\d{3})*(?:\.\d{2})?)\s*(?:k|thousand|grand)?\s*(?:mortgage|loan)', user_lower)
    if mortgage_match:
        num_str = mortgage_match.group(1).replace(',', '')
        if 'k' in user_lower or 'thousand' in user_lower:
            params["mortgage_amount"] = float(num_str) * 1000
        else:
            params["mortgage_amount"] = float(num_str)

    # Extract price if mentioned
    price_match = re.search(r'\$?(\d+(?:,\d{3})*(?:\.\d{2})?)\s*(?:k|thousand|grand|mill|million|m)?\s*(?:home|house|property|price)', user_lower)
    if price_match:
        num_str = price_match.group(1).replace(',', '')
        if 'mill' in user_lower or 'million' in user_lower or 'm' in user_lower:
            params["price"] = float(num_str) * 1000000
        elif 'k' in user_lower or 'thousand' in user_lower:
            params["price"] = float(num_str) * 1000
        else:
            params["price"] = float(num_str)

    return params


# ============================================================================
# BACKWARD COMPATIBILITY FUNCTIONS
# ============================================================================

def calculate_monthly_payment(principal: float, annual_rate: float, amortization_years: int) -> float:
    """Backward compatibility wrapper."""
    return WhatIfCalculator.calculate_monthly_payment(principal, annual_rate, amortization_years)


def calculate_rate_change_impact(
    mortgage_amount: float,
    current_rate: float,
    rate_change: float,
    amortization_years: int = 25
) -> Dict[str, any]:
    """Backward compatibility wrapper for rate change impact."""
    new_rate = current_rate + rate_change
    result = WhatIfCalculator.rate_change_impact(current_rate, new_rate, mortgage_amount, amortization_years)
    
    # Add backward compatibility fields
    result.update({
        'payment_change': result.get('monthly_change', 0),
        'payment_change_percent': result.get('change_percentage', 0),
        'per_100k_change': (result.get('monthly_change', 0) / mortgage_amount) * 100000 if mortgage_amount > 0 else 0,
        'annual_impact': result.get('annual_change', 0),
        'total_impact_25yr': result.get('annual_change', 0) * amortization_years
    })
    
    return result


def calculate_down_payment_impact(
    purchase_price: float,
    current_down_payment: float,
    new_down_payment: float
) -> Dict[str, any]:
    """Backward compatibility wrapper for down payment impact."""
    current_down_pct = (current_down_payment / purchase_price * 100) if purchase_price > 0 else 0
    new_down_pct = (new_down_payment / purchase_price * 100) if purchase_price > 0 else 0
    
    result = WhatIfCalculator.down_payment_analysis(purchase_price, current_down_pct, new_down_pct)
    
    return result


def calculate_amortization_impact(
    mortgage_amount: float,
    annual_rate: float,
    current_amortization: int,
    new_amortization: int
) -> Dict[str, any]:
    """Calculate impact of changing amortization period."""
    current_payment = WhatIfCalculator.calculate_monthly_payment(mortgage_amount, annual_rate, current_amortization)
    new_payment = WhatIfCalculator.calculate_monthly_payment(mortgage_amount, annual_rate, new_amortization)

    payment_change = new_payment - current_payment
    payment_change_percent = (payment_change / current_payment * 100) if current_payment > 0 else 0

    # Calculate total interest paid
    current_total_interest = (current_payment * 12 * current_amortization) - mortgage_amount
    new_total_interest = (new_payment * 12 * new_amortization) - mortgage_amount
    interest_difference = new_total_interest - current_total_interest

    return {
        'current_amortization': current_amortization,
        'new_amortization': new_amortization,
        'current_payment': current_payment,
        'new_payment': new_payment,
        'payment_change': payment_change,
        'payment_change_percent': payment_change_percent,
        'current_total_interest': current_total_interest,
        'new_total_interest': new_total_interest,
        'interest_difference': interest_difference,
        'saves_interest': interest_difference < 0
    }


def format_what_if_response(scenario_type: str, calculation: Dict[str, any]) -> str:
    """Backward compatibility wrapper for formatting responses."""
    if scenario_type == 'rate_increase' or scenario_type == 'rate_change':
        return WhatIfResponseGenerator.generate_rate_change_response(calculation)
    elif scenario_type == 'down_payment':
        return WhatIfResponseGenerator.generate_down_payment_response(calculation)
    elif scenario_type == 'amortization':
        # Format amortization response
        payment_change = calculation.get('payment_change', 0)
        payment_change_percent = calculation.get('payment_change_percent', 0)
        interest_difference = calculation.get('interest_difference', 0)
        saves_interest = calculation.get('saves_interest', False)

        direction = "lowers" if payment_change < 0 else "increases"

        response = f"""**⏱️ Amortization Impact:**

Changing from **{calculation.get('current_amortization', 0)} years** to **{calculation.get('new_amortization', 0)} years**:

• **Monthly payment {direction} by:** ${abs(payment_change):,.0f} ({abs(payment_change_percent):.1f}%)
"""

        if saves_interest:
            response += f"• **Interest savings:** ${abs(interest_difference):,.0f} over the term\n"
            response += "**✅ Shorter amortization = less interest paid!**"
        else:
            response += f"• **Additional interest:** ${abs(interest_difference):,.0f} over the term\n"
            response += "**⚠️ Longer amortization = more interest paid, but lower monthly payments**"

        return response

    return ""


def detect_what_if_scenario(user_message: str) -> Optional[Tuple[str, Dict[str, any]]]:
    """Backward compatibility wrapper - detects what-if scenarios."""
    params = parse_what_if_question(user_message)
    
    if params["type"] == "unknown":
        return None
    
    # Convert to old format
    if params["type"] == "rate_change":
        # Try to extract rate change amount
        numbers = params.get("numbers", [])
        rate_change = numbers[0] if numbers else 1.0
        
        # Determine direction
        user_lower = user_message.lower()
        if any(word in user_lower for word in ['increase', 'rise', 'up', 'go up']):
            rate_change = abs(rate_change)
        elif any(word in user_lower for word in ['decrease', 'drop', 'down', 'go down']):
            rate_change = -abs(rate_change)
        
        mortgage_amount = params.get("mortgage_amount", 400000)
        current_rate = 5.0  # Default
        
        return ('rate_change', {
            'rate_change': rate_change,
            'mortgage_amount': mortgage_amount,
            'current_rate': current_rate
        })
    
    elif params["type"] == "down_payment":
        numbers = params.get("numbers", [])
        down_percent = numbers[0] if numbers else 20.0
        
        purchase_price = params.get("price", 500000)
        current_down = purchase_price * 0.05  # Assume 5% current
        new_down = purchase_price * (down_percent / 100)
        
        return ('down_payment', {
            'purchase_price': purchase_price,
            'current_down_payment': current_down,
            'new_down_payment': new_down
        })
    
    elif params["type"] == "amortization":
        numbers = params.get("numbers", [])
        new_amortization = int(numbers[0]) if numbers else 30
        current_amortization = 25  # Default
        
        mortgage_amount = params.get("mortgage_amount", 400000)
        
        return ('amortization', {
            'mortgage_amount': mortgage_amount,
            'current_amortization': current_amortization,
            'new_amortization': new_amortization,
            'annual_rate': 5.0
        })
    
    return None
