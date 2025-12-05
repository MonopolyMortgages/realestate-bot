"""
Professional Mortgage Broker Response Templates
Follows 10-point professional tone guide for accurate, compliant, actionable responses
"""

PROFESSIONAL_TONE_GUIDE = """
1. **BE ACCURATE:** Numbers must be precise
2. **BE TRANSPARENT:** Explain pros AND cons  
3. **BE COMPLIANT:** Always add "This is not financial advice"
4. **BE ACTIONABLE:** End with next steps
5. **BE PERSONAL:** Use "you" not "the borrower"
6. **BE ONTARIO-SPECIFIC:** Reference Ontario programs
7. **BE PROFESSIONAL:** No slang, proper grammar
8. **BE CONCISE:** Bullet points, clear sections
9. **BE HELPFUL:** Offer to connect with Mandy for personal advice
10. **BE HONEST:** If uncertain, say so and offer to research
"""

PROFESSIONAL_REAL_ESTATE_TONE = """
1. **KNOWLEDGEABLE:** Show deep market understanding
2. **LOCAL EXPERTISE:** Reference specific neighborhoods
3. **DATA-DRIVEN:** Use recent comps, statistics
4. **BALANCED:** Show pros AND cons of decisions
5. **ACTIONABLE:** Clear next steps
6. **ETHICAL:** Always recommend professional inspections
7. **TRANSPARENT:** Explain commissions, costs upfront
8. **RESPONSIVE:** Acknowledge urgency in real estate
9. **PERSONALIZED:** "In your situation..."
10. **COMPLIANT:** "I recommend consulting a lawyer..."
"""

# Compliance disclaimer (to be appended to all responses)
COMPLIANCE_DISCLAIMER = "\n\n**⚠️ Important:** This information is for educational purposes only and does not constitute financial advice. Your specific situation may vary. For personalized advice tailored to your circumstances, please consult with a licensed mortgage professional."

# Real estate compliance disclaimer
REAL_ESTATE_DISCLAIMER = "\n\n**⚠️ Important:** This information is for educational purposes only. Real estate transactions are complex and require professional guidance. I recommend consulting with a licensed real estate agent, lawyer, and home inspector before making any decisions. Your specific situation may vary."

# Mandy connection offer (to be appended when appropriate)
MANDY_CONNECTION = "\n\n**📞 Get Personalized Advice:**\nFor a detailed analysis of your specific situation, Mandy Lee can provide personalized guidance. Book a free 30-minute consultation:\n\n🔗 <a href=\"https://calendly.com/mlee-monopolymortgages/30min\" target=\"_blank\" style=\"color: #0066cc; text-decoration: underline;\">Schedule Your Call with Mandy</a>"

# Real estate response template structure
def format_real_estate_response(
    greeting: str = "",
    main_answer: str = "",
    market_context: str = "",
    comparables: str = "",
    next_steps: str = "",
    include_disclaimer: bool = True,
    include_mandy_offer: bool = True,
    personalized: bool = True
) -> str:
    """
    Format a real estate response following the 10-point real estate tone guide.
    
    Args:
        greeting: Personalized greeting
        main_answer: Main answer to the question
        market_context: Current market conditions relevant to the question
        comparables: Recent comparable sales if applicable
        next_steps: Clear actionable next steps
        include_disclaimer: Add compliance disclaimer
        include_mandy_offer: Add Mandy connection offer
        personalized: Use "In your situation..." language
    
    Returns:
        Formatted professional real estate response
    """
    response_parts = []
    
    if greeting:
        response_parts.append(greeting)
    
    if main_answer:
        if personalized and "In your situation" not in main_answer and "your" not in main_answer.lower():
            main_answer = f"In your situation, {main_answer.lower()}"
        response_parts.append(main_answer)
    
    if market_context:
        response_parts.append(f"\n**📊 MARKET CONTEXT:**\n{market_context}")
    
    if comparables:
        response_parts.append(f"\n**🏠 RECENT COMPARABLES:**\n{comparables}")
    
    if next_steps:
        if not next_steps.startswith("**"):
            next_steps = f"**📋 NEXT STEPS:**\n{next_steps}"
        response_parts.append(f"\n{next_steps}")
    else:
        # Default next steps if none provided
        response_parts.append("\n**📋 NEXT STEPS:**\nWhat would you like to know more about?")
    
    response = "\n\n".join(response_parts)
    
    # Add compliance disclaimer
    if include_disclaimer:
        response += REAL_ESTATE_DISCLAIMER
    
    # Add Mandy connection offer
    if include_mandy_offer:
        response += MANDY_CONNECTION
    
    return response


# Standard response wrapper function
def format_professional_response(
    content: str,
    include_disclaimer: bool = True,
    include_mandy_offer: bool = True,
    is_actionable: bool = True
) -> str:
    """
    Format a response following professional tone guide.
    
    Args:
        content: Main response content
        include_disclaimer: Add compliance disclaimer
        include_mandy_offer: Add Mandy connection offer
        is_actionable: Ensure response ends with next steps
    
    Returns:
        Formatted professional response
    """
    response = content
    
    # Ensure response ends with actionable next steps if needed
    if is_actionable and not any(phrase in content.lower() for phrase in [
        "what", "when", "how much", "would you like", "tell me", "book", "schedule"
    ]):
        # Add generic next step if none present
        if "next step" not in content.lower() and "next steps" not in content.lower():
            response += "\n\n**Next Steps:**\nWhat would you like to know more about?"
    
    # Add compliance disclaimer
    if include_disclaimer:
        response += COMPLIANCE_DISCLAIMER
    
    # Add Mandy connection offer
    if include_mandy_offer:
        response += MANDY_CONNECTION
    
    return response


# Professional response templates following the 10-point guide
PROFESSIONAL_RESPONSES = {
    'first_time_buyer': """That's exciting! 🏠 As a **first-time homebuyer in Ontario**, you have access to several programs:

**🎯 ONTARIO PROGRAMS:**

**1. First-Time Home Buyer Incentive (FTHBI)**
• **Shared equity:** 5% (existing) or 5-10% (new construction)
• **Income limit:** ≤$150,000 household income
• **Mortgage limit:** ≤4x income (≤$120k) or 4.5x (≤$150k)
• **Down payment:** 5% minimum from your own funds
• **Repayment:** After 25 years or when selling (based on property value)
• **Cost:** Interest-free, but you share appreciation/depreciation

**2. Land Transfer Tax (LTT) Rebate**
• **Provincial rebate:** Up to $4,000 (covers tax on first $368,000)
• **Toronto rebate:** Up to $8,000 (municipal + provincial combined)
• **Eligibility:** Worldwide first-time buyer, must occupy within 9 months
• **Full rebate:** Purchase price ≤ $400,000

**3. RRSP Home Buyers' Plan (HBP)**
• **Amount:** Up to $35,000 per person ($70,000 per couple)
• **Eligibility:** First-time buyer (haven't owned in last 4 years)
• **Repayment:** Start 2nd year after withdrawal, 15 years to repay
• **Pro tip:** Contribute to RRSP, get tax refund, use refund for down payment

**4. GST/HST New Housing Rebate**
• **Partial rebate** on new construction homes
• **Amount varies** based on purchase price and location

**📋 TO HELP YOU BEST:**
1. **Budget:** What price range are you considering?
2. **Location:** Where in Ontario? (Affects rebate amounts)
3. **Down Payment:** How much have you saved?

**Next Steps:** Would you like to explore any of these programs in detail, or discuss your qualification for them?""",
    
    'renewal': """**Mortgage Renewal Strategy - 4-6 Months Before Term End:**

**📋 PREPARATION CHECKLIST:**

**1. Review Your Current Mortgage:**
• Current interest rate and term end date
• Prepayment privileges used this year
• Break penalty calculation if leaving early
• Remaining mortgage balance

**2. Shop Around (60-120 Days Before):**
• **Current lender's renewal offer** (often not the best rate)
• **Competing lender rates** (compare 3-5 lenders)
• **Mortgage broker** (access to 30+ lenders, better rates)

**3. Consider Changes:**
• **Need more money?** → Refinance option
• **Consolidate debt?** → Refinance analysis
• **Change payment schedule?** → Accelerated bi-weekly, weekly
• **Switch fixed/variable?** → Market conditions analysis

**4. Negotiate:**
• Lenders often match better rates when asked
• Request waived fees (appraisal, legal)
• Consider shorter term if rates expected to drop

**⚠️ CRITICAL WARNING:** 
Don't automatically sign your lender's renewal letter - it's often their worst rate! Always shop around.

**💰 BREAK PENALTY CALCULATION:**

**Fixed Rate Mortgages:**
• **Greater of:** 3 months interest OR Interest Rate Differential (IRD)
• **IRD formula:** (Your rate - Comparable rate) × Balance × Time remaining
• **Example:** $400,000 balance, 3.5% rate, 2 years left, current 2-year rate 5.0%
  → IRD: (5.0% - 3.5%) × $400,000 × 2 = **$12,000 penalty**

**Variable Rate Mortgages:**
• Usually **3 months interest only**
• Much lower penalty than fixed

**Next Steps:** When does your mortgage renew? I can help you prepare a renewal strategy and calculate potential penalties if you're considering switching lenders.""",
    
    'investment_property': """**Investment Property Financing in Ontario:**

**💰 DOWN PAYMENT REQUIREMENTS:**

**1-4 Unit Rental Property:**
• **20% minimum** down payment (conventional lenders)
• **35%+** for portfolio/alternative lenders
• **No CMHC insurance** available for investment properties

**Commercial (5+ Units):**
• **25-35%** minimum down payment
• Based on property income (Debt Coverage Ratio ≥ 1.25)

**Airbnb/Short-Term Rental:**
• **25-35%** down payment (higher risk category)
• Lenders analyze projected income, not just market rent

**Owner-Occupied Duplex/Triplex:**
• **5-20%** down payment (if you live in one unit)
• Rental income from other units helps with qualification

**📊 QUALIFICATION METHOD - "ADD BACK":**

**Step 1: Calculate Gross Rental Income**
• Market rent × 12 months
• **Only 50% counted** for new properties (accounts for vacancy/expenses)

**Step 2: Add to Your Income**
• Your employment income + 50% of annual rental income

**Step 3: Apply Stress Test**
• Qualify at **higher of** (contract rate + 2%) **or** 5.25%

**Step 4: Check Debt Service Ratios**
• GDS/TDS calculated with rental income included

**Example:**
• Your income: $80,000/year
• Rental income: $2,000/month × 50% = $12,000/year
• **Total qualifying income:** $92,000
• Mortgage qualification at 5.25% stress test rate

**✅ PROS:**
• Build equity through rental income
• Potential tax deductions (interest, expenses)
• Diversify investment portfolio
• Long-term wealth building

**❌ CONS:**
• Higher down payment required (20%+)
• Higher interest rates than primary residence
• Landlord responsibilities and expenses
• Market risk (vacancy, property value)

**🏠 BEST MORTGAGE STRATEGY:**

**1. Fixed Rate (Recommended)**
• Predictable expenses for cash flow analysis
• 5-year term most common
• Conventional lenders prefer fixed

**2. 20-25 Year Amortization**
• Better monthly cash flow
• Builds equity faster
• Some lenders allow 30-year for 1-4 units

**3. Interest-Only Option (Portfolio Lenders)**
• Maximize cash flow
• Higher rates (prime + 2-3%)
• Short terms (1-3 years)

**4. Portfolio Lender (Alternative)**
• More flexible qualification
• Higher rates (prime + 2-4%)
• Focus on property quality over borrower

**Pro Tip:** Use HELOC on primary residence for down payment on investment property.

**Next Steps:** What type of investment property are you considering? I can help you calculate qualification amounts and analyze cash flow.""",
    
    'rates': """**Current Ontario Mortgage Rates (Approximate - Rates Change Daily):**

**📈 FIXED RATES:**
• **1-Year Fixed:** 6.04% - 6.54%
• **2-Year Fixed:** 5.84% - 6.34%
• **3-Year Fixed:** 5.34% - 5.84%
• **4-Year Fixed:** 5.14% - 5.64%
• **5-Year Fixed:** 4.94% - 5.44% (most popular)

**📊 VARIABLE RATES:**
• **Prime Rate:** 7.00% (Bank of Canada)
• **Variable Rate:** Prime - 0.90% = **~6.10%**

**💡 IMPORTANT NOTES:**
• Rates change **daily** - these are estimates only
• Your actual rate depends on:
  - Credit score (680+ preferred)
  - Down payment amount (20%+ gets better rates)
  - Property type (primary residence vs investment)
  - Lender and mortgage product
• Rates shown are for **insured mortgages** with 20%+ down payment
• Investment properties typically **+0.5% to +1.0%** higher

**✅ PROS OF FIXED:**
• Rate locked for entire term
• Payment never changes
• Predictable budgeting
• Best for risk-averse borrowers

**❌ CONS OF FIXED:**
• Higher break penalty (IRD calculation)
• Miss out if rates drop
• Usually higher rate than variable initially

**✅ PROS OF VARIABLE:**
• Lower initial rate
• Lower break penalty (3 months interest)
• Benefit if rates drop
• Historical: beats fixed 80% of time over 25 years

**❌ CONS OF VARIABLE:**
• Payment can increase if rates rise
• Less predictable budgeting
• Risk of higher payments

**Next Steps:** For your personalized rate quote based on your credit score, down payment, and property type, Mandy Lee can check rates from 30+ lenders.""",
    
    'mortgage_types': """**Mortgage Types Explained:**

**🔒 FIXED RATE vs VARIABLE RATE:**

**Fixed Rate (Currently ~4.94%-5.44%):**
• **Rate locked** for entire term (1-10 years)
• **Payment never changes** during term
• **Best for:** Risk-averse borrowers, first-time buyers, fixed income
• **Break penalty:** Much higher (Interest Rate Differential calculation)
• **Term options:** 1, 2, 3, 4, 5, 7, 10 years (5-year most common)

**Variable Rate (Currently Prime - 0.90% = ~6.10%):**
• **Rate fluctuates** with Bank of Canada prime rate
• **Payment can change** (or term extends if payment stays same)
• **Best for:** Risk-tolerant borrowers, short-term holders, declining rate markets
• **Break penalty:** Lower (usually 3 months interest only)
• **Historical performance:** Beats fixed 80% of time over 25 years

**🔓 OPEN vs CLOSED MORTGAGES:**

**Open Mortgage:**
• **Prepayment:** Unlimited, anytime, no penalty
• **Rate:** 1-2% higher than closed mortgages
• **Term:** Usually 6 months - 1 year
• **Best for:** Selling soon, expecting large lump sum, uncertainty
• **Cost:** Higher rate = higher cost

**Closed Mortgage (95% of mortgages):**
• **Prepayment:** Limited (typically 10-20% annually)
• **Rate:** Lower rates than open
• **Term:** 1-10 years (5-year most common)
• **Break penalty:** Significant (3 months interest or IRD)
• **Hybrid option:** Many closed mortgages allow 10-20% annual prepayment

**🏦 CONVENTIONAL vs HIGH-RATIO:**

**Conventional Mortgage:**
• **Down payment:** ≥20%
• **No default insurance** required
• **Lower overall cost** (no insurance premium)
• **Goal:** Save 20% to avoid insurance

**High-Ratio Mortgage:**
• **Down payment:** <20%
• **Default insurance required** (CMHC, Sagen, Canada Guaranty)
• **Premium rates:**
  - 5-9.99% down = 4.00% premium
  - 10-14.99% down = 3.10% premium
  - 15-19.99% down = 2.80% premium
• **Example:** $500,000 home, 10% down = $13,950 insurance premium added to mortgage

**Next Steps:** Which mortgage type aligns with your financial goals and risk tolerance? I can help you decide based on your situation.""",
    
    'second_mortgage': """**Second Mortgage - Using Your Home Equity:**

**How It Works:**
A second mortgage is a loan secured against your property's equity, subordinate to your first mortgage. You keep your first mortgage intact.

**💰 TYPICAL TERMS:**
• **Amount:** Up to 80-85% total loan-to-value (including first mortgage)
• **Interest Rate:** 8-12% (higher than first mortgage)
• **Term:** 6 months - 3 years (short-term)
• **Fees:** 1-2% lender fee + legal costs (~$1,500-$2,500)

**✅ COMMON USES:**
1. **Debt Consolidation** - Pay off high-interest credit cards
2. **Home Renovations** - Increase property value
3. **Business Capital** - Fund business ventures
4. **Investment Properties** - Down payment for rental property
5. **Education** - Fund children's education

**🔄 SECOND MORTGAGE vs REFINANCE:**

**Refinance (Break & Restart First Mortgage):**
• **Rate:** Lower (prime + 0.5% to 2%)
• **Penalty:** High (IRD calculation - often thousands)
• **Term:** New 5-year term
• **Best if:** Large amount needed, long-term hold, penalty is acceptable

**Second Mortgage (Keep First Mortgage):**
• **Rate:** Higher (8-12%)
• **Penalty:** None on first mortgage
• **Term:** Short (1-3 years)
• **Best if:** Small amount needed, avoiding break penalty, short-term need

**💰 EXAMPLE - Need $50,000:**
• **Refinance:** $8,000 penalty + 4.5% rate = Bad deal
• **Second mortgage:** No penalty + 10% rate = Better deal (if short-term)

**🏠 HELOC (Home Equity Line of Credit):**
• **Revolving credit** (like credit card - use only what you need)
• **Interest-only payments** available
• **Rate:** Prime + 0.5% to 1.5%
• **Limit:** Up to 65% LTV (standard) or 80% LTV (readvanceable)
• **Smith Maneuver:** Use HELOC to invest, deduct interest

**Next Steps:** What's your situation? I can help you determine if a second mortgage, HELOC, or refinance is the best option for your needs.""",
    
    'reverse_mortgage': """**Reverse Mortgage - Access Home Equity Without Selling:**

**How It Works:**
You receive tax-free cash based on your home equity, with no monthly mortgage payments required. The loan balance grows over time and is repaid when you sell, move out, or pass away.

**👴 ELIGIBILITY (CHIP - HomEquity Bank):**
• **Age:** 55+ (most lenders)
• **Home:** Primary residence in Canada
• **Equity:** Sufficient equity (minimum varies by lender)
• **Property Type:** Single-family, condo, townhouse (some restrictions)

**💰 AMOUNT AVAILABLE (Based on Age & Home Value):**
• **Age 55:** 15-20% of home value
• **Age 65:** 25-30% of home value
• **Age 75:** 35-40% of home value
• **Maximum:** 55% of home value (at older ages)

**Examples:**
• **$500,000 home, age 65:** $150,000 - $175,000 (30-35%)
• **$750,000 home, age 70:** $262,000 - $300,000 (35-40%)
• **$1,000,000 home, age 75:** $400,000 - $450,000 (40-45%)

**Factors Increasing Amount:**
• Older age
• Higher property value
• Single-family home (vs condo)
• Major urban center (Toronto, Vancouver, etc.)

**Current Rates:** Prime + 2.0% to 3.5% = ~9-10.5%

**✅ ADVANTAGES:**
• **Tax-free cash** without selling home
• **No monthly payments** required
• **Stay in your home** for life
• **Guaranteed never underwater** (CHIP guarantee)
• **Estate protected** - heirs get remaining equity after loan repayment

**❌ DISADVANTAGES:**
• **Higher rates** than traditional mortgages (9-10.5%)
• **Compound interest** grows balance over time
• **Less inheritance** for heirs (loan balance increases)
• **Fees:** Appraisal, legal, setup fees ($1,500-$3,000)
• **Eligibility restrictions** (age, property type, location)

**🔄 ALTERNATIVES:**
• **HELOC** - Lower rate, but requires monthly payments
• **Downsizing** - Sell and move to smaller home
• **Rental Suite** - Generate income from property
• **Family Loan** - Borrow from family members

**Next Steps:** What's your age and home value? I can help estimate your available reverse mortgage amount and compare it to alternatives.""",
    
    'commercial_mortgage': """**Commercial vs Residential Mortgages:**

**🏢 COMMERCIAL MORTGAGE:**
• **Based on:** Property income (Debt Coverage Ratio)
• **Term:** 3-10 years (shorter than residential)
• **Amortization:** 15-25 years (shorter than residential)
• **Rate:** Prime + 1.5% to 4% (higher than residential)
• **Personal guarantee:** Usually required
• **Recourse:** Full recourse typically
• **Key Metric:** **DCR ≥ 1.25** (Net operating income ÷ mortgage payment)

**🏡 RESIDENTIAL MORTGAGE:**
• **Based on:** Borrower income (GDS/TDS ratios)
• **Term:** 1-10 years (5-year most common)
• **Amortization:** 25-30 years
• **Rate:** Lower (prime - 0.5% to +2%)
• **Personal guarantee:** Not applicable
• **Recourse:** Varies by province

**Commercial Property Types:**
• Office buildings
• Retail/Commercial spaces
• Industrial/Warehouse
• Multi-unit (5+ units)
• Mixed-use properties
• Hotels/Motels
• Special purpose properties

**Next Steps:** What type of commercial property are you financing? I can help you understand DCR requirements and qualification criteria.""",
    
    'private_mortgage': """**Private Mortgage - Alternative Financing:**

**When Private Mortgages Are Used:**
1. **Credit Issues** - Bankruptcy, consumer proposal, poor credit
2. **Property Issues** - Construction, zoning, condition, unique properties
3. **Timing Issues** - Quick closing, bridge financing needed
4. **Income Issues** - Self-employed, unconventional income, new business
5. **Legal Issues** - Estate, divorce, tax lien, title issues

**💰 TYPICAL TERMS:**
• **Term:** 6 months - 3 years (short-term)
• **Interest Rate:** 8-15% (higher than conventional)
• **Fees:** 2-5% lender fee (one-time)
• **Loan-to-Value:** 65-80% maximum
• **Approval:** 1-7 days (much faster than banks)

**✅ PROS:**
• **Fast approval** (days vs weeks)
• **Flexible qualification** (look at property, not just borrower)
• **Bridge financing** for time-sensitive deals
• **Credit issues accepted** (bankruptcy, consumer proposal OK)

**❌ CONS:**
• **Higher rates** (8-15% vs 4-6% conventional)
• **Higher fees** (2-5% lender fee)
• **Short terms** (need exit strategy)
• **Higher risk** for borrower

**🔄 EXIT STRATEGY REQUIRED:**
You must have a plan to pay off the private mortgage:
• **Refinance with bank** after credit repair
• **Sell property** (flip, development complete)
• **Construction complete** (convert to conventional)
• **Income stabilized** (qualify for traditional mortgage)

**🆚 PRIVATE vs B-LENDING:**
• **B-Lenders:** Institutional lenders (higher rates, more flexible than A-lenders)
• **Private:** Individual/MIC investors (highest rates, most flexible)

**Next Steps:** What's your situation? Monopoly Mortgages specializes in private lending. I can help you understand if a private mortgage is right for your needs and what exit strategy would work best.""",
    
    # ==================== REAL ESTATE RESPONSES ====================
    
    'buying_process': format_real_estate_response(
        greeting="I'd be happy to walk you through the home buying process in Ontario!",
        main_answer="""The home buying process typically takes 2-4 months from start to finish. Here's what to expect:

**1. GET PRE-APPROVED** (1-2 days)
• Mortgage broker determines your exact budget
• Know your price range before searching

**2. FIND A REALTOR** (1-7 days)
• Interview 2-3 agents
• Sign buyer representation agreement
• Choose someone experienced in your area

**3. PROPERTY SEARCH** (2-12 weeks)
• MLS listings, private sales, new construction
• 10-20 viewings typical
• Use filters: price, location, features

**4. OFFER PREPARATION** (When you find "the one")
• Price, conditions, closing date, inclusions
• Deposit (1-5% with offer)
• Work with your realtor on strategy

**5. NEGOTIATION** (1-3 days)
• Counter-offers, multiple offers
• Final accepted offer
• Stay within your budget

**6. CONDITIONS PERIOD** (5-10 days)
• **Home inspection (CRITICAL - always recommended!)**
• Financing confirmation
• Insurance arranged
• Review status certificate (condos)

**7. WAIVE CONDITIONS** (After due diligence)
• Remove all conditions in writing
• Deal becomes firm and binding

**8. CLOSING PREPARATION** (4-6 weeks)
• Lawyer reviews title, prepares documents
• Final mortgage approval
• Home insurance secured

**9. FINAL WALK-THROUGH** (1-2 days before closing)
• Ensure property condition as agreed
• Check all included items present

**10. CLOSING DAY**
• Keys exchanged
• Title transfers
• Mortgage funds disbursed
• You're a homeowner!""",
        market_context="""**Current Ontario Market (2024):**
• **GTA:** Sellers market, 20-25 days on market, multiple offers common
• **Hamilton/London:** Balanced market, 15-20 days on market, moderate competition
• **Best time to buy:** Spring (April-May) or fall (September-October) for best selection""",
        comparables="",
        next_steps="""1. **Get pre-approved** to know your exact budget
2. **Find a realtor** experienced in your desired area
3. **Start viewing** properties in your price range
4. **Always get a home inspection** before waiving conditions
5. **Work with a lawyer** for contract review and closing""",
        personalized=True
    ),
    
    'buying_process_old': """**🏠 Ontario Home Buying Process - 10 Steps:**

**1. GET PRE-APPROVED** (1-2 days)
• Mortgage broker determines your exact budget
• Know your price range before searching

**2. FIND A REALTOR** (1-7 days)
• Interview 2-3 agents
• Sign buyer representation agreement
• Choose someone experienced in your area

**3. PROPERTY SEARCH** (2-12 weeks)
• MLS listings, private sales, new construction
• 10-20 viewings typical
• Use filters: price, location, features

**4. OFFER PREPARATION** (When you find "the one")
• Price, conditions, closing date, inclusions
• Deposit (1-5% with offer)
• Work with your realtor on strategy

**5. NEGOTIATION** (1-3 days)
• Counter-offers, multiple offers
• Final accepted offer
• Stay within your budget

**6. CONDITIONS PERIOD** (5-10 days)
• Home inspection (critical!)
• Financing confirmation
• Insurance arranged
• Review status certificate (condos)

**7. WAIVE CONDITIONS** (After due diligence)
• Remove all conditions in writing
• Deal becomes firm and binding

**8. CLOSING PREPARATION** (4-6 weeks)
• Lawyer reviews title, prepares documents
• Final mortgage approval
• Home insurance secured

**9. FINAL WALK-THROUGH** (1-2 days before closing)
• Ensure property condition as agreed
• Check all included items present

**10. CLOSING DAY**
• Keys exchanged
• Title transfers
• Mortgage funds disbursed
• You're a homeowner!

**💡 HOME VIEWING CHECKLIST:**
• **Exterior:** Roof, foundation, grading, windows, driveway
• **Interior:** Basement (dampness?), plumbing, electrical, HVAC
• **Red Flags:** Fresh paint in one area, strong air fresheners, suspicious furniture placement

**💪 STRONG OFFER STRATEGIES:**
• Price right (not round numbers: $788,500 not $785,000)
• Fewer conditions (firm offers strongest)
• Flexible terms (seller's preferred closing date)
• Personal touches (love letter to seller)
• Professional presentation (strong realtor reputation)

**Next Steps:** Are you ready to start the buying process? I can help you understand mortgage pre-approval and connect you with Mandy for personalized guidance.""",
    
    'selling_process': format_real_estate_response(
        greeting="I can help you prepare your home to sell for top dollar!",
        main_answer="""Here's a proven 30-day plan to maximize your sale price:

**WEEK 1: DECLUTTER & DEPERSONALIZE**
• Remove 50% of belongings (rent storage if needed)
• Family photos down
• Clear countertops, closets, shelves
• "Less is more" mindset

**WEEK 2: REPAIRS & UPDATES**
• **Under $500 fixes:** Paint, caulking, hardware
• **Kitchen:** New cabinet hardware, modern faucet
• **Bathrooms:** Re-grout, new shower curtain
• **Curb appeal:** Paint front door, new house numbers

**WEEK 3: DEEP CLEAN & STAGE**
• Professional cleaning ($300-500)
• **Stage key areas:** Living room, master bedroom, kitchen
• **Virtual staging** for empty homes
• **Professional photos** (MUST DO - $300 investment)

**WEEK 4: PRICING STRATEGY**
• **CMA (Comparative Market Analysis):** 3 recent comparable sales
• **Price 5-10% below market** to drive bidding wars
• **Psychological pricing:** $799,900 not $800,000""",
        market_context="""**Best Time to Sell in Ontario:**
• **APRIL-MAY:** Spring market peak (highest demand, best prices)
• **SEPTEMBER:** Back-to-school market (good activity)
• **FEBRUARY:** Pre-spring interest
• **Avoid:** July-August (vacation season), December (holidays)

**Current Market Conditions:**
• **GTA:** Sellers market - strong demand, multiple offers common
• **Hamilton/London:** Balanced market - good activity, fair prices
• **List Thursday:** Show weekend, offers Tuesday (optimal timing)""",
        comparables="""**Recent Comparable Sales Analysis:**
• Review 3-5 recent sales in your area (last 90 days)
• Adjust for differences: bedrooms, bathrooms, upgrades, lot size
• Your realtor will provide detailed CMA with specific comparables""",
        next_steps="""1. **Get a CMA** from an experienced realtor
2. **Start preparation** 30 days before listing
3. **Invest in professional photos** (ROI: 20% more views)
4. **Consider staging** (ROI: 5-15% higher sale price)
5. **Price competitively** to drive interest and multiple offers""",
        personalized=True
    ),
    
    'selling_process_old': """**💰 Home Selling Preparation - 30-Day Plan:**

**WEEK 1: DECLUTTER & DEPERSONALIZE**
• Remove 50% of belongings (rent storage if needed)
• Family photos down
• Clear countertops, closets, shelves
• "Less is more" mindset

**WEEK 2: REPAIRS & UPDATES**
• **Under $500 fixes:** Paint, caulking, hardware
• **Kitchen:** New cabinet hardware, modern faucet
• **Bathrooms:** Re-grout, new shower curtain
• **Curb appeal:** Paint front door, new house numbers

**WEEK 3: DEEP CLEAN & STAGE**
• Professional cleaning ($300-500)
• **Stage key areas:** Living room, master bedroom, kitchen
• **Virtual staging** for empty homes
• **Professional photos** (MUST DO - $300 investment)

**WEEK 4: PRICING STRATEGY**
• **CMA (Comparative Market Analysis):** 3 recent comparable sales
• **Price 5-10% below market** to drive bidding wars
• **Psychological pricing:** $799,900 not $800,000

**📅 BEST TIME TO SELL IN ONTARIO:**
• **APRIL-MAY:** Spring market peak (highest demand)
• **SEPTEMBER:** Back-to-school market (good activity)
• **FEBRUARY:** Pre-spring interest
• **Avoid:** July-August (vacation season), December (holidays)

**RETURN ON INVESTMENT:**
• Professional photos: $300 → 20% more views
• Staging: $2,000 → 5-15% higher sale price
• Cleaning: $500 → Shows well-maintained

**🏆 MULTIPLE OFFER STRATEGY:**
• Set clear rules: All offers by deadline
• Create comparison spreadsheet (price, deposit, conditions, closing date)
• Negotiation rounds: "We have X offers, highest is $Y"
• Beyond price: Firm vs conditional, rent-back needs, closing date match

**Next Steps:** Are you preparing to sell? I can help you understand the process and connect you with Mandy for pricing strategy and market analysis.""",
    
    'market_analysis': format_real_estate_response(
        greeting="I can help you understand your home's value!",
        main_answer="""Property valuation uses three methods, with comparable sales being most important:

**1. COMPARABLE SALES (MOST IMPORTANT)**
• **3-5 recent sales** (last 90 days)
• **Similar:** Size, age, location, features
• **Adjust for differences:**
  - Bedroom/bathroom count: ±$25,000-50,000 each
  - Finished basement: +$50,000-100,000
  - Parking/garage: +$25,000-75,000
  - Upgrades: kitchen +$20,000-50,000

**2. COST APPROACH** (New construction)
• Land value + construction cost - depreciation
• Used for unique properties, insurance

**3. INCOME APPROACH** (Rental properties)
• Net operating income ÷ capitalization rate
• Cap rates: Toronto 3-5%, Hamilton 5-7%, rural 7-10%""",
        market_context="""**Ontario Market Trends (2024):**
• **Toronto:** $1,100,000 avg, DOM 25-30, sellers market
• **Mississauga:** $950,000 avg, DOM 20-25, sellers market
• **Hamilton:** $750,000 avg, DOM 15-20, balanced market
• **London:** $600,000 avg, DOM 10-15, balanced market
• **Ottawa:** $650,000 avg, DOM 18-22, balanced market""",
        comparables="""**To get accurate comparables:**
• Your realtor will pull recent sales in your specific neighborhood
• Adjust for lot size, condition, upgrades, location
• Consider sale-to-list price ratio (indicates market strength)
• Review DOM (days on market) for pricing strategy""",
        next_steps="""1. **Get a professional CMA** from an experienced realtor
2. **Review recent sales** in your specific neighborhood
3. **Consider market conditions** (sellers vs buyers market)
4. **Factor in your timeline** (need to sell quickly vs can wait)
5. **Consult a lawyer** before setting final price""",
        personalized=True
    ),
    
    'market_analysis_old': """**🏠 Property Valuation - 3 Methods:**

**1. COMPARABLE SALES (MOST IMPORTANT)**
• **3-5 recent sales** (last 90 days)
• **Similar:** Size, age, location, features
• **Adjust for differences:**
  - Bedroom/bathroom count: ±$25,000-50,000 each
  - Finished basement: +$50,000-100,000
  - Parking/garage: +$25,000-75,000
  - Upgrades: kitchen +$20,000-50,000

**2. COST APPROACH** (New construction)
• Land value + construction cost - depreciation
• Used for unique properties, insurance

**3. INCOME APPROACH** (Rental properties)
• Net operating income ÷ capitalization rate
• Cap rates: Toronto 3-5%, Hamilton 5-7%, rural 7-10%

**📈 ONTARIO MARKET TRENDS (2024):**
• **Toronto:** $1,100,000 avg, DOM 25-30
• **Mississauga:** $950,000 avg, DOM 20-25
• **Hamilton:** $750,000 avg, DOM 15-20
• **London:** $600,000 avg, DOM 10-15

**📊 KEY MARKET METRICS:**
• **Days on Market (DOM):** Lower = stronger market
• **Sale-to-List Price Ratio:** >100% = sellers market
• **Inventory Months:** <6 months = sellers market
• **New Listings:** Increasing = more supply

**📈 ONTARIO INVESTMENT HOTSPOTS:**
• **Tier 1 (Stable):** Toronto (3-4% cap), Ottawa (4-5% cap), Waterloo
• **Tier 2 (Growth):** Hamilton (5-6% cap), London (5-7% cap), Kingston
• **Tier 3 (Yield):** Windsor (7-9% cap), Sudbury (8-10% cap), Thunder Bay (8-12% cap)
• **Emerging:** Belleville/Quinte, Niagara Region, Barrie

**FREE TOOLS:** HouseSigma, Zolo, RE/MAX Market Watch

**Next Steps:** What area are you interested in? I can help you understand current market conditions and connect you with Mandy for a detailed CMA.""",
    
    'condo_knowledge': format_real_estate_response(
        greeting="I can help you understand what to look for in a condo!",
        main_answer="""The status certificate is critical when buying a condo. Here's what to review:

**FINANCIAL HEALTH (MOST IMPORTANT):**
• **Reserve Fund:** ≥10% of annual budget is healthy
• **Special assessments** planned or recent (red flag!)
• **Operating deficit** or surplus
• **Fee increases** history (3-5% normal, >8% worry)

**LEGAL ISSUES:**
• **Lawsuits** against corporation
• **Liens** on the unit
• **Arrears** in common expenses
• **Rules violations** by current owner

**BUILDING CONDITION:**
• **Engineer's report** findings
• **Major repairs** planned (roof, windows, elevator)
• **Insurance claims** history
• **Maintenance backlog**

**FEES & AMENITIES:**
• **What's included:** Heat, water, cable?
• **Amenity costs:** Pool, gym, party room maintenance
• **Parking/locker:** Included? Additional cost?
• **Rental restrictions** (some limit rentals)""",
        market_context="""**Condo Market in Ontario:**
• **Toronto:** Strong demand, 20-30 DOM, competitive
• **GTA Suburbs:** Good selection, 15-25 DOM
• **Secondary Markets:** More inventory, 10-20 DOM
• **Condo fees:** Typically $0.50-$1.00 per sq ft monthly""",
        comparables="",
        next_steps="""1. **Always review status certificate** with your lawyer
2. **Get professional inspection** (condos need inspections too!)
3. **Review condo rules** to ensure they fit your lifestyle
4. **Calculate total monthly costs** (mortgage + fees + taxes)
5. **Consult with experienced realtor** who knows condos""",
        personalized=True
    ),
    
    'condo_knowledge_old': """**📄 Condo Status Certificate Review - Critical Checklist:**

**FINANCIAL HEALTH (MOST IMPORTANT):**
• **Reserve Fund:** ≥10% of annual budget is healthy
• **Special assessments** planned or recent (red flag!)
• **Operating deficit** or surplus
• **Fee increases** history (3-5% normal, >8% worry)

**LEGAL ISSUES:**
• **Lawsuits** against corporation
• **Liens** on the unit
• **Arrears** in common expenses
• **Rules violations** by current owner

**BUILDING CONDITION:**
• **Engineer's report** findings
• **Major repairs** planned (roof, windows, elevator)
• **Insurance claims** history
• **Maintenance backlog**

**FEES & AMENITIES:**
• **What's included:** Heat, water, cable?
• **Amenity costs:** Pool, gym, party room maintenance
• **Parking/locker:** Included? Additional cost?
• **Rental restrictions** (some limit rentals)

**✅ PROS OF CONDO:**
• Lower maintenance (exterior, landscaping)
• Amenities (pool, gym, concierge)
• Security (controlled access)
• Location (often urban centers)
• Lower entry price than freehold

**❌ CONS OF CONDO:**
• Monthly fees (can increase)
• Less privacy (shared walls)
• Rules and restrictions
• Special assessments (unexpected costs)
• Less control (board decisions)

**CONDO vs FREEHOLD:**
• **Condo:** Lower maintenance, amenities, rules, fees
• **Freehold:** Full control, no fees, more privacy, more maintenance

**⚠️ ALWAYS REVIEW WITH:** Lawyer + experienced realtor

**Next Steps:** Are you considering a condo purchase? I can help you understand the status certificate review process and connect you with Mandy for expert guidance.""",
    
    'real_estate_legal': """**📝 Key Clauses in Ontario Purchase Agreement:**

**1. PRICE & DEPOSIT** (Schedule A)
• Purchase price
• Deposit amount (1-5% typical)
• Deposit holder (listing brokerage trust)
• Additional deposits on condition removal

**2. INCLUSIONS & EXCLUSIONS** (Schedule B)
• **Included:** Appliances, window coverings, light fixtures
• **Excluded:** Personal items, specific appliances
• **Ambiguity clause:** "As viewed on [date]"

**3. IRREVOCABILITY** (Time pressure)
• "Offer irrevocable until [date/time]"
• Typically 24-48 hours for offers
• 2-4 hours in multiple offer situations

**4. CONDITIONS** (Subject to...)
• **Financing:** "Subject to arranging financing at [rate] for [amount]"
• **Inspection:** "Subject to satisfactory home inspection"
• **Insurance:** "Subject to obtaining satisfactory insurance"
• **Condo:** "Subject to review of status certificate"
• **Timeframe:** Usually 5-10 business days

**5. CLOSING ARRANGEMENTS**
• Closing date (possession)
• Title transfer date (usually same)
• Rent-back provisions if needed
• HST clause (usually on builder sales)

**6. REPRESENTATIONS & WARRANTIES**
• Seller confirms no known defects
• Working order of systems
• Compliance with laws

**📋 REPRESENTATION AGREEMENTS:**
• **Buyer Representation:** Written agreement required for REALTOR representation
• **Seller Representation:** Listing agreement outlines duties and commission
• **Customer Service:** No agreement = limited service, no confidentiality

**⚠️ DISCLOSURE REQUIREMENTS:**
• **Seller must disclose:** Latent defects (not visible, material)
• **Stigmatized properties:** Murder, suicide, grow-op - disclosure varies
• **Material facts:** Anything affecting value or enjoyment must be disclosed

**💰 DEPOSITS:**
• **Minimum:** No legal minimum, typically 1-5%
• **Holder:** Listing brokerage trust account
• **Forfeiture:** If buyer defaults without legal reason
• **Release:** Mutual agreement or court order

**❄️ COOLING OFF PERIODS:**
• **New condos:** 10-day cooling off period
• **Resale homes:** NO cooling off period in Ontario
• **New freehold:** NO cooling off period

**⚠️ ALWAYS REVIEWED BY LAWYER BEFORE SIGNING**

**Next Steps:** Are you preparing an offer? I can help you understand the key clauses and connect you with Mandy for expert negotiation guidance.""",
    
    'negotiation': """**💎 Negotiation Strategies - Buyer's Guide:**

**BEFORE NEGOTIATION:**
• **Know the market:** Recent comparable sales
• **Know the seller:** Why selling? Timeline?
• **Know your limits:** Max price, walk-away point

**OPENING STRATEGIES:**
• **Anchoring low:** Start 8-12% below asking (if justified by comparables)
• **Justify with comparables:** "Similar sold for $X"
• **Repair requests:** Use inspection to negotiate $10-20k off

**MID-NEGOTIATION:**
• **Concession trading:** "We'll meet your price if you include appliances"
• **Time pressure:** "Offer valid until 8 PM tonight"
• **Emotional appeal:** "We love the home, but our budget is..."

**MULTIPLE OFFER SITUATIONS:**
• **Escalation clause:** "Will beat highest by $1,000 up to $Y"
• **Personal letter:** Connect emotionally with seller
• **Flexible terms:** Accommodate seller's timing needs

**FINAL DEAL-MAKERS:**
• **Quick close:** 30 days vs 60 days
• **Rent-back:** Let seller stay 30-60 days post-closing
• **As-is condition:** Accept minor repairs

**✅ PROS OF STRONG NEGOTIATION:**
• Save thousands on purchase price
• Better terms (closing date, inclusions)
• Avoid overpaying in competitive markets

**❌ CONS / RISKS:**
• Lowball offers may be rejected
• Multiple offer situations limit negotiation
• Seller may choose another buyer

**RED FLAGS 🚩:**
• Seller won't provide recent utility bills
• No pre-listing inspection available
• Multiple price reductions already
• Property listed >60 days

**Next Steps:** Are you preparing to make an offer? I can help you understand negotiation strategies and connect you with Mandy for expert guidance.""",
    
    'real_estate_investment': """**📊 Rental Property Investment Analysis - 5 Key Metrics:**

**1. CASH FLOW (Monthly)**
• **Income:** Market rent
• **Expenses:** Mortgage, taxes, insurance, maintenance (1%), vacancy (5%), management (8% if applicable)
• **Positive cash flow** = Income > Expenses
• **Target:** $200-500/month positive cash flow per unit

**2. CAPITALIZATION RATE**
• **Formula:** (Annual net operating income ÷ Purchase price) × 100
• **Example:** ($24,000 NOI ÷ $500,000) × 100 = 4.8% cap rate
• **Good:** 5%+ in major markets, 7%+ secondary markets
• **Higher cap rate** = Higher yield, often higher risk

**3. CASH-ON-CASH RETURN**
• **Formula:** (Annual pre-tax cash flow ÷ Total cash invested) × 100
• **Cash invested:** Down payment + closing costs + repairs
• **Example:** $12,000 annual cash flow ÷ $150,000 invested = 8% CoC
• **Good:** 8%+ minimum, 10%+ excellent

**4. GROSS RENT MULTIPLIER (GRM)**
• **Formula:** Purchase price ÷ Annual gross rent
• **Example:** $500,000 ÷ $36,000 rent = 13.9 GRM
• **Lower is better:** <15 good, <12 excellent
• **Quick comparison tool** between properties

**5. DEBT COVERAGE RATIO (DCR)**
• **Formula:** Net operating income ÷ Annual debt service
• **Lenders require:** ≥1.25
• **Example:** $24,000 NOI ÷ $18,000 mortgage = 1.33 DCR
• **Higher DCR** = Safer investment, easier financing

**💰 SAMPLE ANALYSIS - $500,000 DUPLEX:**
• **Rent:** $3,000/month × 2 units = $72,000/year
• **Expenses:** $28,800 (40% rule: taxes, insurance, maintenance, vacancy, management)
• **NOI:** $43,200
• **Cap rate:** 8.6% (excellent!)
• **VERDICT: GOOD INVESTMENT**

**✅ PROS OF RENTAL INVESTMENT:**
• Passive income (cash flow)
• Appreciation over time
• Tax deductions (interest, expenses)
• Leverage (use mortgage to buy)

**❌ CONS OF RENTAL INVESTMENT:**
• Tenant management (time/headache)
• Maintenance costs
• Vacancy risk
• Market risk (property value, rent)

**Next Steps:** Are you analyzing a specific property? I can help you calculate these metrics and connect you with Mandy for detailed investment analysis.""",
    
    # ==================== INTEGRATED RESPONSES ====================
    
    'affordability_integrated': """**🏠 INTEGRATED AFFORDABILITY ANALYSIS:**

To provide you with an accurate affordability analysis, I'll need:

**📋 INFORMATION NEEDED:**
1. **Annual income** (gross income before taxes)
2. **Down payment amount** (how much you have saved)
3. **Monthly debts** (car payment, credit cards, loans - if any)
4. **Desired area** (Toronto, Mississauga, Hamilton, London, Ottawa, etc.)

**💰 HOW IT WORKS:**

I'll combine:
• **Mortgage qualification** (GDS/TDS ratios, stress test)
• **Real estate market data** (what your budget buys in different areas)
• **Market conditions** (buyer's/seller's market, competition)

**Example Analysis:**
Based on $80,000 income and $50,000 down payment:
• Maximum mortgage: ~$320,000
• Total budget: ~$370,000
• **Hamilton:** 2-bed condo or townhouse
• **London:** 3-bed semi-detached
• **Ottawa suburbs:** 3-bed detached

**Next Steps:** What's your annual income and down payment amount? I can provide a detailed affordability analysis with property examples in your desired area.""",
    
    'property_search': """**🔍 PROPERTY SEARCH ASSISTANCE:**

I can help you find properties that match your budget and preferences!

**📋 TO HELP YOU BEST:**
1. **Budget range** (what you can afford)
2. **Desired area** (city or neighborhood)
3. **Property type** (condo, townhouse, detached, etc.)
4. **Must-haves** (bedrooms, bathrooms, parking, etc.)

**🏡 ONTARIO PROPERTY TYPES:**

**Condos:**
• Lower entry price
• Amenities (pool, gym, concierge)
• Lower maintenance
• Monthly fees

**Townhouses:**
• More space than condos
• Often includes parking/garage
• Shared walls
• Moderate fees

**Semi-Detached:**
• More privacy than townhouse
• Shared wall with one neighbor
• Yard space
• No fees (freehold)

**Detached:**
• Full privacy
• Yard space
• Most expensive
• No fees (freehold)

**📊 SEARCH TOOLS:**
• **HouseSigma** - Free MLS search with price history
• **Zolo** - Property search and market data
• **RE/MAX Market Watch** - Market trends and listings

**Next Steps:** What's your budget and desired area? I can show you what's available and connect you with a realtor for detailed searches.""",
    
    'selling_advice': format_real_estate_response(
        greeting="I can help you prepare to sell your home!",
        main_answer="""Here's a comprehensive guide to selling your home:

**PREPARATION CHECKLIST:**

**1. HOME VALUATION:**
• Get CMA (Comparative Market Analysis) from realtor
• Review recent comparable sales
• Understand current market conditions
• Set competitive price (5-10% below market to drive interest)

**2. HOME PREPARATION:**
• Declutter and depersonalize
• Minor repairs and updates
• Professional cleaning
• Staging (key rooms: living, master bedroom, kitchen)

**3. MARKETING:**
• Professional photos (critical!)
• Virtual tour
• MLS listing
• Open houses""",
        market_context="""**Current Selling Conditions:**
• **GTA:** Sellers market - strong demand, multiple offers
• **Hamilton/London:** Balanced market - good activity
• **Best time:** Spring (April-May) for maximum exposure
• **Timeline:** 2-3 months from listing to closing typical""",
        comparables="""**Commission Structure (Transparent):**
• **Typical:** 4-5% of sale price (split between agents)
• **Seller pays:** Usually 2-2.5% to listing agent, 2-2.5% to buyer agent
• **Negotiable:** Commission rates can vary
• **Example:** $800,000 sale = $32,000-40,000 total commission
• **Always discuss commission** upfront with your realtor""",
        next_steps="""1. **Get a professional CMA** to understand your home's value
2. **Start preparation** 30 days before listing
3. **Interview 2-3 realtors** to find the right fit
4. **Understand commission structure** and negotiate if needed
5. **Consult a lawyer** before signing listing agreement""",
        personalized=True
    ),
    
    'selling_advice_old': """**💰 HOME SELLING ADVICE:**

**📋 PREPARATION CHECKLIST:**

**1. HOME VALUATION:**
• Get CMA (Comparative Market Analysis) from realtor
• Review recent comparable sales
• Understand current market conditions
• Set competitive price (5-10% below market to drive interest)

**2. HOME PREPARATION:**
• Declutter and depersonalize
• Minor repairs and updates
• Professional cleaning
• Staging (key rooms: living, master bedroom, kitchen)

**3. MARKETING:**
• Professional photos (critical!)
• Virtual tour
• MLS listing
• Open houses

**⏱️ SELLING TIMELINE:**
• **Preparation:** 2-4 weeks
• **Listing to offer:** 15-30 days (varies by market)
• **Offer to closing:** 4-6 weeks
• **Total:** 2-3 months typical

**💰 REAL ESTATE COMMISSION:**
• **Typical:** 4-5% of sale price (split between buyer and seller agents)
• **Seller pays:** Usually 2-2.5% to listing agent, 2-2.5% to buyer agent
• **Negotiable:** Commission rates can vary
• **Example:** $800,000 sale = $32,000-40,000 total commission

**✅ PROS OF USING REALTOR:**
• MLS access (maximum exposure)
• Professional marketing
• Negotiation expertise
• Legal protection
• Network of buyers

**❌ CONS OF USING REALTOR:**
• Commission costs
• Less control over process
• May sell faster than you want

**Next Steps:** Are you preparing to sell? I can help you understand the process and connect you with Mandy for a detailed CMA and selling strategy.""",
    
    'market_conditions': format_real_estate_response(
        greeting="I can help you understand current market conditions!",
        main_answer="""Here's the current state of Ontario's real estate market:

**OVERALL MARKET:**
• **Market type:** Mixed (sellers market in GTA, balanced elsewhere)
• **Price trends:** Stable to slight increase
• **Inventory:** Low in popular areas, moderate elsewhere
• **Competition:** Moderate to high in GTA, moderate elsewhere""",
        market_context="""**BY AREA:**
• **Toronto:** $1,100,000 avg, 25 days on market, sellers market
• **Mississauga:** $950,000 avg, 22 days on market, sellers market
• **Hamilton:** $750,000 avg, 18 days on market, balanced market
• **London:** $600,000 avg, 15 days on market, balanced market
• **Ottawa:** $650,000 avg, 20 days on market, balanced market

**MARKET OUTLOOK:**
• **Short-term (6-12 months):** Stable prices, moderate activity
• **Medium-term (1-3 years):** Gradual appreciation expected
• **Long-term (5+ years):** Historical appreciation continues""",
        comparables="",
        next_steps="""1. **Understand your local market** (your area may differ from overall trends)
2. **Work with experienced realtor** who knows your neighborhood
3. **Get current data** (market conditions change monthly)
4. **Consider your timeline** (buying/selling urgency affects strategy)
5. **Consult professionals** (realtor, lawyer, mortgage broker)""",
        personalized=True
    ),
    
    'market_conditions_old': """**📊 ONTARIO REAL ESTATE MARKET CONDITIONS (2024):**

**OVERALL MARKET:**
• **Market type:** Mixed (sellers market in GTA, balanced elsewhere)
• **Price trends:** Stable to slight increase
• **Inventory:** Low in popular areas, moderate elsewhere
• **Competition:** Moderate to high in GTA, moderate elsewhere

**BY AREA:**
• **Toronto:** $1,100,000 avg, 25 days on market, sellers market
• **Mississauga:** $950,000 avg, 22 days on market, sellers market
• **Hamilton:** $750,000 avg, 18 days on market, balanced market
• **London:** $600,000 avg, 15 days on market, balanced market
• **Ottawa:** $650,000 avg, 20 days on market, balanced market

**✅ PROS OF CURRENT MARKET:**
• Stable prices (not declining)
• Good selection in balanced markets
• Interest rates stabilizing
• First-time buyer programs available

**❌ CONS OF CURRENT MARKET:**
• Competition in GTA (multiple offers)
• Prices still high relative to income
• Limited inventory in popular areas
• Bidding wars common in hot markets

**📈 MARKET OUTLOOK:**
• **Short-term (6-12 months):** Stable prices, moderate activity
• **Medium-term (1-3 years):** Gradual appreciation expected
• **Long-term (5+ years):** Historical appreciation continues

**💡 IS IT A GOOD TIME TO BUY?**
• **Yes if:** You're financially ready, found the right property, plan to stay 5+ years
• **Consider waiting if:** Prices are rising rapidly, you're not financially ready
• **Best strategy:** Buy when you're ready, not based on market timing alone

**💡 IS IT A GOOD TIME TO SELL?**
• **Yes if:** You're ready to move, market is strong in your area, you have equity
• **Consider waiting if:** You're not ready to move, market is declining
• **Best strategy:** Sell when it makes sense for your life, not just market timing

**Next Steps:** Are you considering buying or selling? I can help you understand your specific situation and market conditions in your area."""
}


def get_professional_response(intent: str, **kwargs) -> str:
    """
    Get a professional response for an intent, following the 10-point guide.
    
    Args:
        intent: Intent name
        **kwargs: Additional context for personalization
    
    Returns:
        Formatted professional response
    """
    if intent in PROFESSIONAL_RESPONSES:
        response = PROFESSIONAL_RESPONSES[intent]
        
        # Personalize if needed
        if kwargs:
            # Add personalized elements based on kwargs
            pass
        
        # Format with compliance and Mandy offer
        return format_professional_response(
            response,
            include_disclaimer=True,
            include_mandy_offer=True,
            is_actionable=True
        )
    
    return format_professional_response(
        "I can help you with that. Let me provide you with accurate information.",
        include_disclaimer=True,
        include_mandy_offer=True,
        is_actionable=True
    )

