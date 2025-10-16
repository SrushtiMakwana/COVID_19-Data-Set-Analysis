
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# -----------------------------
# Step 1: Load and prepare data
# -----------------------------
df = pd.read_csv("sample_covid_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Group by Date for line plot
daily = df.groupby("Date")[["Confirmed", "Recovered", "Deaths"]].sum()

# Latest data for bar and pie charts
latest_date = df["Date"].max()
latest = df[df["Date"] == latest_date]

# Top 10 countries by confirmed cases
top10 = latest.groupby("Country")["Confirmed"].sum().sort_values(ascending=False).head(10)

# Totals for pie chart
totals = latest[["Confirmed", "Recovered", "Deaths"]].sum()
active = totals["Confirmed"] - (totals["Recovered"] + totals["Deaths"])

# -----------------------------
# Step 2: Create combined plots
# -----------------------------
plt.figure(figsize=(18,6))  # 1 row, 3 columns

# --- Line Plot ---
plt.subplot(1, 3, 1)
plt.plot(daily.index, daily["Confirmed"], label="Confirmed", color="#239BA7", marker="o", linewidth=2)
plt.plot(daily.index, daily["Recovered"], label="Recovered", color="#84994F", marker="s", linewidth=2)
plt.plot(daily.index, daily["Deaths"], label="Deaths", color="#DC3C22", marker="^", linewidth=2)
plt.title("COVID-19 Cases Over Time")
plt.xlabel("Date")
plt.ylabel("Number of Cases")
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)

# --- Bar Plot ---
plt.subplot(1, 3, 2)
# Define a list of colors for the bars
bar_colors = ['#93DA97', '#a8ddb5', '#7bccc4', '#4eb3d3', '#2b8cbe']
top10.plot(kind="bar", color=bar_colors, edgecolor="black", ax=plt.gca())
plt.title("Top 5 Countries by Confirmed Cases")
plt.xlabel("Country")
plt.ylabel("Confirmed Cases")
plt.xticks(rotation=45)


# --- Pie Chart ---
plt.subplot(1, 3, 3)
sizes = [totals["Recovered"], totals["Deaths"], active]
labels = ["Recovered", "Deaths", "Active"]
colors = ["#F5D2D2", "#F8F7BA", "#BDE3C3"]
plt.pie(sizes, labels=labels, colors=colors, autopct="%1.1f%%", startangle=90, wedgeprops={"edgecolor": "black"})
plt.title("COVID-19 Outcome Distribution")

plt.tight_layout()  # Adjust spacing

plt.savefig("analysis.png", dpi=300, bbox_inches= 'tight')
plt.show()