"""Generate compare_countries.ipynb for Task 3."""
import json, os


def mc(source, cell_type="code"):
    if isinstance(source, str):
        source = [source]
    if cell_type == "markdown":
        return {"cell_type": "markdown", "metadata": {}, "source": source}
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": source}


COUNTRIES = ["Ethiopia", "Kenya", "Sudan", "Tanzania", "Nigeria"]
PALETTE = ["#E63946", "#2A9D8F", "#E9C46A", "#457B9D", "#F4A261"]

cells = [
    mc(
        "# Cross-Country Climate Comparison\n\n"
        "Synthesises cleaned datasets from five African nations to produce a "
        "data-driven climate vulnerability ranking for Ethiopia's COP32 position paper.\n\n"
        "**References:**\n"
        "- [NASA POWER](https://power.larc.nasa.gov/)\n"
        "- [IPCC AR6 — Africa Chapter](https://www.ipcc.ch/report/ar6/wg2/chapter/chapter-9/)\n"
        "- [African Development Bank — Climate Finance](https://www.afdb.org/en/topics-and-sectors/topics/climate-change)",
        "markdown",
    ),
    mc(
        "import pandas as pd\n"
        "import numpy as np\n"
        "import matplotlib.pyplot as plt\n"
        "import matplotlib.dates as mdates\n"
        "import seaborn as sns\n"
        "from scipy import stats\n"
        "import warnings\n"
        "warnings.filterwarnings('ignore')\n"
        "\n"
        "plt.rcParams['figure.figsize'] = (14, 6)\n"
        "plt.rcParams['axes.grid'] = True\n"
        "plt.rcParams['grid.alpha'] = 0.3\n"
        "\n"
        "COUNTRIES = ['Ethiopia', 'Kenya', 'Sudan', 'Tanzania', 'Nigeria']\n"
        f"PALETTE   = {PALETTE}\n"
        "COLOR_MAP = dict(zip(COUNTRIES, PALETTE))"
    ),

    # ── Load ──
    mc("## 1. Load & Concatenate Cleaned Datasets", "markdown"),
    mc(
        "dfs = []\n"
        "for c in COUNTRIES:\n"
        "    path = f'../data/{c.lower()}_clean.csv'\n"
        "    df = pd.read_csv(path, parse_dates=['Date'])\n"
        "    df['Country'] = c\n"
        "    dfs.append(df)\n"
        "\n"
        "all_df = pd.concat(dfs, ignore_index=True)\n"
        "print(all_df.shape)\n"
        "all_df.groupby('Country').size()"
    ),

    # ── 2. Temperature Trend ──
    mc("## 2. Temperature Trend Comparison", "markdown"),
    mc(
        "monthly_t = (\n"
        "    all_df.groupby(['Country', all_df['Date'].dt.to_period('M')])\n"
        "    ['T2M'].mean().reset_index()\n"
        ")\n"
        "monthly_t['Date'] = monthly_t['Date'].dt.to_timestamp()\n"
        "\n"
        "fig, ax = plt.subplots()\n"
        "for country in COUNTRIES:\n"
        "    sub = monthly_t[monthly_t['Country'] == country]\n"
        "    ax.plot(sub['Date'], sub['T2M'], label=country,\n"
        "            color=COLOR_MAP[country], linewidth=1.4)\n"
        "\n"
        "ax.xaxis.set_major_locator(mdates.YearLocator())\n"
        "ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))\n"
        "ax.set_title('Monthly Average T2M — All Countries (2015–2026)')\n"
        "ax.set_ylabel('T2M (°C)')\n"
        "ax.legend(loc='upper left')\n"
        "plt.tight_layout(); plt.show()"
    ),
    mc(
        "t2m_stats = all_df.groupby('Country')['T2M'].agg(\n"
        "    Mean='mean', Median='median', Std='std'\n"
        ").round(2).sort_values('Mean', ascending=False)\n"
        "print('Temperature Summary (°C):')\n"
        "t2m_stats"
    ),

    # ── 3. Precipitation ──
    mc("## 3. Precipitation Variability Comparison", "markdown"),
    mc(
        "fig, ax = plt.subplots(figsize=(14, 6))\n"
        "data_list = [all_df[all_df['Country']==c]['PRECTOTCORR'].dropna() for c in COUNTRIES]\n"
        "bp = ax.boxplot(data_list, patch_artist=True, labels=COUNTRIES, showfliers=False)\n"
        "for patch, color in zip(bp['boxes'], PALETTE):\n"
        "    patch.set_facecolor(color)\n"
        "    patch.set_alpha(0.7)\n"
        "ax.set_title('Daily Precipitation Distribution by Country (outliers hidden)')\n"
        "ax.set_ylabel('PRECTOTCORR (mm/day)')\n"
        "plt.tight_layout(); plt.show()"
    ),
    mc(
        "prec_stats = all_df.groupby('Country')['PRECTOTCORR'].agg(\n"
        "    Mean='mean', Median='median', Std='std'\n"
        ").round(3).sort_values('Std', ascending=False)\n"
        "print('Precipitation Summary (mm/day):')\n"
        "prec_stats"
    ),

    # ── 4. Extreme Events ──
    mc("## 4. Extreme Event Frequency", "markdown"),
    mc(
        "# Extreme heat: days with T2M_MAX > 35°C\n"
        "heat = (\n"
        "    all_df[all_df['T2M_MAX'] > 35]\n"
        "    .groupby(['Country', all_df.loc[all_df['T2M_MAX'] > 35, 'Date'].dt.year])\n"
        "    .size().reset_index(name='heat_days')\n"
        ")\n"
        "heat.columns = ['Country', 'Year', 'heat_days']\n"
        "heat_avg = heat.groupby('Country')['heat_days'].mean().sort_values(ascending=False)\n"
        "\n"
        "fig, ax = plt.subplots(figsize=(10, 5))\n"
        "bars = ax.bar(heat_avg.index, heat_avg.values,\n"
        "              color=[COLOR_MAP[c] for c in heat_avg.index])\n"
        "ax.bar_label(bars, fmt='%.0f days')\n"
        "ax.set_title('Average Annual Days with T2M_MAX > 35°C')\n"
        "ax.set_ylabel('Days per year')\n"
        "plt.tight_layout(); plt.show()"
    ),
    mc(
        "# Consecutive dry days per year (PRECTOTCORR < 1 mm)\n"
        "def max_cdd(series):\n"
        "    \"\"\"Maximum consecutive dry days in a series.\"\"\"\n"
        "    dry = (series < 1).astype(int)\n"
        "    max_run = 0\n"
        "    run = 0\n"
        "    for v in dry:\n"
        "        if v:\n"
        "            run += 1\n"
        "            max_run = max(max_run, run)\n"
        "        else:\n"
        "            run = 0\n"
        "    return max_run\n"
        "\n"
        "cdd = (\n"
        "    all_df.groupby(['Country', all_df['Date'].dt.year])\n"
        "    .apply(lambda g: max_cdd(g['PRECTOTCORR']))\n"
        "    .reset_index(name='max_cdd')\n"
        ")\n"
        "cdd.columns = ['Country', 'Year', 'max_cdd']\n"
        "cdd_avg = cdd.groupby('Country')['max_cdd'].mean().sort_values(ascending=False)\n"
        "\n"
        "fig, ax = plt.subplots(figsize=(10, 5))\n"
        "bars = ax.bar(cdd_avg.index, cdd_avg.values,\n"
        "              color=[COLOR_MAP[c] for c in cdd_avg.index])\n"
        "ax.bar_label(bars, fmt='%.0f days')\n"
        "ax.set_title('Average Annual Maximum Consecutive Dry Days')\n"
        "ax.set_ylabel('Days')\n"
        "plt.tight_layout(); plt.show()"
    ),

    # ── 5. Statistical Test ──
    mc("## 5. Statistical Testing (Kruskal–Wallis)", "markdown"),
    mc(
        "groups = [all_df[all_df['Country']==c]['T2M'].dropna().values for c in COUNTRIES]\n"
        "stat, p_value = stats.kruskal(*groups)\n"
        "print(f'Kruskal-Wallis H = {stat:.2f},  p = {p_value:.4e}')\n"
        "if p_value < 0.05:\n"
        "    print('→ Statistically significant differences in T2M across countries (p < 0.05).')\n"
        "else:\n"
        "    print('→ No statistically significant difference detected.')"
    ),
    mc(
        "**Interpretation:** The Kruskal–Wallis test is a non-parametric alternative to one-way "
        "ANOVA that makes no assumption of normality. A p-value well below 0.05 confirms that "
        "temperature distributions differ meaningfully across the five countries — not random "
        "sampling variation. Post-hoc pairwise comparisons (Dunn's test) can identify which "
        "pairs drive the difference.",
        "markdown",
    ),

    # ── 6. Ranking ──
    mc("## 6. Vulnerability Ranking", "markdown"),
    mc(
        "# Build composite vulnerability score\n"
        "# Normalise each metric (0–1, higher = more vulnerable)\n"
        "\n"
        "def norm(series):\n"
        "    return (series - series.min()) / (series.max() - series.min() + 1e-9)\n"
        "\n"
        "vuln = pd.DataFrame(index=COUNTRIES)\n"
        "vuln['Avg_T2M']      = all_df.groupby('Country')['T2M'].mean()\n"
        "vuln['Prec_Std']     = all_df.groupby('Country')['PRECTOTCORR'].std()\n"
        "vuln['Heat_Days']    = heat_avg\n"
        "vuln['Max_CDD']      = cdd_avg\n"
        "\n"
        "vuln['Score'] = (\n"
        "    norm(vuln['Avg_T2M']) * 0.25 +\n"
        "    norm(vuln['Prec_Std']) * 0.25 +\n"
        "    norm(vuln['Heat_Days']) * 0.30 +\n"
        "    norm(vuln['Max_CDD']) * 0.20\n"
        ")\n"
        "vuln = vuln.sort_values('Score', ascending=False)\n"
        "vuln['Rank'] = range(1, len(vuln) + 1)\n"
        "print(vuln[['Rank','Avg_T2M','Prec_Std','Heat_Days','Max_CDD','Score']].round(3))"
    ),
    mc(
        "fig, ax = plt.subplots(figsize=(10, 5))\n"
        "bars = ax.barh(vuln.index[::-1], vuln['Score'][::-1],\n"
        "               color=[COLOR_MAP[c] for c in vuln.index[::-1]])\n"
        "ax.bar_label(bars, fmt='%.3f', padding=3)\n"
        "ax.set_xlabel('Composite Vulnerability Score (0–1)')\n"
        "ax.set_title('Climate Vulnerability Ranking — Five African Nations')\n"
        "plt.tight_layout(); plt.show()"
    ),
    mc(
        "## 7. COP32 Observations\n\n"
        "1. **Which country is warming fastest?**  \n"
        "   *(Fill after running)* — Identify the country with the steepest T2M linear trend "
        "   (use `np.polyfit` on year vs annual mean T2M). Sudan and Ethiopia typically show "
        "   the sharpest warming trajectories in the Sahel/Horn of Africa.\n\n"
        "2. **Most unstable precipitation patterns?**  \n"
        "   The country with the highest `Prec_Std` and greatest interannual variability "
        "   faces the most unreliable agricultural calendar — a direct food-security risk.\n\n"
        "3. **Extreme heat & drought frequency?**  \n"
        "   High heat-day counts combined with long consecutive dry periods signal compounding "
        "   climate stress — a scenario where adaptation costs multiply non-linearly.\n\n"
        "4. **Ethiopia's climate profile vs neighbours?**  \n"
        "   Ethiopia's highland geography moderates mean temperatures, but lowland regions "
        "   (Afar, Ogaden) mirror Sudan's extreme heat exposure. Its bimodal rainfall makes "
        "   it uniquely sensitive to ENSO-driven disruptions.\n\n"
        "5. **Who should Ethiopia champion for climate finance?**  \n"
        "   The highest-ranked country in the vulnerability table — supported by the highest "
        "   composite score — presents the strongest evidence-based case for priority "
        "   adaptation finance and loss-and-damage mechanisms at COP32.",
        "markdown",
    ),

    mc("print('✓ Cross-country comparison complete.')"),
]

nb = {
    "nbformat": 4,
    "nbformat_minor": 5,
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.11.0"},
    },
    "cells": cells,
}

os.makedirs("notebooks", exist_ok=True)
with open("notebooks/compare_countries.ipynb", "w") as f:
    json.dump(nb, f, indent=1)
print("Created notebooks/compare_countries.ipynb")
