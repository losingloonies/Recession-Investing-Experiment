import pandas as pd
import matplotlib.pyplot as plt

# =========================
# LOAD DATA
# =========================
df = pd.read_csv(
    "US_unemployment_rate_with_Sahm_rule.csv",
    parse_dates=["date"]
)

# =========================
# PLOTTING
# =========================
plt.style.use("dark_background")
fig, ax = plt.subplots(figsize=(14, 6))

# Plot unemployment rate
ax.plot(
    df["date"],
    df["unemployment_rate"],
    label="Unemployment Rate (%)",
    linewidth=2
)

# Shade recession periods (Sahm Rule)
in_recession = False
start_date = None

for i, row in df.iterrows():
    if row["recession_sahm"] and not in_recession:
        start_date = row["date"]
        in_recession = True
    elif not row["recession_sahm"] and in_recession:
        ax.axvspan(start_date, row["date"], color="red", alpha=0.25)
        in_recession = False

# Close final recession block if still active
if in_recession:
    ax.axvspan(start_date, df["date"].iloc[-1], color="red", alpha=0.25)

# Labels & formatting
ax.set_title("U.S. Unemployment Rate with Sahm Rule Recession Periods")
ax.set_xlabel("Date")
ax.set_ylabel("Unemployment Rate (%)")
ax.legend()

plt.tight_layout()
plt.show()
