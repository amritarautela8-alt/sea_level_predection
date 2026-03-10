import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():

    # Import data
    df = pd.read_csv(r"C:\Users\hp\sea\epa-sea-level.csv")

    # Create scatter plot
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # First line of best fit (1880 → last year)
    res = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])

    x_pred = range(1880, 2051)
    y_pred = res.slope * x_pred + res.intercept

    plt.plot(x_pred, y_pred, "r")

    # Second line of best fit (2000 → last year)
    df_recent = df[df["Year"] >= 2000]

    res_recent = linregress(df_recent["Year"],
                            df_recent["CSIRO Adjusted Sea Level"])

    x_recent = range(2000, 2051)
    y_recent = res_recent.slope * x_recent + res_recent.intercept

    plt.plot(x_recent, y_recent, "green")

    # Labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    # Save image
    plt.savefig("sea_level_plot.png")

    return plt.gca()


# Run plot when file executed
if __name__ == "__main__":
    draw_plot()