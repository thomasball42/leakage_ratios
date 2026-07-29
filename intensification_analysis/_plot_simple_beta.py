import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

dat_path = Path("calculated_parameters") / "intensification_factors_rolling.csv"
figs_path = Path(".." , "figs")

df = pd.read_csv(dat_path)

all_items = df.Item.unique()
all_areas = df.Area.unique()

ifilt = [
        "rice", 
        "wheat", 
        "maize",
        "sorghum",
        "soybeans",
        "barley"
        ]
iexcl = [
        "buckwheat", "green corn"
         ]
afilt = [
        # "United Kingdom", "France", "Brazil", "China", "India", "United States"
        "World"
        ] 
aexcl = ["taiwan"]

def _filter_list(all_, filt_, excl_):
    if not filt_:
        return all_
    filt = [f.lower() for f in filt_]
    excl = [f.lower() for f in excl_]
    return [
        i for i in all_
        if any(f in i.lower() for f in filt)
        and not any(f in i.lower() for f in excl)
    ]

items = _filter_list(all_items, ifilt, iexcl)
areas = _filter_list(all_areas, afilt, aexcl)

print(items)
print(areas)

dfx = df[df.Item.isin(items) & df.Area.isin(areas)]

print(dfx)

quit()

fig, ax = plt.subplots(figsize=(10, 6))

for _ in [0, 1]:
    ax.axhline(y=_, color="k", linestyle="--", linewidth=0.5, alpha = 0.5)

for idx, row in dfx.iterrows():

    item = row.Item
    beta_vals = row[row.index.str.startswith("beta_")].values
    beta_years = [int(c.split("_")[-1]) for c in row.index if c.startswith("beta_")]

    label = f"{item} ({row.Area})"

    ax.plot(beta_years, beta_vals, label=label, alpha = 0.7)

ax.set_xlabel("Year")
ax.set_ylabel(f"Extensification parameter ($\\beta$)")
ax.legend()

plt.show()

fig.savefig(figs_path / f"intensification_factors_rolling_{"_".join(areas)}.png", dpi=300, bbox_inches="tight")