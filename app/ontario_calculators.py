"""
Ontario-Specific Mortgage Calculators
Land Transfer Tax, Penalties, and Ontario-specific calculations
"""


def calculate_ontario_land_transfer_tax(purchase_price: float, in_toronto: bool = False, first_time_buyer: bool = False) -> dict:
    """
    Calculate Ontario Land Transfer Tax
    
    Args:
        purchase_price: Property purchase price
        in_toronto: Whether property is in Toronto (pays double LTT)
        first_time_buyer: Whether buyer qualifies for first-time rebate
        
    Returns:
        Dict with detailed LTT breakdown
    """
    # Calculate Ontario LTT
    if purchase_price <= 55000:
        ontario_ltt = purchase_price * 0.005
    elif purchase_price <= 250000:
        ontario_ltt = 275 + (purchase_price - 55000) * 0.01
    elif purchase_price <= 400000:
        ontario_ltt = 275 + 1950 + (purchase_price - 250000) * 0.015
    else:
        ontario_ltt = 275 + 1950 + 2250 + (purchase_price - 400000) * 0.02
    
    # Toronto LTT (same calculation)
    toronto_ltt = ontario_ltt if in_toronto else 0
    
    # Total LTT
    total_ltt = ontario_ltt + toronto_ltt
    
    # First-time buyer rebates
    ontario_rebate = 0
    toronto_rebate = 0
    
    if first_time_buyer:
        if purchase_price <= 368000:
            ontario_rebate = min(4000, ontario_ltt)
            if in_toronto:
                toronto_rebate = min(4475, toronto_ltt)
        else:
            rebate_factor = 368000 / purchase_price
            ontario_rebate = min(4000 * rebate_factor, ontario_ltt)
            if in_toronto:
                toronto_rebate = min(4475 * rebate_factor, toronto_ltt)
    
    net_ltt = total_ltt - ontario_rebate - toronto_rebate
    
    return {
        "purchase_price": purchase_price,
        "in_toronto": in_toronto,
        "first_time_buyer": first_time_buyer,
        "ontario_ltt": round(ontario_ltt, 2),
        "toronto_ltt": round(toronto_ltt, 2),
        "total_ltt": round(total_ltt, 2),
        "ontario_rebate": round(ontario_rebate, 2),
        "toronto_rebate": round(toronto_rebate, 2),
        "net_ltt": round(net_ltt, 2)
    }


def calculate_mortgage_penalty(
    mortgage_balance: float,
    interest_rate: float,
    remaining_months: int,
    posted_rate: float = None,
    mortgage_type: str = "fixed"
) -> dict:
    """
    Calculate mortgage prepayment penalty
    
    Args:
        mortgage_balance: Current mortgage balance
        interest_rate: Current mortgage interest rate (as decimal, e.g., 0.055 for 5.5%)
        remaining_months: Months remaining in mortgage term
        posted_rate: Lender's posted rate for remaining term (for IRD calculation)
        mortgage_type: "fixed" or "variable"
        
    Returns:
        Dict with penalty breakdown
    """
    # Three months interest
    three_months_interest = (mortgage_balance * interest_rate) / 12 * 3
    
    # Interest Rate Differential (if posted_rate provided and fixed mortgage)
    ird_penalty = None
    if mortgage_type == "fixed" and posted_rate is not None:
        rate_differential = interest_rate - posted_rate
        ird_penalty = rate_differential * mortgage_balance * (remaining_months / 12)
        
        # If IRD is negative, it's not used (lender uses 3 months interest instead)
        if ird_penalty < 0:
            ird_penalty = None
    
    # Penalty is the higher of IRD or 3 months interest
    if ird_penalty is not None and ird_penalty > three_months_interest:
        penalty = ird_penalty
        method = "IRD (Interest Rate Differential)"
    else:
        penalty = three_months_interest
        method = "3 Months Interest"
    
    return {
        "mortgage_balance": mortgage_balance,
        "interest_rate": interest_rate,
        "remaining_months": remaining_months,
        "three_months_interest": round(three_months_interest, 2),
        "ird_penalty": round(ird_penalty, 2) if ird_penalty is not None else None,
        "penalty_amount": round(penalty, 2),
        "calculation_method": method
    }


def calculate_cmhc_premium(loan_amount: float, down_payment_percent: float) -> dict:
    """
    Calculate CMHC insurance premium for Ontario
    
    Args:
        loan_amount: Mortgage loan amount
        down_payment_percent: Down payment as percentage (e.g., 10 for 10%)
        
    Returns:
        Dict with CMHC premium details
    """
    if down_payment_percent >= 20:
        premium_rate = 0
        premium = 0
        insurance_required = False
    elif down_payment_percent >= 15:
        premium_rate = 0.028
        premium = loan_amount * premium_rate
        insurance_required = True
    elif down_payment_percent >= 10:
        premium_rate = 0.031
        premium = loan_amount * premium_rate
        insurance_required = True
    else:
        premium_rate = 0.04
        premium = loan_amount * premium_rate
        insurance_required = True
    
    total_mortgage = loan_amount + premium
    
    return {
        "loan_amount": loan_amount,
        "down_payment_percent": down_payment_percent,
        "insurance_required": insurance_required,
        "premium_rate": premium_rate,
        "premium_amount": round(premium, 2),
        "total_mortgage": round(total_mortgage, 2)
    }


def calculate_ontario_affordability(
    annual_income: float,
    monthly_debts: float = 0,
    down_payment_percent: float = 10,
    interest_rate: float = 0.06,
    amortization_years: int = 25,
    property_tax_rate: float = 0.01,
    heating_cost: float = 100
) -> dict:
    """
    Calculate maximum affordable home price in Ontario
    
    Args:
        annual_income: Gross annual income
        monthly_debts: Other monthly debt payments
        down_payment_percent: Down payment percentage
        interest_rate: Mortgage interest rate (as decimal)
        amortization_years: Amortization period (25 or 30 years)
        property_tax_rate: Annual property tax rate (e.g., 0.01 for 1%)
        heating_cost: Monthly heating cost estimate
        
    Returns:
        Dict with affordability calculations
    """
    monthly_income = annual_income / 12
    
    # GDS and TDS limits
    max_gds = 0.39  # 39%
    max_tds = 0.44  # 44%
    
    # Calculate maximum housing costs
    max_housing_gds = monthly_income * max_gds
    max_total_debt_tds = monthly_income * max_tds
    max_housing_tds = max_total_debt_tds - monthly_debts
    
    
    # Use the lower of GDS or TDS limit
    max_housing_costs = min(max_housing_gds, max_housing_tds)
    
    # Estimate property value (iterative calculation)
    # Start with estimate
    estimated_value = annual_income * 4  # Rough estimate
    tolerance = 1000
    max_iterations = 20
    
    for _ in range(max_iterations):
        # Calculate components
        annual_tax = estimated_value * property_tax_rate
        monthly_tax = annual_tax / 12
        
        # Estimate heating (use provided or minimum)
        monthly_heating = max(heating_cost, 100)
        
        # Available for P&I
        available_pi = max_housing_costs - monthly_tax - monthly_heating
        
        # Calculate loan amount from monthly payment
        monthly_rate = interest_rate / 12
        num_payments = amortization_years * 12
        
        if monthly_rate > 0:
            loan_amount = available_pi * ((1 - (1 + monthly_rate) ** -num_payments) / monthly_rate)
        else:
            loan_amount = available_pi * num_payments
        
        # Calculate home price from loan amount
        down_payment_decimal = down_payment_percent / 100
        calculated_value = loan_amount / (1 - down_payment_decimal)
        
        # Check convergence
        if abs(calculated_value - estimated_value) < tolerance:
            break
        
        estimated_value = calculated_value
    
    # Final calculations
    final_loan = estimated_value * (1 - down_payment_decimal / 100)
    final_down = estimated_value * (down_payment_percent / 100)
    final_monthly_pi = available_pi
    final_monthly_tax = estimated_value * property_tax_rate / 12
    final_monthly_heating = monthly_heating
    final_monthly_piti = final_monthly_pi + final_monthly_tax + final_monthly_heating
    
    # Calculate GDS and TDS
    final_gds = (final_monthly_piti / monthly_income) * 100
    final_tds = ((final_monthly_piti + monthly_debts) / monthly_income) * 100
    
    return {
        "annual_income": annual_income,
        "monthly_income": round(monthly_income, 2),
        "monthly_debts": monthly_debts,
        "max_affordable_price": round(estimated_value, 2),
        "down_payment_amount": round(final_down, 2),
        "loan_amount": round(final_loan, 2),
        "monthly_payment_pi": round(final_monthly_pi, 2),
        "monthly_property_tax": round(final_monthly_tax, 2),
        "monthly_heating": round(final_monthly_heating, 2),
        "monthly_piti": round(final_monthly_piti, 2),
        "gds_ratio": round(final_gds, 2),
        "tds_ratio": round(final_tds, 2),
        "interest_rate": interest_rate,
        "amortization_years": amortization_years
    }

