
def calculate_sip(monthly_investment, annual_return, years):

    # Input validation
    if monthly_investment <= 0:
        raise ValueError("Investment must be positive")

    if annual_return <= -1:
        raise ValueError("Annual return must be greater than -100%")

    if years <= 0:
        raise ValueError("Investment duration must be positive")

    # Convert annual return into monthly return
    monthly_rate = (1 + annual_return) ** (1 / 12) - 1

    # Total number of instalments
    total_months = years * 12

    # Calculate future value
    if monthly_rate == 0:
        future_value = monthly_investment * total_months
    else:
        future_value = (
            monthly_investment
            * ((1 + monthly_rate) ** total_months - 1)
            / monthly_rate
        )

    # Calculate investment breakdown
    total_invested = monthly_investment * total_months
    estimated_gains = future_value - total_invested

    return {
        "total_invested": total_invested,
        "future_value": future_value,
        "estimated_gains": estimated_gains
    }


def calculate_required_sip(target_amount, annual_return, years):

    # Validate inputs
    if target_amount <= 0:
        raise ValueError("Target amount must be positive")

    if annual_return <= -1:
        raise ValueError("Annual return must be greater than -100%")

    if years <= 0:
        raise ValueError("Years must be positive")

    # Convert annual return into monthly return
    monthly_rate = (1 + annual_return) ** (1 / 12) - 1

    # Calculate total months
    total_months = years * 12

    # Calculate required monthly SIP
    if monthly_rate == 0:
        monthly_sip = target_amount / total_months

    else:
        monthly_sip = (
            target_amount * monthly_rate
            / ((1 + monthly_rate) ** total_months - 1)
        )

    return monthly_sip



def calculate_step_up_sip(
    initial_sip,
    annual_return,
    years,
    annual_step_up
):

    if initial_sip <= 0:
        raise ValueError("Initial SIP must be positive")

    if annual_return <= -1:
        raise ValueError("Invalid annual return")

    if annual_step_up <= -1:
        raise ValueError("Invalid step-up rate")

    if years <= 0:
        raise ValueError("Years must be positive")

    monthly_rate = (1 + annual_return) ** (1 / 12) - 1

    balance = 0
    total_invested = 0

    for month in range(years * 12):

        # Increase SIP at the beginning of each new year
        current_year = month // 12

        monthly_sip = (
            initial_sip * (1 + annual_step_up) ** current_year
        )

        # Existing investment earns one month's return
        balance = balance * (1 + monthly_rate)

        # New monthly contribution
        balance += monthly_sip

        total_invested += monthly_sip

    return {
        "total_invested": total_invested,
        "future_value": balance,
        "estimated_gains": balance - total_invested
    }

if __name__ == "__main__":

    # Fixed SIP
    fixed = calculate_sip(
        monthly_investment=5000,
        annual_return=0.12,
        years=10
    )

    # Step-Up SIP
    step_up = calculate_step_up_sip(
        initial_sip=5000,
        annual_return=0.12,
        years=10,
        annual_step_up=0.10
    )

    print("\nFIXED SIP VS STEP-UP SIP")
    print("------------------------------")

    print(f"Fixed SIP Value: ₹{fixed['future_value']:,.2f}")
    print(f"Step-Up SIP Value: ₹{step_up['future_value']:,.2f}")

    difference = step_up['future_value'] - fixed['future_value']

    additional_investment = (
        step_up['total_invested'] - fixed['total_invested']
    )

    print(f"Difference: ₹{difference:,.2f}")
    print(f"Additional Investment: ₹{additional_investment:,.2f}")
