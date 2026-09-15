"""Explanatory figures for the NetworkModel_EU wiki (ServiceAccess branch).

Produces four PNGs. Toy data only where the caption says so; the travel-cost curves use the
exact functions from settings.jl. Every label is placed in an empty region by hand.
"""
import os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
    "figure.dpi": 150, "savefig.dpi": 150, "axes.grid": True, "grid.alpha": 0.25,
})
BLUE, GREY, AMBER, RED, GREEN = "#1f5fbf", "#6b6b6b", "#d98a00", "#c0392b", "#2e8b57"
NL = chr(10)  # newline for multi-line labels


def logistic(t, mid=25.0, scale=10.0):
    return 1.0 / (1.0 + np.exp(-(t - mid) / scale))


# ---------------------------------------------------------------------------
# 1. Travel-cost functions
# ---------------------------------------------------------------------------
t = np.linspace(0, 120, 601)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
fig.subplots_adjust(wspace=0.35)

ax1.plot(t, t, color=BLUE, lw=2, label="LINEAR   c(t) = t")
ax1.axhline(120, color=RED, ls=":", lw=1.2)
ax1.text(3, 123, "BIG = 120: the price of an unserved resident", color=RED, va="bottom", fontsize=9)
ax1.set_xlabel("road travel time t to the assigned pharmacy (minutes)")
ax1.set_ylabel("cost per resident c(t)  [person-minutes]")
ax1.set_title("LINEAR: every minute counts the same", fontsize=11)
ax1.set_xlim(0, 120); ax1.set_ylim(0, 135)
ax1.legend(loc="lower right", frameon=False)

ax2.plot(t, logistic(t), color=BLUE, lw=2, label="LOGISTIC (used): 1 / (1 + exp(-(t - 25) / 10))")
ax2.plot(t, logistic(t, 30, 15), color=GREY, lw=1.4, ls="--", label="superseded: midpoint 30, scale 15")
ax2.axhline(1.0, color=RED, ls=":", lw=1.2)
ax2.text(3, 1.03, "BIG = 1.0: saturation = price of an unserved resident", color=RED, va="bottom", fontsize=9)
for tt in (0, 15, 25, 45, 60):
    ax2.plot([tt], [logistic(tt)], "o", color=AMBER, ms=5, zorder=5)
ax2.axvline(25, color=AMBER, ls=":", lw=1)
ax2.text(23.5, 0.64, "midpoint" + NL + "25 min", color=AMBER, fontsize=8.5, ha="right", va="center")
vals = NL.join(f"c({tt:>2}) = {logistic(tt):.2f}" for tt in (0, 15, 25, 45, 60))
ax2.text(72, 0.42, "values (orange dots):" + NL + vals, color=AMBER, fontsize=8.5, family="monospace",
         va="center", bbox=dict(boxstyle="round", fc="white", ec=AMBER, alpha=0.9))
ax2.set_xlabel("road travel time t (minutes)")
ax2.set_ylabel("cost per resident c(t)  [0 … 1]")
ax2.set_title("LOGISTIC: flat below ~10 min, steep 15–40, saturated by ~45", fontsize=11)
ax2.set_xlim(0, 120); ax2.set_ylim(0, 1.15)
ax2.legend(loc="lower right", frameon=False, fontsize=8.5)
fig.suptitle("The two travel-cost functions swept in parallel  (settings.jl: c(t), big_cost())", y=0.99)
fig.savefig(os.path.join(OUT, "explainer_travel_cost_functions.png"), bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------------------
# 2. Lambda tangency on a toy frontier
# ---------------------------------------------------------------------------
n = np.arange(2, 15)                        # number of open facilities
T = 120.0 / n + 4.0                          # toy convex decreasing travel cost
dent_idx = list(n).index(11)                 # a concave dent at n = 11
T[dent_idx] = 0.5 * (T[dent_idx - 1] + T[dent_idx + 1]) + 1.8   # above the chord -> never a tangency

fig, ax = plt.subplots(figsize=(11.5, 7.2))
ax.plot(n, T, "o-", color=BLUE, lw=1.8, ms=5, label="frontier: least travel cost for each count (toy numbers)")

def support(lam, col, label_xy, txt, ha="left"):
    tot = T + lam * n
    k = int(np.argmin(tot))
    n0, T0 = n[k], T[k]
    xs = np.linspace(n0 - 3.0, n0 + 3.0, 10)
    ax.plot(xs, T0 - lam * (xs - n0), color=col, lw=1.5, alpha=0.9)
    ax.plot([n0], [T0], "o", color=col, ms=10, zorder=6)
    ax.annotate(txt, (n0, T0), xytext=label_xy, textcoords="data", fontsize=9, color=col, ha=ha,
                arrowprops=dict(arrowstyle="->", color=col, lw=0.9, shrinkB=6))

support(6.0, RED,   (6.6, 56), "large λ — a location is dear:" + NL + "the steep line touches the frontier" + NL + "at few, busy pharmacies")
support(0.8, GREEN, (11.6, 31), "small λ — a location is cheap:" + NL + "the flat line touches the frontier" + NL + "at many pharmacies")

# concave dent
ax.plot([n[dent_idx]], [T[dent_idx]], "s", color=GREY, ms=10, zorder=6)
ax.annotate("this point lies ABOVE the chord of its neighbours:" + NL +
            "no line of any slope touches it first, so no λ ever selects it" + NL +
            "(a fixed-count solve is needed there — cf. issue #54)",
            (n[dent_idx], T[dent_idx]), xytext=(9.6, 2.0), textcoords="data", fontsize=9, color=GREY,
            arrowprops=dict(arrowstyle="->", color=GREY, lw=0.9, shrinkB=6))

# baseline star, S1, S2 and the improvement rectangle
nb = 8
T_s1 = 120.0 / nb + 4.0
Tb = 1.5 * T_s1
n_s2 = 120.0 / (Tb - 4.0)                     # where the frontier crosses today's travel
ax.add_patch(plt.Rectangle((n_s2, T_s1), nb - n_s2, Tb - T_s1, color=BLUE, alpha=0.08, lw=0))
ax.plot([nb, nb], [T_s1, Tb], color="black", lw=0.9, ls="--")
ax.plot([n_s2, nb], [Tb, Tb], color="black", lw=0.9, ls="--")
ax.text(6.55, 26.6, "improvement rectangle", ha="center", va="center", fontsize=8.5, color=BLUE)
ax.plot([nb], [Tb], "*", color="black", ms=17, zorder=7)
ax.annotate("★ today's network: the same count as S1," + NL + "but more travel than the frontier allows", (nb, Tb),
            xytext=(9.3, 42), textcoords="data", fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.9, shrinkB=8))
ax.plot([nb], [T_s1], "D", color="black", ms=8, zorder=7)
ax.annotate("◆ S1: same count, least travel", (nb, T_s1), xytext=(3.2, 9.5), textcoords="data", fontsize=9,
            arrowprops=dict(arrowstyle="->", lw=0.9, shrinkB=6))
ax.plot([n_s2], [Tb], "s", color="black", ms=8, zorder=7)
ax.annotate("■ S2: same travel, fewest locations", (n_s2, Tb), xytext=(1.2, 19.0), textcoords="data", fontsize=9,
            arrowprops=dict(arrowstyle="->", lw=0.9, shrinkB=6))

ax.set_xlabel("number of open pharmacies (Σ y)")
ax.set_ylabel("total population travel cost (Σ pop · c(t))")
ax.set_title("One λ picks one point: the line of slope −λ that last touches the frontier")
ax.set_xlim(1, 15.5); ax.set_ylim(0, 72)
ax.legend(loc="upper right", frameon=False, fontsize=9)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "explainer_lambda_tangency.png"), bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------------------
# 3. Bounds along lambda
# ---------------------------------------------------------------------------
lam = np.logspace(-1.3, 1.3, 200)
nn = np.linspace(2, 14, 2000)
Tc = 120.0 / nn + 4.0
LB = np.array([np.min(Tc + l * nn) for l in lam])              # LP relaxation (continuous count)
gap = 0.02 + 0.10 * (np.log10(lam) - np.log10(lam.min())) / (np.log10(lam.max()) - np.log10(lam.min()))
UB = LB * (1.0 + gap)

fig, ax = plt.subplots(figsize=(8.6, 4.8))
ax.plot(lam, LB, color=GREY, ls="--", lw=1.8, label="LP relaxation — certified LOWER bound (travel_relax + λ · Σy)")
ax.plot(lam, UB, color=BLUE, lw=2, label="multistart rounding — feasible UPPER bound (travel_multi + λ · n_open)")
ax.fill_between(lam, LB, UB, color=BLUE, alpha=0.12, lw=0)
k = 130
ax.annotate("the integer optimum lies in the shaded band" + NL + "(the gap is on TOTAL cost, not on travel alone)",
            (lam[k], 0.5 * (LB[k] + UB[k])), xytext=(0.12, 62), textcoords="data", fontsize=8.5,
            arrowprops=dict(arrowstyle="->", color=GREY, lw=0.9))
ax.set_xscale("log")
ax.set_xlabel("λ — price of one location (log axis; in code w · FACILITY_MIN_COSTS)")
ax.set_ylabel("total cost = travel + λ · count   (toy units)")
ax.set_title("What the sweep certifies at every λ (toy numbers)")
ax.legend(loc="upper left", frameon=False, fontsize=8.5)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "explainer_bounds_and_rounding.png"), bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------------------
# 4. Soft coverage: per-client price incl. the unserved case
# ---------------------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
fig.subplots_adjust(wspace=0.35)
tt = np.linspace(0, 120, 400)
for ax, y, big, ylab, title in (
    (ax1, tt, 120.0, "cost per resident  [person-minutes]", "LINEAR: unserved = 120 person-minutes"),
    (ax2, logistic(tt), 1.0, "cost per resident  [0 … 1]", "LOGISTIC: unserved = 1.0 (the saturation value)"),
):
    ax.plot(tt, y, color=BLUE, lw=2, label="served: c(t) at the assigned pharmacy")
    ax.hlines(big, 120, 160, color=RED, lw=2.5, label="unserved (no open pharmacy in the choice set): BIG")
    ax.axvline(120, color=GREY, ls=":", lw=1)
    ax.text(122, 0.84 * big, "OD cut-off" + NL + "120 min", color=GREY, fontsize=8.5, ha="left", va="center")
    ax.set_xlim(0, 160); ax.set_ylim(0, 1.32 * big)
    ax.set_xlabel("road travel time (min)          |   no pharmacy reachable →")
    ax.set_ylabel(ylab); ax.set_title(title, fontsize=11)
    ax.legend(loc="upper left", frameon=False, fontsize=8.5)
ax1.annotate("the LP may leave a resident unserved" + NL +
             "when every way of serving it costs" + NL +
             "more than the BIG it saves; the baseline" + NL +
             "prices unreachable residents the same way",
             (140, 120), xytext=(44, 6), textcoords="data", fontsize=8.5, va="bottom",
             arrowprops=dict(arrowstyle="->", color=RED, lw=0.9))
fig.suptitle("Soft coverage: every resident is priced, served or not  (Σ_j x_ij ≤ 1; unserved at BIG)", y=0.99)
fig.savefig(os.path.join(OUT, "explainer_soft_coverage.png"), bbox_inches="tight")
plt.close(fig)

print("wrote 4 figures to", OUT)
