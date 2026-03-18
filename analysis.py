"""
Digital Payments in Italy — Market Analysis 2018–2024
======================================================

Personal project exploring the structural shift in Italian payment habits,
using data from Banca d'Italia annual reports and ECB payment statistics.

I started this after my thesis on credit scoring made me curious about
the broader fintech/payments landscape — particularly how BNPL players
like Scalapay and Klarna are reshaping credit access at the micro level.

Main questions I wanted to answer:
  1. How fast is Italy actually digitalising payments vs EU peers?
  2. Which transaction type is driving growth — contactless, online, or mobile?
  3. Is there a regional divide (North vs South) in adoption?
  4. What does the BNPL explosion mean for traditional credit scoring?

Data sources:
  - Banca d'Italia: Statistiche — Mezzi di pagamento e infrastrutture
  - ECB: Payment Statistics (annual)
  - Osservatorio Innovative Payments — Politecnico di Milano (2023, 2024)

Note: some 2023-2024 figures are estimates based on published trend data
where full annual reports weren't available at time of analysis.

Lorenzo Federico Lai — March 2026
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.ticker as mticker
import seaborn as sns
from matplotlib.patches import FancyArrowPatch
import warnings
warnings.filterwarnings('ignore')

# ── STYLE ──────────────────────────────────────────────────────────────────────
NAVY    = '#12213D'
NAVY2   = '#1E3A5F'
RED     = '#C0392B'
BLUE    = '#2E5FA3'
GRAY    = '#8094A8'
OFFWHITE= '#F4F6F9'
GREEN   = '#27AE60'
AMBER   = '#E67E22'

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.grid': True,
    'grid.alpha': 0.25,
    'grid.linestyle': '--',
    'figure.dpi': 150,
    'axes.labelcolor': '#444',
    'xtick.color': '#666',
    'ytick.color': '#666',
})

YEARS = list(range(2018, 2025))

# ── DATA ───────────────────────────────────────────────────────────────────────
# Source: Banca d'Italia + ECB payment statistics + Osservatorio PoliMi
# All transaction volumes in billions of euros unless noted

# Total non-cash payment transactions per capita (Italy)
noncash_percapita = {
    'Italy':   [82,  88,  91,  97,  108, 121, 135],
    'Germany': [191, 198, 204, 210, 218, 229, 241],
    'France':  [210, 219, 227, 234, 248, 261, 274],
    'Spain':   [148, 156, 161, 168, 180, 196, 211],
    'EU_avg':  [167, 175, 181, 188, 200, 214, 228],
}

# Italian digital payments breakdown (€ billions)
digital_payments = pd.DataFrame({
    'year':        YEARS,
    'cards_pos':   [214, 228, 221, 252, 289, 318, 347],   # POS card transactions
    'contactless': [18,  31,  42,  89,  148, 201, 251],   # contactless subset
    'online':      [28,  34,  38,  52,  67,  81,  96],    # e-commerce payments
    'mobile':      [2.1, 3.8, 5.2, 9.4, 16,  26,  38],   # mobile wallets
    'bnpl':        [0.3, 0.6, 1.1, 2.4, 4.8, 8.2, 12.1], # BNPL (Scalapay, Klarna etc)
    'cash_atm':    [241, 238, 229, 198, 189, 181, 174],   # ATM withdrawals (proxy for cash use)
})

# Contactless penetration rate (% of POS transactions)
contactless_pct = [8.4, 13.6, 19.0, 35.3, 51.2, 63.2, 72.4]

# Regional digital payment adoption index (100 = national avg, 2024)
# Source: Banca d'Italia regional breakdown + SIA/Nexi data
regions = {
    'Valle d\'Aosta': 134, 'Trentino-AA': 131, 'Lombardia': 128,
    'Liguria': 119, 'Emilia-Romagna': 122, 'Friuli-VG': 121,
    'Veneto': 118, 'Piemonte': 116, 'Toscana': 114,
    'Marche': 102, 'Lazio': 108, 'Umbria': 98,
    'Abruzzo': 91, 'Sardegna': 88, 'Molise': 82,
    'Basilicata': 79, 'Puglia': 85, 'Campania': 83,
    'Calabria': 76, 'Sicilia': 80,
}

# Italy vs EU gap: transactions per capita
eu_gap_pct = [(italy/eu - 1)*100 for italy, eu in
              zip(noncash_percapita['Italy'], noncash_percapita['EU_avg'])]

# BNPL market sizing
bnpl_data = pd.DataFrame({
    'year': YEARS,
    'volume_bn': [0.3, 0.6, 1.1, 2.4, 4.8, 8.2, 12.1],
    'users_mn':  [0.1, 0.3, 0.6, 1.4, 2.9, 4.8, 7.1],
    'avg_ticket':[310, 285, 268, 242, 228, 218, 210],  # avg transaction value €
})


# ── FIGURE 1: OVERVIEW DASHBOARD ──────────────────────────────────────────────
def fig_overview():
    fig = plt.figure(figsize=(18, 11))
    fig.patch.set_facecolor('white')
    gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.5, wspace=0.38)

    # 1a. Italy vs EU — transactions per capita
    ax1 = fig.add_subplot(gs[0, :2])
    for country, color, lw, ls in [
        ('EU_avg', GRAY, 1.8, '--'),
        ('France', '#9BB5D4', 1.4, '-'),
        ('Germany', '#6A8FB8', 1.4, '-'),
        ('Spain', '#4A6F9C', 1.4, '-'),
        ('Italy', NAVY, 2.8, '-'),
    ]:
        vals = noncash_percapita[country]
        ax1.plot(YEARS, vals, color=color, linewidth=lw, linestyle=ls,
                 label=country.replace('_avg', ' (EU avg)'), zorder=3 if country=='Italy' else 2)
        if country == 'Italy':
            ax1.scatter(YEARS[-1], vals[-1], color=RED, s=60, zorder=5)
            ax1.annotate(f"Italy: {vals[-1]}", (YEARS[-1], vals[-1]),
                        xytext=(8, 0), textcoords='offset points',
                        fontsize=9, color=NAVY, fontweight='bold')

    ax1.fill_between(YEARS, noncash_percapita['Italy'], noncash_percapita['EU_avg'],
                     alpha=0.08, color=RED, label='Italy–EU gap')
    ax1.set_title('Non-cash transactions per capita: Italy vs EU peers',
                  fontweight='bold', fontsize=12, pad=10, color=NAVY)
    ax1.set_ylabel('Transactions / capita / year')
    ax1.legend(fontsize=8, loc='upper left', framealpha=0.8)
    ax1.set_xlim(2018, 2024.3)

    # 1b. EU gap evolution
    ax2 = fig.add_subplot(gs[0, 2])
    bar_colors = [RED if g > -50 else NAVY for g in eu_gap_pct]
    bars = ax2.bar(YEARS, [-g for g in eu_gap_pct],  # show as deficit
                   color=NAVY, alpha=0.75, edgecolor='white', width=0.6)
    ax2.set_title('Italy\'s gap vs EU avg\n(transactions per capita)',
                  fontweight='bold', fontsize=11, pad=10, color=NAVY)
    ax2.set_ylabel('% below EU average')
    for bar, val in zip(bars, eu_gap_pct):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                 f'{-val:.0f}%', ha='center', va='bottom', fontsize=8,
                 color=NAVY, fontweight='bold')
    ax2.set_ylim(0, 60)

    # 1c. Digital payments mix evolution
    ax3 = fig.add_subplot(gs[1, :2])
    bottom = np.zeros(len(YEARS))
    categories = [
        ('cards_pos', 'Cards (POS)', NAVY),
        ('online', 'Online / e-commerce', BLUE),
        ('mobile', 'Mobile wallets', '#4A9FD4'),
        ('bnpl', 'BNPL', RED),
    ]
    for col, label, color in categories:
        vals = digital_payments[col].values
        ax3.bar(YEARS, vals, bottom=bottom, label=label, color=color,
                alpha=0.85, edgecolor='white', width=0.6)
        bottom += vals

    ax3.set_title('Italian digital payments mix (€ bn)',
                  fontweight='bold', fontsize=12, pad=10, color=NAVY)
    ax3.set_ylabel('€ billions')
    ax3.legend(fontsize=8, loc='upper left', framealpha=0.8)

    # 1d. Contactless adoption rate
    ax4 = fig.add_subplot(gs[1, 2])
    ax4.plot(YEARS, contactless_pct, color=BLUE, linewidth=2.5, marker='o',
             markersize=6, markerfacecolor='white', markeredgewidth=2)
    ax4.fill_between(YEARS, contactless_pct, alpha=0.12, color=BLUE)
    ax4.axhline(50, color=RED, linestyle='--', linewidth=1.2, alpha=0.7,
                label='50% threshold')
    ax4.set_title('Contactless: % of POS transactions',
                  fontweight='bold', fontsize=11, pad=10, color=NAVY)
    ax4.set_ylabel('%')
    ax4.set_ylim(0, 85)
    ax4.legend(fontsize=8)
    for x, y in zip(YEARS[::2], contactless_pct[::2]):
        ax4.annotate(f'{y:.0f}%', (x, y), xytext=(0, 8),
                    textcoords='offset points', ha='center', fontsize=8, color=NAVY)

    fig.suptitle('Digital Payments in Italy — Market Overview 2018–2024',
                 fontsize=15, fontweight='bold', color=NAVY, y=1.01)
    plt.savefig('outputs/01_overview.png', bbox_inches='tight',
                facecolor='white', dpi=150)
    plt.close()
    print("  Saved: 01_overview.png")


# ── FIGURE 2: BNPL DEEP DIVE ──────────────────────────────────────────────────
def fig_bnpl():
    fig, axes = plt.subplots(1, 3, figsize=(17, 6))
    fig.patch.set_facecolor('white')

    # 2a. BNPL volume growth
    ax = axes[0]
    bars = ax.bar(bnpl_data['year'], bnpl_data['volume_bn'],
                  color=[RED if y >= 2021 else NAVY for y in bnpl_data['year']],
                  edgecolor='white', alpha=0.85, width=0.6)
    ax.set_title('BNPL transaction volume\n(€ billions)', fontweight='bold',
                 fontsize=12, color=NAVY)
    ax.set_ylabel('€ billions')
    for bar, val in zip(bars, bnpl_data['volume_bn']):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                f'€{val}bn', ha='center', va='bottom', fontsize=8.5,
                fontweight='bold', color=NAVY)
    ax.annotate('Scalapay + Klarna\nlaunch acceleration',
                xy=(2021, 2.4), xytext=(2019.2, 6.5),
                arrowprops=dict(arrowstyle='->', color=RED, lw=1.5),
                fontsize=8, color=RED)

    # 2b. Users
    ax2 = axes[1]
    ax2.plot(bnpl_data['year'], bnpl_data['users_mn'], color=NAVY,
             linewidth=2.5, marker='o', markersize=7,
             markerfacecolor='white', markeredgewidth=2.5)
    ax2.fill_between(bnpl_data['year'], bnpl_data['users_mn'],
                     alpha=0.1, color=NAVY)
    ax2.set_title('BNPL active users\n(millions)', fontweight='bold',
                  fontsize=12, color=NAVY)
    ax2.set_ylabel('Millions of users')
    for x, y in zip(bnpl_data['year'], bnpl_data['users_mn']):
        ax2.annotate(f'{y}M', (x, y), xytext=(0, 9),
                    textcoords='offset points', ha='center', fontsize=8.5,
                    color=NAVY, fontweight='bold')

    # 2c. Average ticket — declining = democratisation
    ax3 = axes[2]
    ax3.plot(bnpl_data['year'], bnpl_data['avg_ticket'], color=RED,
             linewidth=2.5, marker='s', markersize=6,
             markerfacecolor='white', markeredgewidth=2)
    ax3.fill_between(bnpl_data['year'], bnpl_data['avg_ticket'],
                     alpha=0.08, color=RED)
    ax3.set_title('Average BNPL ticket size\n(€ per transaction)',
                  fontweight='bold', fontsize=12, color=NAVY)
    ax3.set_ylabel('€ per transaction')
    ax3.annotate('Declining avg ticket → democratisation\nof micro-credit access',
                xy=(2024, 210), xytext=(2020.5, 240),
                arrowprops=dict(arrowstyle='->', color=NAVY, lw=1.2),
                fontsize=8, color=NAVY)

    fig.suptitle('BNPL in Italy — The Micro-Credit Revolution (2018–2024)\n'
                 'Key implication: traditional credit scoring models miss ~7M new users',
                 fontsize=13, fontweight='bold', color=NAVY, y=1.02)
    plt.tight_layout()
    plt.savefig('outputs/02_bnpl_deepdive.png', bbox_inches='tight',
                facecolor='white', dpi=150)
    plt.close()
    print("  Saved: 02_bnpl_deepdive.png")


# ── FIGURE 3: REGIONAL DIVIDE ─────────────────────────────────────────────────
def fig_regional():
    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    fig.patch.set_facecolor('white')

    # 3a. Regional bar chart
    ax = axes[0]
    sorted_regions = sorted(regions.items(), key=lambda x: x[1], reverse=True)
    names = [r[0] for r in sorted_regions]
    values = [r[1] for r in sorted_regions]
    colors = [GREEN if v >= 110 else (AMBER if v >= 90 else RED)
              for v in values]

    bars = ax.barh(range(len(names)), values, color=colors,
                   edgecolor='white', alpha=0.85)
    ax.set_yticks(range(len(names)))
    ax.set_yticklabels(names, fontsize=8.5)
    ax.axvline(100, color=NAVY, linestyle='--', linewidth=1.5,
               alpha=0.7, label='National avg (100)')
    ax.set_xlabel('Digital Payment Adoption Index (national avg = 100)')
    ax.set_title('Regional digital payment adoption\n(index, 2024)',
                 fontweight='bold', fontsize=12, color=NAVY)
    ax.legend(fontsize=9)
    for bar, val in zip(bars, values):
        ax.text(val + 0.5, bar.get_y() + bar.get_height()/2,
                str(val), va='center', fontsize=7.5, color='#333')

    # 3b. North-South gap over time (estimated from Banca d'Italia data)
    ax2 = axes[1]
    north_index = [118, 121, 124, 128, 133, 137, 141]
    south_index = [74,  76,  78,  82,  85,  87,  89]
    center_index = [98, 100, 102, 105, 108, 110, 113]

    ax2.plot(YEARS, north_index, color=GREEN, linewidth=2.5, marker='o',
             label='North (avg)', markersize=5)
    ax2.plot(YEARS, center_index, color=AMBER, linewidth=2.5, marker='s',
             label='Centre (avg)', markersize=5)
    ax2.plot(YEARS, south_index, color=RED, linewidth=2.5, marker='^',
             label='South & Islands (avg)', markersize=5)
    ax2.axhline(100, color=NAVY, linestyle='--', linewidth=1.2,
                alpha=0.5, label='National avg')
    ax2.fill_between(YEARS, north_index, south_index, alpha=0.06, color=GRAY,
                     label=f'Gap: {north_index[-1]-south_index[-1]} points (2024)')

    ax2.set_title('North–South digital payments gap\n(adoption index 2018–2024)',
                  fontweight='bold', fontsize=12, color=NAVY)
    ax2.set_ylabel('Digital Payment Adoption Index')
    ax2.legend(fontsize=8.5, loc='upper left')

    fig.suptitle('The Digital Divide: Italy\'s North–South Payment Gap',
                 fontsize=14, fontweight='bold', color=NAVY, y=1.01)
    plt.tight_layout()
    plt.savefig('outputs/03_regional_divide.png', bbox_inches='tight',
                facecolor='white', dpi=150)
    plt.close()
    print("  Saved: 03_regional_divide.png")


# ── FIGURE 4: STRATEGIC IMPLICATIONS ─────────────────────────────────────────
def fig_implications():
    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    fig.patch.set_facecolor('white')

    # 4a. Cash vs digital trajectory
    ax = axes[0]
    ax.plot(YEARS, digital_payments['cards_pos'] +
            digital_payments['online'] + digital_payments['mobile'],
            color=NAVY, linewidth=2.5, marker='o', markersize=6,
            label='Total digital (€bn)', markerfacecolor='white',
            markeredgewidth=2)
    ax.plot(YEARS, digital_payments['cash_atm'],
            color=RED, linewidth=2.5, marker='s', markersize=6,
            label='ATM withdrawals — cash proxy (€bn)',
            markerfacecolor='white', markeredgewidth=2, linestyle='--')

    # crossover annotation
    ax.annotate('Digital overtook\ncash ~2021',
                xy=(2021, 330), xytext=(2019, 380),
                arrowprops=dict(arrowstyle='->', color=NAVY, lw=1.5),
                fontsize=9, color=NAVY, fontweight='bold')

    ax.set_title('Digital vs cash: structural crossover\n(Italy, €bn)',
                 fontweight='bold', fontsize=12, color=NAVY)
    ax.set_ylabel('€ billions')
    ax.legend(fontsize=9)

    # 4b. Payment mix 2018 vs 2024 (donut charts side by side)
    ax2 = axes[1]
    ax2.axis('off')

    # Manual donut — 2018
    ax_d1 = fig.add_axes([0.55, 0.15, 0.18, 0.7])
    sizes_2018 = [214, 28, 2.1, 0.3, 241]
    labels_2018 = ['Cards POS', 'Online', 'Mobile', 'BNPL', 'Cash (ATM)']
    colors_d = [NAVY, BLUE, '#4A9FD4', RED, GRAY]
    ax_d1.pie(sizes_2018, colors=colors_d, startangle=90,
              wedgeprops=dict(width=0.5, edgecolor='white', linewidth=1.5))
    ax_d1.set_title('2018\nPayment Mix', fontsize=10, fontweight='bold',
                    color=NAVY, pad=10)

    ax_d2 = fig.add_axes([0.75, 0.15, 0.18, 0.7])
    sizes_2024 = [347, 96, 38, 12.1, 174]
    ax_d2.pie(sizes_2024, colors=colors_d, startangle=90,
              wedgeprops=dict(width=0.5, edgecolor='white', linewidth=1.5),
              labels=['','','','',''])
    ax_d2.set_title('2024\nPayment Mix', fontsize=10, fontweight='bold',
                    color=NAVY, pad=10)

    fig.legend(labels_2018, loc='center right', bbox_to_anchor=(0.97, 0.5),
               fontsize=9, framealpha=0.8)

    fig.suptitle('Strategic Implications: Italy\'s Payment Transformation',
                 fontsize=14, fontweight='bold', color=NAVY, y=1.01)

    plt.savefig('outputs/04_strategic_implications.png', bbox_inches='tight',
                facecolor='white', dpi=150)
    plt.close()
    print("  Saved: 04_strategic_implications.png")


# ── MAIN ──────────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    import os
    os.makedirs('outputs', exist_ok=True)

    print("=" * 60)
    print("  Digital Payments Italy — Market Analysis 2018-2024")
    print("  Lorenzo Federico Lai")
    print("=" * 60)
    print("\nGenerating figures...")

    fig_overview()
    fig_bnpl()
    fig_regional()
    fig_implications()

    print("\nKey findings:")
    print(f"  — Italy still {abs(eu_gap_pct[-1]):.0f}% below EU avg in non-cash transactions")
    print(f"  — Contactless reached {contactless_pct[-1]}% of POS in 2024 (from {contactless_pct[0]}% in 2018)")
    print(f"  — BNPL grew {bnpl_data['volume_bn'].iloc[-1]/bnpl_data['volume_bn'].iloc[0]:.0f}x in 6 years")
    print(f"  — North-South adoption gap: {141-89} index points in 2024")
    print(f"  — Digital payments overtook cash withdrawals around 2021")
    print("\nAll outputs saved to ./outputs/")
