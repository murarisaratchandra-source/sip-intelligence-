
import matplotlib.pyplot as plt

from src.sip_calculator import (
    calculate_sip,
    calculate_step_up_sip
)


def compare_sip_strategies(
    initial_sip,
    annual_return,
    years,
    annual_step_up
):

    months = years * 12
    monthly_rate = (1 + annual_return) ** (1 / 12) - 1

    fixed_balance = 0
    step_balance = 0

    fixed_invested = 0
    step_invested = 0

    fixed_values = []
    step_values = []

    for month in range(months):

        current_year = month // 12

        # Fixed SIP
        fixed_balance *= (1 + monthly_rate)
        fixed_balance += initial_sip
        fixed_invested += initial_sip

        # Step-Up SIP
        current_sip = (
            initial_sip * (1 + annual_step_up) ** current_year
        )

        step_balance *= (1 + monthly_rate)
        step_balance += current_sip
        step_invested += current_sip

        fixed_values.append(fixed_balance)
        step_values.append(step_balance)

    # Plot accumulated wealth
    plt.figure(figsize=(11, 6))

    plt.plot(
        fixed_values,
        label="Fixed SIP",
        linewidth=2
    )

    plt.plot(
        step_values,
        label="Step-Up SIP",
        linewidth=2
    )

    plt.title("Fixed SIP vs Step-Up SIP")
    plt.xlabel("Months")
    plt.ylabel("Portfolio Value (₹)")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.savefig("results/sip_comparison.png", dpi=300)
    plt.show()


if __name__ == "__main__":

    compare_sip_strategies(
        initial_sip=5000,
        annual_return=0.12,
        years=10,
        annual_step_up=0.10
    )
