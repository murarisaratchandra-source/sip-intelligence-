
import matplotlib.pyplot as plt
from src.mutual_fund_analysis import load_real_nav_data


def plot_nav_history(file_path):

    data = load_real_nav_data(file_path)

    plt.figure(figsize=(12, 6))

    plt.plot(
        data["Date"],
        data["NAV"],
        linewidth=2,
        label="Axis Aggressive Hybrid Fund"
    )

    plt.title("Historical NAV Performance")
    plt.xlabel("Date")
    plt.ylabel("NAV (₹)")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig("results/nav_history.png", dpi=300)

    plt.show()

def plot_cumulative_returns(file_path):

    from src.mutual_fund_analysis import calculate_daily_returns

    data = load_real_nav_data(file_path)

    data = calculate_daily_returns(data)

    data["Cumulative_Return"] = (
        (1 + data["Daily_Return"]).cumprod() - 1
    )

    plt.figure(figsize=(12, 6))

    plt.plot(
        data["Date"],
        data["Cumulative_Return"] * 100,
        linewidth=2,
        label="Cumulative Return"
    )

    plt.title("Axis Aggressive Hybrid Fund - Cumulative Returns")
    plt.xlabel("Date")
    plt.ylabel("Cumulative Return (%)")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig("results/cumulative_returns.png", dpi=300)

    plt.show()


def plot_drawdown(file_path):

    data = load_real_nav_data(file_path)

    running_peak = data["NAV"].cummax()

    data["Drawdown"] = (
        (data["NAV"] - running_peak) / running_peak
    )

    plt.figure(figsize=(12, 6))

    plt.plot(
        data["Date"],
        data["Drawdown"] * 100,
        label="Drawdown",
        linewidth=1.5
    )

    plt.title("Axis Aggressive Hybrid Fund - Drawdown")
    plt.xlabel("Date")
    plt.ylabel("Drawdown (%)")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig("results/drawdown.png", dpi=300)

    plt.show()


if __name__ == "__main__":

    plot_nav_history("data/real_nav.xlsx")
    plot_cumulative_returns("data/real_nav.xlsx")
    plot_drawdown("data/real_nav.xlsx")
