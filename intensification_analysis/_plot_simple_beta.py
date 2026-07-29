import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

dat_path = Path("intensification_analysis") / "calculated_parameters" / "intensification_factors_simple.csv"
figs_path = Path(".." , "figs")
country_codes = pd.read_excel(Path(".", "mrio_pipeline", "input_data", "nocsDataExport_20251021-164754.xlsx"))

print(country_codes)
quit()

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
        "World",
        "United Kingdom",
        "Brazil",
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

fig, ax = plt.subplots(figsize=(10, 6))

for _ in [0, 1]:
    ax.axhline(y=_, color="k", linestyle="--", linewidth=0.5, alpha = 0.5)

labels = []
for i, (idx, row) in enumerate(dfx.iterrows()):

    item = row.Item
    beta_vals = row.beta
    beta_sem = row.beta_std_err

    # beta_years = [int(c.split("_")[-1]) for c in row.index if c.startswith("beta_")]

    label = f"{item} ({row.Area})"
    labels.append(label)

    ax.errorbar(
        x=i,
        y=beta_vals,
        yerr=beta_sem,
        fmt="o",
        alpha = 0.7
    )

ax.set_xticks(np.arange(len(labels)), labels = labels, rotation = 90, ha = "right")


ax.set_ylabel(f"Extensification parameter ($\\beta$)")
ax.legend()

fig.tight_layout()
plt.show()

fig.savefig(figs_path / f"intensification_factors_rolling_{"_".join(areas)}.png", dpi=300, bbox_inches="tight")