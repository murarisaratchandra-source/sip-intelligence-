
import pandas as pd
import numpy as np


def load_nav_data(file_path):

    data = pd.read_csv(file_path)

    data["Date"] = pd.to_datetime(data["Date"])

    data = data.sort_values("Date")

    data = data.reset_index(drop=True)

    return data


def calculate_daily_returns(data):

    data["Daily_Return"] = data["NAV"].pct_change()

    return data


def calculate_cumulative_returns(data):

    data["Cumulative_Return"] = (
        (1 + data["Daily_Return"]).cumprod() - 1
    )

    return data

def calculate_cagr(data):

    beginning_nav = data["NAV"].iloc[0]

    ending_nav = data["NAV"].iloc[-1]

    beginning_date = data["Date"].iloc[0]

    ending_date = data["Date"].iloc[-1]

    years = (ending_date - beginning_date).days / 365.25

    if years <= 0:
        raise ValueError("Time period must be greater than zero.")

    cagr = (ending_nav / beginning_nav) ** (1 / years) - 1

    return cagr

def calculate_volatility(data):

    daily_volatility = data["Daily_Return"].std(ddof=1)

    annualized_volatility = daily_volatility * np.sqrt(252)

    return annualized_volatility

def calculate_sharpe_ratio(data, risk_free_rate=0.06):

    average_daily_return = data["Daily_Return"].mean()

    annualized_return = average_daily_return * 252

    annualized_volatility = calculate_volatility(data)

    if annualized_volatility == 0:
        raise ValueError("Volatility is zero; Sharpe Ratio is undefined.")

    sharpe_ratio = (
        annualized_return - risk_free_rate
    ) / annualized_volatility

    return sharpe_ratio


def calculate_max_drawdown(data):

    running_peak = data["NAV"].cummax()

    drawdown = (data["NAV"] - running_peak) / running_peak

    maximum_drawdown = drawdown.min()

    return maximum_drawdown

def generate_performance_report(data):

    report = {
        "Beginning NAV": data["NAV"].iloc[0],
        "Ending NAV": data["NAV"].iloc[-1],
        "CAGR": calculate_cagr(data),
        "Annualized Volatility": calculate_volatility(data),
        "Sharpe Ratio": calculate_sharpe_ratio(data),
        "Maximum Drawdown": calculate_max_drawdown(data)
    }

    return report



def load_real_nav_data(file_path):

    data = pd.read_excel(
        file_path,
        sheet_name="Historical NAV Data",
        header=4
    )

    # Keep only the required columns
    data = data[["Date", "Net Asset Value"]]

    # Rename columns
    data = data.rename(columns={
        "Net Asset Value": "NAV"
    })

    # Convert data types
    data["Date"] = pd.to_datetime(data["Date"])
    data["NAV"] = pd.to_numeric(data["NAV"], errors="coerce")

    # Remove missing values
    data = data.dropna(subset=["Date", "NAV"])

    # Sort dates chronologically
    data = data.sort_values("Date")

    # Reset index
    data = data.reset_index(drop=True)

    return data







if __name__ == "__main__":

    data = load_real_nav_data("data/real_nav.xlsx")

    data = calculate_daily_returns(data)

    data = calculate_cumulative_returns(data)

    report = generate_performance_report(data)

    print("\nAXIS AGGRESSIVE HYBRID FUND")
    print("DIRECT PLAN - GROWTH")
    print("=" * 45)

    for metric, value in report.items():

        if metric in [
            "CAGR",
            "Annualized Volatility",
            "Maximum Drawdown"
        ]:
            print(f"{metric}: {value:.2%}")

        elif metric == "Sharpe Ratio":
            print(f"{metric}: {value:.4f}")

        else:
            print(f"{metric}: ₹{value:.2f}")

    print("\nDATA PERIOD")
    print("=" * 45)

    print("Start Date:", data["Date"].iloc[0].date())
    print("End Date:", data["Date"].iloc[-1].date())
    print("Observations:", len(data))
