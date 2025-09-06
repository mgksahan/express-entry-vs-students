
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

DATA = Path("data/processed/express_entry_rounds.csv")
FIG = Path("figures/crs_over_time.png")
FIG.parent.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["date"])
df = df.sort_values("date")

plt.figure()
for t, g in df.groupby("round_type"):
    plt.plot(g["date"], g["crs_min"], label=t, marker="o")
plt.title("Express Entry — Min CRS Over Time (Sample)")
plt.xlabel("Date")
plt.ylabel("Min CRS")
plt.legend()
plt.tight_layout()
plt.savefig(FIG, dpi=200)
print(f"Saved figure to {FIG}")
