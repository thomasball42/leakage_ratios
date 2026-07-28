import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

dat_path = Path("calculated_parameters") / "intensification_factors.csv"

df = pd.read_csv(dat_path)

all_items = df.Item.unique()
all_areas = df.Area.unique()

ifilt = ["rice", "wheat", "maize"]
afilt = ["world"] 

items = [i for i in all_items if i.lower() in [f.lower() for f in ifilt] or any(f.lower() in i.lower() for f in ifilt)] if len(ifilt) > 0 else all_items
areas = [a for a in all_areas if a.lower() in [f.lower() for f in afilt] or any(f.lower() in a.lower() for f in afilt)] if len(afilt) > 0 else all_areas

print(items)
print(areas)

dfx = df[df.Item.isin(items) & df.Area.isin(areas)]

print(dfx)