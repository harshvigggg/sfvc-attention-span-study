"""
Impact of Short-Form Social Media Content on Attention Span Among University Students
======================================================================================
Analysis Script — reproduces all descriptive statistics, correlation matrices,
group comparisons, and figures reported in the paper.

Author : Harsh Vig
Course : COOP-2 (22CS421), Chitkara University
Date   : April 2026
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
import seaborn as sns
from scipy import stats
import os
import warnings
warnings.filterwarnings('ignore')

# ── configuration ──────────────────────────────────────────────────────────
FIGURES_DIR = os.path.join(os.path.dirname(__file__), 'figures')
os.makedirs(FIGURES_DIR, exist_ok=True)

# consistent look across all charts
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.titlesize': 13,
    'axes.labelsize': 11,
    'figure.dpi': 150,
})

COLORS = {
    'primary': '#2E75B6',
    'secondary': '#ED7D31',
    'accent': '#A5A5A5',
    'highlight': '#FFC000',
    'dark': '#333333',
}


# ── load data ──────────────────────────────────────────────────────────────
def load_data():
    """Load the survey dataset from the data/ folder."""
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'survey_responses.xlsx')
    df = pd.read_excel(data_path)
    print(f"Loaded {len(df)} responses with {len(df.columns)} variables.\n")
    return df


# ── 1. demographic profile ────────────────────────────────────────────────
def demographic_profile(df):
    print("=" * 65)
    print("SECTION A: DEMOGRAPHIC PROFILE")
    print("=" * 65)

    print(f"Sample size        : n = {len(df)}")
    print(f"Age range          : {df['Age'].min()}–{df['Age'].max()} years")
    print(f"Mean age           : {df['Age'].mean():.1f}")

    gender = df['Gender'].value_counts()
    for g in gender.index:
        pct = gender[g] / len(df) * 100
        print(f"  {g:18s}: n = {gender[g]}, {pct:.1f}%")

    print("\nAcademic year distribution:")
    for yr in df['Year'].value_counts().sort_index().index:
        n = (df['Year'] == yr).sum()
        print(f"  {yr:18s}: n = {n}, {n/len(df)*100:.1f}%")

    print("\nField of study:")
    for fld in df['Field'].value_counts().index:
        n = (df['Field'] == fld).sum()
        print(f"  {fld:18s}: n = {n}, {n/len(df)*100:.1f}%")
    print()


# ── 2. platform usage ─────────────────────────────────────────────────────
def platform_usage(df):
    print("=" * 65)
    print("SECTION B: PLATFORM USAGE PATTERNS")
    print("=" * 65)

    all_platforms = df['Q1_Platforms'].str.split('; ').explode()
    counts = all_platforms.value_counts()
    for p in counts.index:
        n = counts[p]
        print(f"  {p:22s}: {n:3d} respondents ({n/len(df)*100:.1f}%)")

    # Figure 1 — bar chart
    fig, ax = plt.subplots(figsize=(7, 4.5))
    platforms = ['YouTube Shorts', 'Instagram Reels', 'Snapchat']
    vals = [counts.get(p, 0) for p in platforms]
    bars = ax.bar(platforms, vals, color=[COLORS['primary'], COLORS['secondary'], COLORS['accent']])
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                str(v), ha='center', fontweight='bold')
    ax.set_ylabel('Number of Users')
    ax.set_title('Fig. 1. Platform Usage Distribution (n=64)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig1_platform_usage.png'))
    plt.close()
    print("  → Saved fig1_platform_usage.png\n")


# ── 3. daily usage duration ───────────────────────────────────────────────
def daily_usage(df):
    print("=" * 65)
    print("SECTION C: DAILY USAGE DURATION AND FREQUENCY")
    print("=" * 65)

    usage = df['Q2_DailyUsage(1-5)']
    print(f"Mean daily usage score : {usage.mean():.2f} (SD = {usage.std():.2f})")

    labels = {1: '<30 min', 2: '30-60 min', 3: '1-2 hours', 4: '2-3 hours', 5: '>3 hours'}
    for val in sorted(labels.keys()):
        n = (usage == val).sum()
        print(f"  {labels[val]:14s}: {n:3d} ({n/len(df)*100:.1f}%)")

    # Figure 2 — pie chart
    fig, ax = plt.subplots(figsize=(6, 5))
    sizes = [(usage == v).sum() for v in sorted(labels.keys())]
    pie_labels = [labels[v] for v in sorted(labels.keys())]
    pcts = [s/len(df)*100 for s in sizes]
    wedges, texts, autotexts = ax.pie(
        sizes, labels=pie_labels, autopct='%1.1f%%', startangle=140,
        colors=[COLORS['accent'], '#B4C7E7', COLORS['primary'], COLORS['secondary'], COLORS['highlight']]
    )
    ax.set_title('Fig. 2. Daily Short-Form Content Usage (n=64)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig2_daily_usage.png'))
    plt.close()

    # App opens frequency
    opens = df['Q4_AppOpens(1-4)']
    open_labels = {1: '1-3 times', 2: '4-6 times', 3: '7-10 times', 4: '>10 times'}
    print("\nApp opens per day:")
    for val in sorted(open_labels.keys()):
        n = (opens == val).sum()
        print(f"  {open_labels[val]:14s}: {n:3d} ({n/len(df)*100:.1f}%)")

    # Figure 7 — app opens bar chart
    fig, ax = plt.subplots(figsize=(7, 4.5))
    vals = [(opens == v).sum() for v in sorted(open_labels.keys())]
    bar_labels = [open_labels[v] for v in sorted(open_labels.keys())]
    bars = ax.bar(bar_labels, vals, color=COLORS['primary'])
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                str(v), ha='center', fontweight='bold')
    ax.set_xlabel('Daily App Opens')
    ax.set_ylabel('Number of Students')
    ax.set_title('Fig. 7. Daily App Opens Frequency (n=64)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig7_app_opens.png'))
    plt.close()

    # Time of day
    tod = df['Q3_TimeOfDay'].value_counts()
    print("\nPreferred time of day:")
    for t in tod.index:
        print(f"  {t:18s}: {tod[t]:3d} ({tod[t]/len(df)*100:.1f}%)")

    # Figure 5 — horizontal bar
    fig, ax = plt.subplots(figsize=(7, 4))
    order = ['Morning', 'During breaks', 'Continuously', 'Evening', 'Late night']
    vals = [tod.get(t, 0) for t in order]
    ax.barh(order, vals, color=COLORS['secondary'])
    for i, v in enumerate(vals):
        ax.text(v + 0.3, i, str(v), va='center')
    ax.set_xlabel('Number of Respondents')
    ax.set_title('Fig. 5. Preferred Time of Day for SFV Consumption')
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig5_time_of_day.png'))
    plt.close()
    print("  → Saved fig2, fig5, fig7\n")


# ── 4. attention span indicators (Table II) ───────────────────────────────
def attention_indicators(df):
    print("=" * 65)
    print("SECTION D: ATTENTION SPAN INDICATORS (TABLE II)")
    print("=" * 65)

    vars_map = {
        'Daily Usage (1-5)':           'Q2_DailyUsage(1-5)',
        'Focus Duration (1-5)':        'Q5_FocusDuration(1-5)',
        'Difficulty Concentrating':    'Q7_DiffConcentrate',
        'Attention Decreased':         'Q11_AttentionDecreased',
        'Negative Academic Impact':    'Q14_NegativeAcademic',
        'Harder Focus After Scrolling':'Q12_HarderFocusAfter',
        'Task Completion w/o Phone':   'Q17_CompletesSession(1-5)',
    }

    print(f"{'Variable':<32s} {'Mean':>6s} {'SD':>6s}  n")
    print("-" * 55)
    for label, col in vars_map.items():
        m = df[col].mean()
        s = df[col].std()
        print(f"  {label:<30s} {m:6.2f} {s:6.2f}  {len(df)}")

    # Attention decreased: % scoring 4 or 5
    high_att = ((df['Q11_AttentionDecreased'] >= 4).sum())
    print(f"\nAttention Decreased scoring 4-5: {high_att} ({high_att/len(df)*100:.1f}%)")

    # Figure 4 — self-reported attention indicators bar chart
    fig, ax = plt.subplots(figsize=(8, 5))
    indicator_labels = ['Difficulty\nConcentrating', 'Attention\nDecreased',
                        'Negative\nAcademic', 'Harder Focus\nAfter Scrolling']
    indicator_cols = ['Q7_DiffConcentrate', 'Q11_AttentionDecreased',
                      'Q14_NegativeAcademic', 'Q12_HarderFocusAfter']
    means = [df[c].mean() for c in indicator_cols]
    sds = [df[c].std() for c in indicator_cols]
    bars = ax.bar(indicator_labels, means, yerr=sds, capsize=5,
                  color=[COLORS['primary'], COLORS['secondary'], COLORS['accent'], COLORS['highlight']])
    ax.set_ylabel('Mean Score (1-5)')
    ax.set_ylim(0, 5)
    ax.set_title('Fig. 4. Self-Reported Attention Impact Indicators')
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig4_attention_indicators.png'))
    plt.close()
    print("  → Saved fig4_attention_indicators.png\n")


# ── 5. correlation analysis (Table III) ───────────────────────────────────
def correlation_analysis(df):
    print("=" * 65)
    print("SECTION E: PEARSON CORRELATION ANALYSIS (TABLE III)")
    print("=" * 65)

    usage = df['Q2_DailyUsage(1-5)']
    pairs = {
        'Usage vs. Focus Duration':    'Q5_FocusDuration(1-5)',
        'Usage vs. Difficulty Conc.':   'Q7_DiffConcentrate',
        'Usage vs. Attention Decr.':    'Q11_AttentionDecreased',
        'Usage vs. Neg. Academic':      'Q14_NegativeAcademic',
    }

    print(f"{'Variable Pair':<32s} {'r':>7s} {'p-value':>10s}")
    print("-" * 55)
    for label, col in pairs.items():
        r, p = stats.pearsonr(usage, df[col])
        print(f"  {label:<30s} {r:7.3f} {'< 0.001' if p < 0.001 else f'{p:.4f}':>10s}")

    # Figure 3 — scatter plot usage vs focus duration
    fig, ax = plt.subplots(figsize=(6, 5))
    x = usage + np.random.normal(0, 0.08, len(usage))  # slight jitter for visibility
    y = df['Q5_FocusDuration(1-5)'] + np.random.normal(0, 0.08, len(df))
    ax.scatter(x, y, alpha=0.5, color=COLORS['primary'], edgecolors='white', s=50)

    # regression line
    slope, intercept, r_val, _, _ = stats.linregress(usage, df['Q5_FocusDuration(1-5)'])
    x_line = np.linspace(usage.min(), usage.max(), 100)
    ax.plot(x_line, slope * x_line + intercept, 'r--', label=f'r = {r_val:.3f}')
    ax.legend(fontsize=11)
    ax.set_xlabel('Daily Usage Level (1-5)')
    ax.set_ylabel('Focus Duration Level (1-5)')
    ax.set_title('Fig. 3. Correlation: Usage vs. Focus Duration')
    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig3_correlation_scatter.png'))
    plt.close()
    print("  → Saved fig3_correlation_scatter.png\n")


# ── 6. low vs high usage groups (Table IV) ────────────────────────────────
def group_comparison(df):
    print("=" * 65)
    print("SECTION F: LOW vs HIGH USAGE GROUPS (TABLE IV)")
    print("=" * 65)

    low = df[df['Q2_DailyUsage(1-5)'] <= 2]
    high = df[df['Q2_DailyUsage(1-5)'] >= 4]
    print(f"Low-use group  (≤2): n = {len(low)}")
    print(f"High-use group (≥4): n = {len(high)}")

    compare_vars = {
        'Focus Duration':       'Q5_FocusDuration(1-5)',
        'Attention Decreased':  'Q11_AttentionDecreased',
        'Difficulty Conc.':     'Q7_DiffConcentrate',
        'Neg. Academic Impact': 'Q14_NegativeAcademic',
    }

    print(f"\n{'Variable':<24s} {'Low (M)':>8s} {'High (M)':>9s}")
    print("-" * 45)
    for label, col in compare_vars.items():
        lm = low[col].mean()
        hm = high[col].mean()
        print(f"  {label:<22s} {lm:8.2f} {hm:9.2f}")
    print()


# ── 7. gender-based analysis ──────────────────────────────────────────────
def gender_analysis(df):
    print("=" * 65)
    print("SECTION G: GENDER-BASED ANALYSIS")
    print("=" * 65)

    males = df[df['Gender'] == 'Male']
    females = df[df['Gender'] == 'Female']
    print(f"Males: n = {len(males)}, Females: n = {len(females)}")

    compare_cols = {
        'Daily Usage':              'Q2_DailyUsage(1-5)',
        'Focus Duration':           'Q5_FocusDuration(1-5)',
        'Difficulty Concentrating': 'Q7_DiffConcentrate',
        'Attention Decreased':      'Q11_AttentionDecreased',
    }

    print(f"\n{'Variable':<28s} {'Male (M)':>9s} {'Female (M)':>11s}")
    print("-" * 52)
    for label, col in compare_cols.items():
        mm = males[col].mean()
        fm = females[col].mean()
        print(f"  {label:<26s} {mm:9.2f} {fm:11.2f}")

    # Figure 6 — grouped bar chart
    fig, ax = plt.subplots(figsize=(8, 5))
    labels_short = ['Daily\nUsage', 'Focus\nDuration', 'Difficulty\nConc.', 'Attention\nDecreased']
    cols = list(compare_cols.values())
    x = np.arange(len(labels_short))
    w = 0.35
    male_vals = [males[c].mean() for c in cols]
    female_vals = [females[c].mean() for c in cols]
    ax.bar(x - w/2, male_vals, w, label='Male', color=COLORS['primary'])
    ax.bar(x + w/2, female_vals, w, label='Female', color=COLORS['secondary'])
    ax.set_xticks(x)
    ax.set_xticklabels(labels_short)
    ax.set_ylabel('Mean Score (1-5)')
    ax.set_ylim(0, 5)
    ax.legend()
    ax.set_title('Fig. 6. Gender Comparison of Key Variables')
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig6_gender_comparison.png'))
    plt.close()
    print("  → Saved fig6_gender_comparison.png\n")


# ── 8. behavioral indicators (Table V) ────────────────────────────────────
def behavioral_indicators(df):
    print("=" * 65)
    print("SECTION H: BEHAVIORAL INDICATORS (TABLE V)")
    print("=" * 65)

    mt = df['Q16_MultitaskFreq'].value_counts()
    print("Multitasking frequency:")
    for cat in ['Always', 'Often', 'Sometimes', 'Rarely', 'Never']:
        n = mt.get(cat, 0)
        print(f"  {cat:14s}: {n:3d} ({n/len(df)*100:.1f}%)")

    always_often = mt.get('Always', 0) + mt.get('Often', 0)
    print(f"\n  Always + Often combined: {always_often} ({always_often/len(df)*100:.1f}%)")

    red = df['Q20_TriedReducing'].value_counts()
    print("\nReduction attempts:")
    for cat in red.index:
        print(f"  {cat:40s}: {red[cat]:3d} ({red[cat]/len(df)*100:.1f}%)")
    print()


# ── 9. qualitative themes summary ─────────────────────────────────────────
def qualitative_summary(df):
    print("=" * 65)
    print("SECTION I: QUALITATIVE RESPONSES (OPEN-ENDED)")
    print("=" * 65)

    responses = df['Q21_OpenEnded'].dropna()
    print(f"Total open-ended responses: {len(responses)}")
    print("\nSample responses:")
    for i, resp in enumerate(responses.head(5)):
        print(f"  [{i+1}] {resp[:100]}{'...' if len(str(resp)) > 100 else ''}")
    print()


# ── main ──────────────────────────────────────────────────────────────────
def main():
    print("\n" + "▓" * 65)
    print("  SFVC & ATTENTION SPAN — FULL ANALYSIS")
    print("  Chitkara University | COOP-2 (22CS421) | April 2026")
    print("▓" * 65 + "\n")

    df = load_data()

    demographic_profile(df)
    platform_usage(df)
    daily_usage(df)
    attention_indicators(df)
    correlation_analysis(df)
    group_comparison(df)
    gender_analysis(df)
    behavioral_indicators(df)
    qualitative_summary(df)

    print("=" * 65)
    print("ALL FIGURES SAVED TO: analysis/figures/")
    print("=" * 65)


if __name__ == '__main__':
    main()
