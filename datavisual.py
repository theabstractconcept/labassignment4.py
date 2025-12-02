import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("temperature.csv")


print("First 10 rows:")
print(df.head(10))




print("\nMissing values before cleaning:")
print(df.isnull().sum())


if "temperature" in df.columns:
    df["temperature"] = df["temperature"].fillna(df["temperature"].mean())



print("\nMissing values after cleaning:")
print(df.isnull().sum())


if "date" in df.columns:
    df["date"] = pd.to_datetime(df["date"])

plt.figure()
plt.plot(df["date"], df["temperature"])
plt.title("Temperature Variation Over Time")
plt.xlabel("Date")
plt.ylabel("Temperature")
plt.tight_layout()
plt.savefig("line_plot.png")
plt.close()

if "date" in df.columns:
    df["month"] = df["date"].dt.month
    grouped = df.groupby("month")["temperature"].mean()

    plt.figure()
    grouped.plot(kind="bar")
    plt.title("Average Temperature by Month")
    plt.xlabel("Month")
    plt.ylabel("Temperature")
    plt.tight_layout()
    plt.savefig("bar_chart.png")
    plt.close()

else:
    grouped = df.groupby("day")["temperature"].mean()

    plt.figure()
    grouped.plot(kind="bar")
    plt.title("Average Temperature by Day")
    plt.xlabel("Day")
    plt.ylabel("Temperature")
    plt.tight_layout()
    plt.savefig("bar_chart.png")
    plt.close()

print("\nPlots saved as line_plot.png and bar_chart.png")
