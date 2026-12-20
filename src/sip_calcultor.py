
def calculate_sip(monthly_investment, annual_return, years):

    # Step 1: Calculate monthly effective return
    monthly_rate = (1 + annual_return) ** (1 / 12) - 1

    # Step 2: Calculate total number of months
    total_months = years * 12

    # Step 3: Calculate future value
    if monthly_rate == 0:
        future_value = monthly_investment * total_months

    else:
        future_value = (
            monthly_investment
            * ((1 + monthly_rate) ** total_months - 1)
            / monthly_rate
        )

    # Step 4: Calculate total investment
    total_invested = monthly_investment * total_months

    # Step 5: Calculate estimated gains
    estimated_gains = future_value - total_invested

    return {
        "total_invested": total_invested,
        "future_value": future_value,
        "estimated_gains": estimated_gains
    }


if __name__ == "__main__":

    result = calculate_sip(
        monthly_investment=5000,
        annual_return=0.12,
        years=10
    )

    print("SIP Analysis")
    print("--------------------")

    for key, value in result.items():
        print(f"{key}: ₹{value:,.2f}")