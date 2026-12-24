# ECO346 Lab Exam | FA24-BED-101 | W1 and D2 | run from the repository root
import numpy as np, pandas as pd, geopandas as gpd, mapclassify, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.colors import Normalize

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
GRAY = "#bdbdbd"

# W1: 2018 solar share beside 2023, same palette and limits
world = gpd.read_file(BASE + "geo/world_ne110.gpkg")
solar = pd.read_csv(BASE + "external/owid_energy_solar.csv")
def clean(year):
    d = solar[(solar.year == year) & solar.solar_share_elec.notna()]
    return d[d.iso_code.notna() & ~d.iso_code.fillna("").str.startswith("OWID_")]
land = world[world.ADMIN != "Antarctica"].copy()
for y in (2018, 2023):
    land[f"s{y}"] = land.ISO_A3_EH.map(clean(y).set_index("iso_code").solar_share_elec)
norm = Normalize(0, land.s2023.max())
g = land.to_crs("EPSG:8857")
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
for ax, y in zip(axes, (2018, 2023)):
    g.plot(column=f"s{y}", ax=ax, cmap="YlOrRd", norm=norm, edgecolor="white", linewidth=.3,
           missing_kwds={"color": GRAY, "edgecolor": "white", "linewidth": .3})
    ax.set_title(f"Solar share of electricity, {y}\nSource: OWID energy data | Equal Earth projection", fontsize=11)
    ax.legend(handles=[Patch(color=GRAY, label="No data")], loc="lower left", frameon=False)
    ax.set_axis_off()
fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap="YlOrRd"), ax=axes, orientation="horizontal",
             shrink=.4, label="Solar share of electricity (%)")
fig.savefig("figures/w1_solar_2018_vs_2023.svg", bbox_inches="tight"); plt.close(fig)
both = land.dropna(subset=["s2018", "s2023"])
print("W1 n2018", land.s2018.notna().sum(), "KEN", land.loc[land.ISO_A3_EH == "KEN", ["s2018", "s2023"]].values,
      "max", land.s2018.max(), land.s2023.max(), "median", both.s2018.median(), both.s2023.median(),
      "n both", len(both), "rose", (both.s2023 > both.s2018).sum(), "fell", (both.s2023 < both.s2018).sum(),
      "under5", (land.s2018 < 5).sum(), (land.s2023 < 5).sum())

# D2: seven Fisher-Jenks classes beside five
m = gpd.read_file(BASE + "geo/pak_districts_pslm2019.gpkg").to_crs("EPSG:32642")
hh = pd.read_csv(BASE + "pslm_hh_subset.csv")
v = hh.dropna(subset=["fies_raw", "hhweight"]).copy()
v["fi"] = (v.fies_raw >= 4).astype(float)
share = pd.Series({k: 100 * np.average(x.fi, weights=x.hhweight) for k, x in v.groupby("dist_code")})
m["share"] = m.dist_code.map(share)
m["n"] = m.dist_code.map(hh.groupby("dist_code").size())
has = m.share.notna()
fig, axes = plt.subplots(1, 2, figsize=(17, 9))
for ax, k in zip(axes, (5, 7)):
    c = mapclassify.FisherJenks(m.share[has], k=k)
    col = plt.get_cmap("YlOrRd")(np.linspace(.08, .95, k))
    cls = pd.Series(c.yb, index=m.index[has])
    edges = [m.share.min()] + list(c.bins)
    m[~has].plot(ax=ax, color=GRAY, edgecolor="white", linewidth=.3)
    for i in range(k):
        m.loc[cls.index[cls == i]].plot(ax=ax, color=col[i], edgecolor="white", linewidth=.3)
    m[m.n < 50].plot(ax=ax, facecolor="none", edgecolor="black", hatch="////", linewidth=.8)
    h = [Patch(color=col[i], label=f"{i+1}: {edges[i]:.1f}-{edges[i+1]:.1f}%") for i in range(k)]
    h += [Patch(color=GRAY, label="not surveyed"),
          Patch(facecolor="white", edgecolor="black", hatch="////", label="fewer than 50 households")]
    ax.legend(handles=h, loc="lower right", fontsize=8, title="Food-insecure households (%)", frameon=False)
    ax.set_title(f"Food-insecure households, 2019-20: {k} Fisher-Jenks classes\nSource: PSLM 2019-20 | UTM zone 42N", fontsize=11)
    ax.set_axis_off()
    focus = cls[m.index[m.dist_code == 404][0]] + 1
    print("D2 k", k, "breaks", np.round(c.bins, 2), "counts", c.counts, "Dera Bugti", focus)
fig.savefig("figures/d2_fisherjenks_5_vs_7.svg", bbox_inches="tight"); plt.close(fig)
