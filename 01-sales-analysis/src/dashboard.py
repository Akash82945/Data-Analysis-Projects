"""Reproducible executive and analytical dashboards for the sales dataset."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter, MaxNLocator
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "Clean_sales.csv"
VISUALS = ROOT / "visuals"
BG, PANEL, EDGE = "#eaf0f8", "#ffffff", "#c9d4e5"
TEXT, MUTED, TEAL, BLUE, GOLD = "#1b2f4d", "#596d89", "#245fb4", "#8ea8d8", "#a85b12"
COLORS = [TEAL, BLUE, "#725eac", "#48a29a", "#ca9758"]
DASH_STYLE = {"font.family": "DejaVu Sans", "font.size": 10, "text.color": TEXT,
                     "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.facecolor": PANEL, "figure.facecolor": BG, "savefig.facecolor": BG}


def load_data(path=DATA):
    df = pd.read_csv(path)
    required = {"OrderID", "OrderDate", "CustomerID", "Category", "Quantity",
                "Final Amount", "Payment Mode", "Location"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df["OrderDate"] = pd.to_datetime(df["OrderDate"], errors="raise")
    df["Final Amount"] = pd.to_numeric(df["Final Amount"], errors="raise")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="raise")
    if df.empty:
        raise ValueError("No orders are available.")
    if df["OrderID"].duplicated().any():
        raise ValueError("Expected one row per order; duplicate OrderID found.")
    if not df["Final Amount"].notna().any():
        raise ValueError("No recorded revenue is available.")
    return df


def compute_metrics(df):
    priced = df.dropna(subset=["Final Amount"])
    return {
        "revenue": priced["Final Amount"].sum(),
        "orders": df["OrderID"].nunique(),
        "priced": priced["OrderID"].nunique(),
        "customers": df["CustomerID"].nunique(),
        "units": df["Quantity"].sum(),
        "aov": priced["Final Amount"].mean(),
        "category": priced.groupby("Category")["Final Amount"].sum().sort_values(ascending=False),
        "monthly": priced.groupby(priced["OrderDate"].dt.to_period("M"))["Final Amount"].sum().sort_index(),
        "locations": priced.groupby("Location")["Final Amount"].sum().sort_values(ascending=False),
        "customer": priced.groupby("CustomerID")["Final Amount"].sum().sort_values(ascending=False),
        "quantity": df.groupby("Category")["Quantity"].sum().sort_values(ascending=False),
        "payment": df.groupby("Payment Mode")["OrderID"].nunique().sort_values(ascending=False),
        "amounts": priced["Final Amount"],
        "start": df["OrderDate"].min(),
        "end": df["OrderDate"].max(),
    }


def money(v, decimal=0):
    return f"INR {v:,.{decimal}f}"


def k(v):
    return f"{v/1000:,.1f}k"


def box(fig, x, y, w, h, fill=PANEL, edge=EDGE):
    fig.add_artist(FancyBboxPatch((x, y), w, h, transform=fig.transFigure,
        boxstyle="round,pad=0.003,rounding_size=0.006", facecolor=fill,
        edgecolor=edge, linewidth=0.9, zorder=0))


def txt(fig, x, y, value, size=11, color=TEXT, weight="normal", **kwargs):
    return fig.text(x, y, value, fontsize=size, color=color,
                    fontweight=weight, va="center", **kwargs)


def header(fig, title, subtitle, m):
    fig.add_artist(FancyBboxPatch((.035, .935), .007, .035, transform=fig.transFigure,
                   boxstyle="round,pad=0,rounding_size=.003", facecolor=TEAL, edgecolor="none"))
    txt(fig, .052, .967, title, 23, weight="bold")
    txt(fig, .052, .925, subtitle, 10, MUTED)
    txt(fig, .965, .967, "SALES PERFORMANCE REPORT", 10, TEAL, "bold", ha="right")
    txt(fig, .965, .925, f"{m['start']:%d %b %Y} – {m['end']:%d %b %Y}", 10, MUTED, ha="right")


def cards(fig, values):
    x0, width, gap, y, h = .035, .222, .014, .77, .118
    for i, (name, value, note, accent) in enumerate(values):
        x = x0 + i * (width + gap)
        box(fig, x, y, width, h)
        txt(fig, x+.013, y+h-.025, name, 10, MUTED, "bold")
        txt(fig, x+.013, y+.058, value, 23, accent, "bold")
        txt(fig, x+.013, y+.019, note, 9, MUTED)


def panel(fig, x, y, w, h, title, unit, left=.08, right=.03, bottom=.04):
    box(fig, x, y, w, h)
    txt(fig, x+.015, y+h-.031, title, 12, TEXT, "bold")
    txt(fig, x+w-.015, y+h-.031, unit, 9, MUTED, ha="right")
    ax = fig.add_axes([x+left, y+bottom, w-left-right, h-bottom-.068], facecolor=PANEL)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0, labelsize=10, pad=6)
    return ax


def hbar(ax, series, mode="currency", color=TEAL):
    vals = series.to_numpy(dtype=float)
    y = np.arange(len(vals))
    ax.barh(y, vals, height=.58, color=[color] + [BLUE]*(len(vals)-1))
    ax.set_yticks(y, [str(v) for v in series.index])
    ax.invert_yaxis()
    ax.set_xticks([])
    maximum = max(float(vals.max()), 1)
    ax.set_xlim(0, maximum*1.28)
    for i, val in enumerate(vals):
        label = k(val) if mode == "currency" else (f"{val:.1f}%" if mode == "percent" else f"{val:,.0f}")
        ax.text(val+maximum*.033, i, label, va="center", fontsize=10, color=TEXT,
                fontweight="bold" if i == 0 else "normal")


def monthly_chart(ax, series):
    x = np.arange(len(series))
    values = series.to_numpy(dtype=float)
    ax.bar(x, values, color=[TEAL if v == max(values) else BLUE for v in values], width=.46)
    ax.set_xticks(x, [d.strftime("%b %Y") for d in series.index])
    ax.set_ylim(0, max(values)*1.29)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{y/1000:.0f}k"))
    ax.yaxis.set_major_locator(MaxNLocator(4))
    ax.grid(axis="y", color=EDGE, alpha=.7, linewidth=.8)
    ax.set_axisbelow(True)
    for i, val in enumerate(values):
        ax.text(i, val+max(values)*.045, k(val), ha="center", va="bottom",
                fontsize=11, color=TEXT, fontweight="bold")


def footer(fig, m):
    missing = m["orders"] - m["priced"]
    txt(fig, .035, .027, f"DATA QUALITY  •  {m['priced']}/{m['orders']} orders priced; {missing} missing amounts excluded from revenue and AOV.", 9, MUTED)
    txt(fig, .965, .027, "Practice dataset  |  Clean_sales.csv", 9, MUTED, ha="right")


def executive(df, m):
    fig = plt.figure(figsize=(16, 9.5))
    header(fig, "Sales performance overview", "Executive dashboard  /  Recorded sales across products, markets and customers", m)
    cards(fig, [
        ("RECORDED REVENUE", money(m["revenue"]), "Priced orders only", TEAL),
        ("TOTAL ORDERS", f"{m['orders']:,}", f"{m['priced']} with recorded amounts", TEXT),
        ("AVERAGE ORDER VALUE", money(m["aov"]), "Recorded revenue / priced orders", TEXT),
        ("CUSTOMERS", f"{m['customers']:,}", f"{m['units']:,} units across all orders", TEXT),
    ])
    x1, x2, w1, w2 = .035, .516, .466, .449
    ax = panel(fig, x1, .446, w1, .300, "Monthly revenue", "INR", left=.055)
    monthly_chart(ax, m["monthly"])
    ax = panel(fig, x2, .446, w2, .300, "Category performance", "INR", left=.100)
    hbar(ax, m["category"].head(6))
    ax = panel(fig, x1, .145, w1, .282, "Top customers", "INR", left=.078)
    hbar(ax, m["customer"].head(5))
    ax = panel(fig, x2, .145, w2, .282, "Revenue by location", "INR", left=.083)
    hbar(ax, m["locations"].head(6))
    top = m["category"].index[0]
    share = m["category"].iloc[0]/m["revenue"]*100 if m["revenue"] else 0
    location = m["locations"].index[0]
    box(fig, .035, .060, .93, .065, "#dce8f8", "#9eb8dc")
    txt(fig, .051, .092, "KEY FINDING", 10, TEAL, "bold")
    txt(fig, .165, .092, f"{top} contributes {share:.1f}% of recorded revenue; {location} leads location sales. Review demand and pricing before scaling.", 10, TEXT)
    footer(fig, m)
    return fig


def detailed(df, m):
    fig = plt.figure(figsize=(16, 9.5))
    header(fig, "Sales composition & order behavior", "Detailed dashboard  /  Category mix, volume, payment and recorded order values", m)
    coverage = m["priced"]/m["orders"]*100
    cards(fig, [
        ("UNITS SOLD", f"{m['units']:,}", "Quantity across all orders", TEAL),
        ("REVENUE COVERAGE", f"{coverage:.0f}%", f"{m['priced']} of {m['orders']} orders priced", TEXT),
        ("MISSING AMOUNTS", f"{m['orders']-m['priced']}", "Excluded from monetary metrics", GOLD),
        ("MEDIAN ORDER VALUE", money(m["amounts"].median()), "Priced orders only", TEXT),
    ])
    box(fig, .035, .446, .466, .300)
    txt(fig, .05, .715, "Revenue share by category", 12, TEXT, "bold")
    txt(fig, .486, .715, "% of recorded revenue", 9, MUTED, ha="right")
    share = (m["category"]/m["revenue"]*100) if m["revenue"] else m["category"]*0
    # Donut with a directly matched legend. A nonpositive or larger mix
    # falls back to bars, as shares with negative values are not pie-safe.
    if len(share) <= 5 and (share >= 0).all() and share.sum() > 0:
        ax = fig.add_axes([.061, .472, .195, .215], facecolor=PANEL)
        ax.pie(share.to_numpy(), colors=COLORS[:len(share)], startangle=90,
               counterclock=False, wedgeprops={"width": .28, "edgecolor": PANEL, "linewidth": 1.3})
        ax.text(0, .08, k(m["revenue"]), color=TEXT, fontsize=15, weight="bold", ha="center", va="center")
        ax.text(0, -.19, "INR recorded", color=MUTED, fontsize=8, ha="center", va="center")
        for i, (name, value) in enumerate(share.items()):
            yy = .663 - i*.038
            txt(fig, .267, yy, "●", 13, COLORS[i])
            txt(fig, .283, yy, str(name), 10, TEXT)
            txt(fig, .470, yy, f"{value:.1f}%", 10, TEXT, "bold", ha="right")
    else:
        ax = fig.add_axes([.132, .486, .337, .192], facecolor=PANEL)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.tick_params(length=0, labelsize=10, pad=6)
        hbar(ax, share.head(6), mode="percent")
    ax = panel(fig, .516, .446, .449, .300, "Quantity sold by category", "Units", left=.100)
    hbar(ax, m["quantity"].head(6), mode="count")
    ax = panel(fig, .035, .145, .466, .282, "Payment methods", "Order count", left=.065)
    hbar(ax, m["payment"], mode="count")
    ax = panel(fig, .516, .145, .449, .282, "Order value distribution", "INR · priced orders", left=.055, bottom=.045)
    ax.hist(m["amounts"], bins=8, color=BLUE, edgecolor=PANEL, rwidth=.92)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1000:.0f}k"))
    ax.yaxis.set_major_locator(MaxNLocator(integer=True, nbins=4))
    ax.grid(axis="y", color=EDGE, alpha=.7)
    ax.set_axisbelow(True)
    box(fig, .035, .060, .93, .065, "#dce8f8", "#9eb8dc")
    txt(fig, .051, .092, "QUALITY NOTE", 10, TEAL, "bold")
    txt(fig, .165, .092, "Volume and payment charts use all orders. Monetary charts use recorded amounts only; missing revenue is not treated as zero.", 10, TEXT)
    footer(fig, m)
    return fig


def save_dashboard(fig, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=120)
    plt.close(fig)
    # Pillow is a Matplotlib dependency; palette PNGs keep the repository previews compact.
    from PIL import Image
    with Image.open(path) as image:
        rgb = image.convert("RGB")
    rgb.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(path, optimize=True)


def render_dashboards(df=None, output_dir=VISUALS):
    df = load_data() if df is None else df
    m = compute_metrics(df)
    output_dir = Path(output_dir)
    with plt.rc_context():
        plt.rcdefaults()
        plt.rcParams.update(DASH_STYLE)
        save_dashboard(executive(df, m), output_dir / "DashBoard.png")
        save_dashboard(detailed(df, m), output_dir / "DashBoard_Charts.png")
    return m


if __name__ == "__main__":
    result = render_dashboards()
    print(f"Generated both dashboards | {money(result['revenue'], 2)} recorded revenue | {result['priced']}/{result['orders']} priced orders")

