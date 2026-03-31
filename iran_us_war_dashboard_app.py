"""
Iran–US–Israel War Intelligence Dashboard
A Flask-based data analysis project | March 2026
"""

import io
import base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import matplotlib.gridspec as gridspec
import numpy as np
from flask import Flask, render_template_string
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)

# ─── COLOUR PALETTE ──────────────────────────────────────────────────────────
C = {
    'us_blue':    '#1a3a6b',
    'iran_red':   '#b5202e',
    'israel_tel': '#2563eb',
    'gold':       '#d97706',
    'dark_bg':    '#0f172a',
    'card_bg':    '#1e293b',
    'text':       '#f1f5f9',
    'muted':      '#94a3b8',
    'green':      '#16a34a',
    'amber':      '#d97706',
    'red_soft':   '#ef4444',
    'border':     '#334155',
    'accent':     '#38bdf8',
}

def fig_to_b64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=130, bbox_inches='tight',
                facecolor='#0f172a', edgecolor='none')
    buf.seek(0)
    enc = base64.b64encode(buf.read()).decode('utf-8')
    plt.close(fig)
    return enc

# ─── CHART 1 · Military Attrition Bars ───────────────────────────────────────
def chart_military():
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.patch.set_facecolor('#0f172a')

    categories_iran = ['Ballistic\nMissiles', 'Drones', 'Air\nDefences',
                       'Nuclear\nInfra', 'Naval\nForce']
    vals_iran = [38, 45, 30, 10, 55]
    colors_iran = ['#ef4444' if v < 40 else '#f97316' if v < 55 else '#fbbf24'
                   for v in vals_iran]

    ax1 = axes[0]
    ax1.set_facecolor('#1e293b')
    bars = ax1.barh(categories_iran, vals_iran, color=colors_iran,
                    height=0.55, edgecolor='none', zorder=3)
    ax1.barh(categories_iran, [100]*5, color='#334155', height=0.55,
             edgecolor='none', zorder=2)
    for bar, val in zip(bars, vals_iran):
        ax1.text(val + 2, bar.get_y() + bar.get_height()/2,
                 f'{val}%', va='center', color=C['text'], fontsize=9,
                 fontweight='bold')
    ax1.set_xlim(0, 115)
    ax1.set_xlabel('Remaining capacity (%)', color=C['muted'], fontsize=9)
    ax1.set_title('🇮🇷  Iran — Remaining Military Capacity',
                  color='#f87171', fontsize=11, fontweight='bold', pad=10)
    ax1.tick_params(colors=C['muted'], labelsize=9)
    ax1.spines['top'].set_visible(False)
    ax1.spines['right'].set_visible(False)
    for spine in ['left', 'bottom']:
        ax1.spines[spine].set_color(C['border'])
    ax1.xaxis.label.set_color(C['muted'])
    ax1.tick_params(axis='x', colors=C['muted'])
    ax1.tick_params(axis='y', colors=C['text'])
    ax1.grid(axis='x', color='#1e3a5f', linestyle='--', alpha=0.4, zorder=1)

    categories_us = ['Air Power', 'Naval Assets\n(2 Carriers)', 'Ground Troops',
                     'Cyber Ops', 'Intel Coverage']
    vals_us = [90, 88, 55, 95, 92]
    ax2 = axes[1]
    ax2.set_facecolor('#1e293b')
    bars2 = ax2.barh(categories_us, vals_us, color='#3b82f6',
                     height=0.55, edgecolor='none', zorder=3)
    ax2.barh(categories_us, [100]*5, color='#334155', height=0.55,
             edgecolor='none', zorder=2)
    for bar, val in zip(bars2, vals_us):
        ax2.text(val + 2, bar.get_y() + bar.get_height()/2,
                 f'{val}%', va='center', color=C['text'], fontsize=9,
                 fontweight='bold')
    ax2.set_xlim(0, 115)
    ax2.set_title('🇺🇸  US — Regional Force Posture',
                  color='#93c5fd', fontsize=11, fontweight='bold', pad=10)
    ax2.tick_params(colors=C['muted'], labelsize=9)
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)
    for spine in ['left', 'bottom']:
        ax2.spines[spine].set_color(C['border'])
    ax2.tick_params(axis='x', colors=C['muted'])
    ax2.tick_params(axis='y', colors=C['text'])
    ax2.grid(axis='x', color='#1e3a5f', linestyle='--', alpha=0.4, zorder=1)

    fig.suptitle('Military Attrition Assessment  ·  March 27, 2026',
                 color=C['text'], fontsize=13, fontweight='bold', y=1.02)
    fig.tight_layout(pad=2.5)
    return fig_to_b64(fig)

# ─── CHART 2 · Casualty & Displacement Timeline ──────────────────────────────
def chart_casualties():
    dates = ['Mar 1', 'Mar 5', 'Mar 10', 'Mar 15', 'Mar 20', 'Mar 25', 'Mar 27']
    iran_kia    = [120, 580, 950, 1200, 1480, 1680, 1750]
    lebanese    = [80, 280, 520, 780, 920, 1020, 1072]
    us_injured  = [12, 85, 145, 195, 240, 275, 290]
    displaced   = [50, 180, 390, 520, 640, 700, 720]   # in thousands

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7))
    fig.patch.set_facecolor('#0f172a')

    for ax in [ax1, ax2]:
        ax.set_facecolor('#1e293b')
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        for sp in ['left', 'bottom']:
            ax.spines[sp].set_color(C['border'])
        ax.tick_params(colors=C['muted'], labelsize=8)
        ax.grid(axis='y', color='#334155', linestyle='--', alpha=0.5)

    # Upper: casualties
    x = np.arange(len(dates))
    ax1.fill_between(x, iran_kia, alpha=0.25, color='#ef4444')
    ax1.plot(x, iran_kia, 'o-', color='#ef4444', linewidth=2, markersize=5,
             label='Iranian casualties', zorder=5)
    ax1.fill_between(x, lebanese, alpha=0.2, color='#f97316')
    ax1.plot(x, lebanese, 's--', color='#f97316', linewidth=2, markersize=5,
             label='Lebanese killed / wounded', zorder=5)
    ax1.fill_between(x, us_injured, alpha=0.2, color='#60a5fa')
    ax1.plot(x, us_injured, '^-.', color='#60a5fa', linewidth=2, markersize=5,
             label='US troops injured', zorder=5)
    ax1.set_ylabel('People', color=C['muted'], fontsize=9)
    ax1.set_title('Casualty Progression  ·  Feb 28 – Mar 27, 2026',
                  color=C['text'], fontsize=11, fontweight='bold', pad=8)
    ax1.set_xticks(x); ax1.set_xticklabels(dates, color=C['muted'], fontsize=8)
    ax1.yaxis.set_tick_params(labelcolor=C['muted'])
    legend = ax1.legend(facecolor='#1e293b', edgecolor=C['border'],
                        labelcolor=C['muted'], fontsize=8, loc='upper left')

    # Annotations for key events
    ax1.annotate('Khamenei\nassassinated', xy=(0, 120),
                 xytext=(0.5, 700),
                 fontsize=7, color='#fbbf24',
                 arrowprops=dict(arrowstyle='->', color='#fbbf24', lw=0.8))
    ax1.annotate('IRIS Dena\nsunk', xy=(1, 580),
                 xytext=(2, 1100),
                 fontsize=7, color='#fbbf24',
                 arrowprops=dict(arrowstyle='->', color='#fbbf24', lw=0.8))

    # Lower: displaced
    ax2.bar(x, [d*1000 for d in displaced], color='#7c3aed', alpha=0.7,
            edgecolor='none', width=0.55)
    ax2.set_ylabel('People displaced', color=C['muted'], fontsize=9)
    ax2.set_title('Lebanese Civilians Displaced',
                  color=C['text'], fontsize=11, fontweight='bold', pad=8)
    ax2.set_xticks(x); ax2.set_xticklabels(dates, color=C['muted'], fontsize=8)
    ax2.yaxis.set_tick_params(labelcolor=C['muted'])
    for xi, val in zip(x, displaced):
        ax2.text(xi, val*1000 + 12000, f'{val}k',
                 ha='center', color=C['muted'], fontsize=8)

    fig.tight_layout(pad=2.5)
    return fig_to_b64(fig)

# ─── CHART 3 · Economic Impact ───────────────────────────────────────────────
def chart_economic():
    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    fig.patch.set_facecolor('#0f172a')
    fig.suptitle('Economic Impact  ·  Iran–US–Israel War  ·  March 2026',
                 color=C['text'], fontsize=13, fontweight='bold', y=1.01)

    # Pie: oil supply disruption
    ax1 = axes[0]
    ax1.set_facecolor('#0f172a')
    sizes = [20, 80]
    labels = ['Disrupted\n(Strait Hormuz)', 'Rest of\nworld supply']
    colors = ['#ef4444', '#334155']
    wedges, texts, autotexts = ax1.pie(
        sizes, labels=labels, colors=colors,
        autopct='%1.0f%%', startangle=90,
        wedgeprops=dict(edgecolor='#0f172a', linewidth=2),
        textprops=dict(color=C['muted'], fontsize=9))
    for at in autotexts:
        at.set_color(C['text']); at.set_fontsize(10); at.set_fontweight('bold')
    ax1.set_title('Global Oil Supply\nDisrupted', color=C['text'],
                  fontsize=10, fontweight='bold', pad=10)

    # Bar: losses by sector
    ax2 = axes[1]
    ax2.set_facecolor('#1e293b')
    sectors = ['Arab region\n(UN est.)', 'Shipping\nindustry', 'Oil price\npremium',
               'Lebanon\ninfra', 'Gulf state\ninfra']
    losses = [63, 18, 24, 8, 5]  # $B
    bar_colors = ['#ef4444', '#f97316', '#fbbf24', '#a78bfa', '#60a5fa']
    bars = ax2.bar(sectors, losses, color=bar_colors, edgecolor='none',
                   width=0.6, zorder=3)
    ax2.set_facecolor('#1e293b')
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)
    for sp in ['left', 'bottom']:
        ax2.spines[sp].set_color(C['border'])
    ax2.tick_params(colors=C['muted'], labelsize=8)
    ax2.yaxis.set_tick_params(labelcolor=C['muted'])
    ax2.set_ylabel('Estimated loss ($B)', color=C['muted'], fontsize=9)
    ax2.set_title('Economic Losses\nby Sector ($B)', color=C['text'],
                  fontsize=10, fontweight='bold', pad=10)
    ax2.grid(axis='y', color='#334155', linestyle='--', alpha=0.5, zorder=1)
    for bar, val in zip(bars, losses):
        ax2.text(bar.get_x() + bar.get_width()/2, val + 0.8, f'${val}B',
                 ha='center', color=C['text'], fontsize=8, fontweight='bold')

    # Line: scenario probability
    ax3 = axes[2]
    ax3.set_facecolor('#1e293b')
    scenarios = ['Continued\nstrikes', 'Negotiated\npause', 'Escalation\n(ground)', 'Regime\ncollapse']
    probs = [55, 25, 15, 5]
    sc_colors = ['#f97316', '#22c55e', '#ef4444', '#a78bfa']
    bars3 = ax3.barh(scenarios, probs, color=sc_colors, height=0.45,
                     edgecolor='none', zorder=3)
    ax3.barh(scenarios, [100]*4, color='#334155', height=0.45,
             edgecolor='none', zorder=2)
    ax3.set_facecolor('#1e293b')
    ax3.spines['top'].set_visible(False)
    ax3.spines['right'].set_visible(False)
    for sp in ['left', 'bottom']:
        ax3.spines[sp].set_color(C['border'])
    ax3.tick_params(colors=C['muted'], labelsize=8)
    ax3.set_xlim(0, 115)
    ax3.set_xlabel('Probability (%)', color=C['muted'], fontsize=9)
    ax3.set_title('30-Day Scenario\nProbabilities', color=C['text'],
                  fontsize=10, fontweight='bold', pad=10)
    for bar, val in zip(bars3, probs):
        ax3.text(val + 2, bar.get_y() + bar.get_height()/2,
                 f'{val}%', va='center', color=C['text'],
                 fontsize=9, fontweight='bold')
    ax3.tick_params(axis='x', colors=C['muted'])
    ax3.tick_params(axis='y', colors=C['text'])

    fig.tight_layout(pad=2.5)
    return fig_to_b64(fig)

# ─── CHART 4 · Geopolitical Stance Radar ─────────────────────────────────────
def chart_radar():
    categories = ['Military\nPower', 'Diplomatic\nLeverage', 'Economic\nStrength',
                  'Regional\nInfluence', 'Public\nSupport', 'Alliance\nNetwork']
    N = len(categories)
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    angles += angles[:1]

    us_vals    = [95, 72, 88, 65, 45, 85]
    iran_vals  = [42, 38, 28, 60, 70, 45]
    israel_vals= [78, 55, 70, 40, 30, 72]
    for v in [us_vals, iran_vals, israel_vals]:
        v.append(v[0])

    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))
    fig.patch.set_facecolor('#0f172a')
    ax.set_facecolor('#1e293b')

    ax.plot(angles, us_vals, 'o-', linewidth=2, color='#3b82f6', label='USA')
    ax.fill(angles, us_vals, alpha=0.15, color='#3b82f6')

    ax.plot(angles, iran_vals, 's-', linewidth=2, color='#ef4444', label='Iran')
    ax.fill(angles, iran_vals, alpha=0.15, color='#ef4444')

    ax.plot(angles, israel_vals, '^-', linewidth=2, color='#22c55e', label='Israel')
    ax.fill(angles, israel_vals, alpha=0.15, color='#22c55e')

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, color=C['muted'], fontsize=9)
    ax.set_ylim(0, 100)
    ax.set_yticks([20, 40, 60, 80, 100])
    ax.set_yticklabels(['20', '40', '60', '80', '100'],
                       color='#475569', fontsize=7)
    ax.grid(color='#334155', linestyle='--', linewidth=0.5)
    ax.spines['polar'].set_color(C['border'])

    legend = ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1),
                       facecolor='#1e293b', edgecolor=C['border'],
                       labelcolor=C['muted'], fontsize=9)
    ax.set_title('Strategic Capability Radar  ·  US vs Iran vs Israel',
                 color=C['text'], fontsize=11, fontweight='bold',
                 pad=20, y=1.08)

    fig.tight_layout()
    return fig_to_b64(fig)

# ─── CHART 5 · Missile & Drone Launches Timeline ─────────────────────────────
def chart_strikes():
    days = list(range(1, 28))
    iran_missiles = [0,0,0,0,150,80,200,40,30,100,60,80,20,40,50,30,20,40,10,30,20,10,15,5,8,4,6]
    iran_drones   = [0,0,0,0,300,150,400,80,60,200,120,160,40,80,100,60,40,80,20,60,40,20,30,10,16,8,12]
    us_airstrikes = [60,80,100,120,130,140,110,90,80,70,85,90,95,100,85,80,90,85,75,80,70,65,60,70,65,60,70]

    fig, ax = plt.subplots(figsize=(12, 5))
    fig.patch.set_facecolor('#0f172a')
    ax.set_facecolor('#1e293b')

    ax.bar(days, iran_drones, color='#f97316', alpha=0.7, label='Iran drones', width=0.7)
    ax.bar(days, iran_missiles, bottom=iran_drones, color='#ef4444', alpha=0.8,
           label='Iran ballistic missiles', width=0.7)
    ax2 = ax.twinx()
    ax2.set_facecolor('#1e293b')
    ax2.plot(days, us_airstrikes, 'o-', color='#60a5fa', linewidth=2,
             markersize=4, label='US/Israel airstrikes', zorder=5)
    ax2.set_ylabel('US/Israel airstrikes (sorties)', color='#60a5fa', fontsize=9)
    ax2.tick_params(axis='y', colors='#60a5fa', labelsize=8)
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_color('#1e3a5f')
    ax2.spines['left'].set_color(C['border'])
    ax2.spines['bottom'].set_color(C['border'])

    ax.set_xlabel('Day of conflict (Day 1 = Feb 28, 2026)', color=C['muted'], fontsize=9)
    ax.set_ylabel('Iranian launches', color=C['muted'], fontsize=9)
    ax.set_title('Daily Strike Activity  ·  Feb 28 – Mar 27, 2026',
                 color=C['text'], fontsize=12, fontweight='bold', pad=10)

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    for sp in ['left', 'bottom']:
        ax.spines[sp].set_color(C['border'])
    ax.tick_params(colors=C['muted'], labelsize=8)
    ax.yaxis.set_tick_params(labelcolor=C['muted'])
    ax.grid(axis='y', color='#334155', linestyle='--', alpha=0.4, zorder=0)

    # Combine legends
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, facecolor='#1e293b', edgecolor=C['border'],
              labelcolor=C['muted'], fontsize=8, loc='upper right')

    # Annotate key events
    ax.axvline(x=5, color='#fbbf24', linestyle=':', alpha=0.7, linewidth=1)
    ax.text(5.1, ax.get_ylim()[1]*0.85, 'IRIS Dena\nsunk', color='#fbbf24',
            fontsize=7, va='top')
    ax.axvline(x=11, color='#a78bfa', linestyle=':', alpha=0.7, linewidth=1)
    ax.text(11.1, ax.get_ylim()[1]*0.85, 'Larijani\nkilled', color='#a78bfa',
            fontsize=7, va='top')
    ax.axvline(x=25, color='#34d399', linestyle=':', alpha=0.7, linewidth=1)
    ax.text(25.1, ax.get_ylim()[1]*0.85, 'US peace\nplan sent', color='#34d399',
            fontsize=7, va='top')

    fig.tight_layout(pad=2)
    return fig_to_b64(fig)

# ─── CHART 6 · Geopolitical alliances network (static bubble) ────────────────
def chart_alliances():
    fig, ax = plt.subplots(figsize=(10, 7))
    fig.patch.set_facecolor('#0f172a')
    ax.set_facecolor('#0f172a')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    ax.set_title('Geopolitical Alliances & Positions  ·  March 2026',
                 color=C['text'], fontsize=12, fontweight='bold', pad=12)

    # nodes: (x, y, size, color, label, sublabel)
    nodes = [
        (5.0, 8.2, 900,  '#ef4444', '🇮🇷 IRAN',        'Resisting'),
        (2.5, 5.5, 950,  '#1d4ed8', '🇺🇸 USA',         'Escalating'),
        (7.5, 5.5, 750,  '#0f6e56', '🇮🇱 Israel',      'Full war'),
        (5.0, 4.0, 420,  '#7c3aed', '🇷🇺 Russia',      'Iran support'),
        (1.5, 8.0, 380,  '#d97706', '🇵🇰 Pakistan',    'Mediating'),
        (8.5, 8.0, 370,  '#0891b2', '🇫🇷 France/EU',   'Diplomacy'),
        (5.0, 1.5, 360,  '#15803d', '🇨🇳 China',       'Pressuring Iran'),
        (1.5, 2.5, 280,  '#dc2626', 'Hezbollah',       '3,500+ rockets'),
        (8.5, 2.5, 260,  '#9333ea', '🇰🇵 N. Korea',    'Watching'),
        (3.5, 7.0, 240,  '#b45309', '🇪🇬 Egypt',       'Co-mediating'),
    ]

    # Draw lines first
    edges = [
        (0,1,'#ef4444',':'),   # Iran-USA (conflict)
        (0,2,'#f97316',':'),   # Iran-Israel (conflict)
        (0,3,'#7c3aed','-'),   # Iran-Russia (support)
        (0,7,'#dc2626','-'),   # Iran-Hezbollah (allied)
        (1,2,'#3b82f6','-'),   # USA-Israel (allied)
        (1,4,'#d97706','--'),  # USA-Pakistan (mediation)
        (1,5,'#0891b2','--'),  # USA-France (allied)
        (4,0,'#d97706','--'),  # Pakistan-Iran (mediation)
        (5,6,'#15803d','--'),  # EU-China (diplomatic)
        (9,4,'#b45309','--'),  # Egypt-Pakistan (co-mediation)
    ]
    for i, j, col, ls in edges:
        ax.plot([nodes[i][0], nodes[j][0]],
                [nodes[i][1], nodes[j][1]],
                color=col, linewidth=1.2, linestyle=ls, alpha=0.4, zorder=1)

    for (x, y, sz, col, label, sub) in nodes:
        ax.scatter(x, y, s=sz, color=col, alpha=0.25, zorder=3, edgecolors='none')
        ax.scatter(x, y, s=sz*0.35, color=col, alpha=0.85, zorder=4,
                   edgecolors='white', linewidths=0.5)
        ax.text(x, y + 0.05, label, ha='center', va='center',
                fontsize=8.5, color='white', fontweight='bold', zorder=5)
        ax.text(x, y - 0.55, sub, ha='center', va='top',
                fontsize=7, color='#94a3b8', zorder=5)

    # Legend
    legend_items = [
        mpatches.Patch(color='#ef4444', alpha=0.7, label='Armed conflict'),
        mpatches.Patch(color='#7c3aed', alpha=0.7, label='Strategic support'),
        mpatches.Patch(color='#3b82f6', alpha=0.7, label='Formal alliance'),
        mpatches.Patch(color='#d97706', alpha=0.7, label='Mediation channel'),
    ]
    ax.legend(handles=legend_items, loc='lower center', ncol=4,
              facecolor='#1e293b', edgecolor=C['border'],
              labelcolor=C['muted'], fontsize=8, framealpha=0.9)

    return fig_to_b64(fig)

# ─── HTML TEMPLATE ─────────────────────────────────────────────────────────────
TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Iran–US War — Intelligence Dashboard</title>
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  :root {
    --bg:       #0f172a;
    --surface:  #1e293b;
    --border:   #334155;
    --text:     #f1f5f9;
    --muted:    #94a3b8;
    --red:      #ef4444;
    --amber:    #f59e0b;
    --blue:     #3b82f6;
    --green:    #22c55e;
    --purple:   #a78bfa;
  }
  body { background: var(--bg); color: var(--text);
         font-family: 'Segoe UI', system-ui, sans-serif; padding: 24px 20px; }

  /* ── HEADER ── */
  .header {
    background: linear-gradient(135deg, #0f2444 0%, #1a1a3e 50%, #1a0a20 100%);
    border: 0.5px solid #1e3a5f; border-radius: 16px;
    padding: 28px 32px 24px; margin-bottom: 20px; position: relative; overflow: hidden;
  }
  .header::before {
    content: ''; position: absolute; top: -60px; right: -60px;
    width: 260px; height: 260px; border-radius: 50%;
    background: radial-gradient(circle, rgba(59,130,246,.12) 0%, transparent 70%);
  }
  .header-row { display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 12px; }
  .header h1 { font-size: 26px; font-weight: 600; color: #f1f5f9; letter-spacing: -0.5px; }
  .header .sub { font-size: 12px; color: #64748b; margin-top: 4px; }
  .live-badge {
    display: flex; align-items: center; gap: 8px;
    background: rgba(220,38,38,.15); border: 0.5px solid rgba(220,38,38,.4);
    padding: 7px 14px; border-radius: 20px; flex-shrink: 0;
  }
  .pulse { width: 9px; height: 9px; border-radius: 50%; background: #ef4444;
           animation: pulse 1.4s ease-in-out infinite; }
  @keyframes pulse { 0%,100%{opacity:1;transform:scale(1)} 50%{opacity:.5;transform:scale(1.3)} }
  .live-badge span { font-size: 11px; color: #fca5a5; font-weight: 600; letter-spacing: .6px; text-transform: uppercase; }

  /* ── STAT STRIP ── */
  .stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-top: 20px; }
  .stat {
    background: rgba(255,255,255,.05); border: 0.5px solid rgba(255,255,255,.1);
    border-radius: 10px; padding: 14px 16px;
  }
  .stat .val { font-size: 22px; font-weight: 600; color: #f1f5f9; }
  .stat .lbl { font-size: 11px; color: #64748b; margin-top: 3px; }
  .stat .chg { font-size: 11px; margin-top: 5px; }
  .up-red  { color: #f87171; }
  .up-amb  { color: #fbbf24; }
  .up-grn  { color: #4ade80; }

  /* ── GRID LAYOUTS ── */
  .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-bottom: 14px; }
  .grid3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 14px; margin-bottom: 14px; }
  .full  { margin-bottom: 14px; }

  /* ── CARD ── */
  .card {
    background: var(--surface); border: 0.5px solid var(--border);
    border-radius: 14px; padding: 18px;
  }
  .card-title {
    font-size: 10px; font-weight: 600; text-transform: uppercase;
    letter-spacing: .9px; color: var(--muted); margin-bottom: 14px;
    display: flex; align-items: center; gap: 7px;
  }
  .dot { width: 7px; height: 7px; border-radius: 50%; flex-shrink: 0; }
  .d-red    { background: var(--red); }
  .d-blue   { background: var(--blue); }
  .d-amber  { background: var(--amber); }
  .d-green  { background: var(--green); }
  .d-purple { background: var(--purple); }

  /* ── CHART IMG ── */
  .chart-img { width: 100%; border-radius: 8px; display: block; }

  /* ── TIMELINE ── */
  .tl { display: flex; flex-direction: column; gap: 0; }
  .tl-item { display: flex; gap: 10px; padding: 0 0 14px; position: relative; }
  .tl-item:not(:last-child)::before {
    content:''; position:absolute; left:13px; top:24px; bottom:0;
    width:1px; background:var(--border);
  }
  .tl-ic {
    width: 26px; height: 26px; border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 10px; font-weight: 700; flex-shrink: 0;
  }
  .ic-red  { background:#450a0a; color:#f87171; }
  .ic-amb  { background:#451a03; color:#fbbf24; }
  .ic-blue { background:#172554; color:#93c5fd; }
  .tl-body .date { font-size: 10px; color: var(--muted); margin-bottom: 2px; }
  .tl-body .txt  { font-size: 12px; color: var(--text); line-height: 1.55; }

  /* ── TAGS ── */
  .tag { display: inline-block; font-size: 10px; padding: 2px 8px;
         border-radius: 10px; margin: 2px; }
  .t-red    { background:#450a0a; color:#f87171; }
  .t-blue   { background:#172554; color:#93c5fd; }
  .t-green  { background:#052e16; color:#6ee7b7; }
  .t-amber  { background:#451a03; color:#fcd34d; }
  .t-purple { background:#2e1065; color:#c4b5fd; }
  .t-gray   { background:#1e293b; color:#94a3b8; }

  /* ── FACTION CARD ── */
  .faction {
    background: #0f172a; border: 0.5px solid var(--border);
    border-radius: 8px; padding: 11px; margin-bottom: 8px;
  }
  .faction-head { display:flex; justify-content:space-between; align-items:center; margin-bottom:7px; }
  .faction-name { font-size: 13px; font-weight: 600; color: var(--text); }
  .stance { font-size: 10px; padding: 2px 8px; border-radius: 10px; }
  .s-war  { background:#450a0a; color:#f87171; }
  .s-talk { background:#052e16; color:#6ee7b7; }
  .s-neu  { background:#1e293b; color:#94a3b8; }
  .f-items { display:flex; flex-direction:column; gap:3px; }
  .f-item { font-size:11px; color:var(--muted); padding-left:12px; position:relative; line-height:1.45; }
  .f-item::before { content:'›'; position:absolute; left:0; color:#475569; }

  /* ── METER ── */
  .meter-wrap { margin: 10px 0 6px; }
  .meter-track {
    width:100%; height:18px; border-radius:9px;
    background: linear-gradient(to right, #22c55e, #84cc16, #eab308, #f97316, #ef4444);
    position:relative; margin:8px 0;
  }
  .meter-needle {
    position:absolute; top:-5px; width:4px; height:28px;
    background:white; border-radius:2px; transform:translateX(-50%);
    left: 82%;
  }
  .meter-lbs { display:flex; justify-content:space-between;
               font-size:9px; color:var(--muted); }

  /* ── DEMANDS ── */
  .demand { display:flex; gap:8px; padding:7px 0; border-bottom:.5px solid var(--border); }
  .demand:last-child { border-bottom:none; }
  .demand-emoji { font-size:15px; width:20px; flex-shrink:0; }
  .demand-text { font-size:11px; color:var(--text); line-height:1.5; }
  .demand-status { font-size:10px; margin-top:2px; }
  .rej { color:#f87171; }
  .pend { color:#fbbf24; }

  /* ── FOOTER ── */
  .footer {
    font-size: 10px; color: #475569;
    padding: 12px 0 0; border-top: .5px solid var(--border);
    margin-top: 8px; line-height: 1.7;
  }

  @media (max-width: 800px) {
    .grid2, .grid3, .stats { grid-template-columns: 1fr; }
  }
</style>
</head>
<body>

<!-- ── HEADER ── -->
<div class="header">
  <div class="header-row">
    <div>
      <h1>US–Israel–Iran War — Intelligence Dashboard</h1>
      <p class="sub">Senior Data Analyst Brief &nbsp;·&nbsp; Day 27 &nbsp;·&nbsp; March 27, 2026 &nbsp;·&nbsp; Sources: Reuters · Al Jazeera · CNN · NPR · UN</p>
    </div>
    <div class="live-badge"><div class="pulse"></div><span>Active Conflict</span></div>
  </div>
  <div class="stats">
    <div class="stat"><div class="val">1,750+</div><div class="lbl">Iranian casualties</div><div class="chg up-red">↑ First full toll released</div></div>
    <div class="stat"><div class="val">290</div><div class="lbl">US troops injured</div><div class="chg up-amb">↑ In combat operations</div></div>
    <div class="stat"><div class="val">2,000+</div><div class="lbl">Vessels stranded</div><div class="chg up-red">Strait of Hormuz</div></div>
    <div class="stat"><div class="val">$63B</div><div class="lbl">Economic losses</div><div class="chg up-red">↑ Arab region (UN est.)</div></div>
  </div>
</div>

<!-- ── ROW 1: Charts ── -->
<div class="full card">
  <div class="card-title"><span class="dot d-red"></span>Daily strike activity — Feb 28 to Mar 27, 2026</div>
  <img class="chart-img" src="data:image/png;base64,{{ ch_strikes }}" alt="Strike activity chart">
</div>

<div class="grid2">
  <div class="card">
    <div class="card-title"><span class="dot d-blue"></span>Military attrition assessment</div>
    <img class="chart-img" src="data:image/png;base64,{{ ch_military }}" alt="Military chart">
  </div>
  <div class="card">
    <div class="card-title"><span class="dot d-red"></span>Casualty progression & civilian displacement</div>
    <img class="chart-img" src="data:image/png;base64,{{ ch_casualties }}" alt="Casualties chart">
  </div>
</div>

<div class="grid2">
  <div class="card">
    <div class="card-title"><span class="dot d-amber"></span>Economic impact — Oil, losses & scenarios</div>
    <img class="chart-img" src="data:image/png;base64,{{ ch_economic }}" alt="Economic chart">
  </div>
  <div class="card">
    <div class="card-title"><span class="dot d-purple"></span>Strategic capability radar — US · Iran · Israel</div>
    <img class="chart-img" src="data:image/png;base64,{{ ch_radar }}" alt="Radar chart">
  </div>
</div>

<div class="full card">
  <div class="card-title"><span class="dot d-green"></span>Geopolitical alliances & actor positions</div>
  <img class="chart-img" src="data:image/png;base64,{{ ch_alliances }}" alt="Alliances map">
</div>

<!-- ── ROW 2: Timeline + Escalation ── -->
<div class="grid2">
  <div class="card">
    <div class="card-title"><span class="dot d-red"></span>Conflict key timeline</div>
    <div class="tl">
      <div class="tl-item">
        <div class="tl-ic ic-red">28F</div>
        <div class="tl-body">
          <div class="date">Feb 28, 2026</div>
          <div class="txt">US & Israel launch opening strikes on Iran. Supreme Leader Khamenei assassinated in Israeli air attack on his compound.</div>
        </div>
      </div>
      <div class="tl-item">
        <div class="tl-ic ic-red">1M</div>
        <div class="tl-body">
          <div class="date">Mar 1–2, 2026</div>
          <div class="txt">Iranian state confirms Khamenei's death. Iran fires retaliatory ballistic missiles and drones. Iraq militias struck by US.</div>
        </div>
      </div>
      <div class="tl-item">
        <div class="tl-ic ic-amb">5M</div>
        <div class="tl-body">
          <div class="date">Mar 5, 2026</div>
          <div class="txt">Iran reports firing 500+ ballistic missiles & 2,000 drones. IRGC frigate IRIS Dena sunk by USS Charlotte — first submarine vs. warship kill since the Falklands War.</div>
        </div>
      </div>
      <div class="tl-item">
        <div class="tl-ic ic-blue">10M</div>
        <div class="tl-body">
          <div class="date">Mar 10, 2026</div>
          <div class="txt">UN reports 700,000 Lebanese displaced. Iran missile stockpiles showing depletion signals. Ali Larijani (intelligence chief) killed.</div>
        </div>
      </div>
      <div class="tl-item">
        <div class="tl-ic ic-amb">25M</div>
        <div class="tl-body">
          <div class="date">Mar 25, 2026</div>
          <div class="txt">US delivers 15-point peace plan via Pakistan. Iran rejects it as "maximalist, unreasonable." Counter-proposes 5 conditions including Hormuz sovereignty.</div>
        </div>
      </div>
      <div class="tl-item">
        <div class="tl-ic ic-red">27M</div>
        <div class="tl-body">
          <div class="date">Mar 27, 2026 — Today</div>
          <div class="txt">IRGC Navy commander Tangsiri killed. Trump threatens to "unleash hell." G7 meeting underway. ~1,000 US 82nd Airborne paratroopers deploying to region.</div>
        </div>
      </div>
    </div>
  </div>

  <div style="display:flex;flex-direction:column;gap:14px;">
    <div class="card">
      <div class="card-title"><span class="dot d-red"></span>Escalation index</div>
      <div style="font-size:11px;color:var(--muted);margin-bottom:4px;">Current level: <strong style="color:#ef4444;">CRITICAL</strong></div>
      <div class="meter-wrap">
        <div class="meter-track"><div class="meter-needle"></div></div>
        <div class="meter-lbs"><span>Diplomatic</span><span>Tense</span><span>Escalating</span><span>Critical</span><span>Full War</span></div>
      </div>
      <div style="margin-top:12px;display:flex;flex-wrap:wrap;">
        <span class="tag t-red">Active airstrikes</span>
        <span class="tag t-red">Nuclear sites hit</span>
        <span class="tag t-amb">Diplomacy parallel</span>
        <span class="tag t-red">Strait blockaded</span>
        <span class="tag t-purple">Russia arming Iran</span>
        <span class="tag t-blue">Pakistan mediating</span>
        <span class="tag t-gray">G7 pressure rising</span>
      </div>
    </div>
    <div class="card">
      <div class="card-title"><span class="dot d-amber"></span>Ceasefire negotiation status</div>
      <div style="font-size:11px;color:var(--muted);margin-bottom:10px;">US 15-pt plan vs Iran 5-pt counter · Pakistan intermediary</div>
      <div class="demand">
        <div class="demand-emoji">🇺🇸</div>
        <div>
          <div class="demand-text">Nuclear dismantlement, sanctions relief, missile limits, Strait reopening</div>
          <div class="demand-status rej">Iran: "Maximalist &amp; unreasonable" — rejected</div>
        </div>
      </div>
      <div class="demand">
        <div class="demand-emoji">🇮🇷</div>
        <div>
          <div class="demand-text">End all aggression, war reparations, sovereignty over Strait of Hormuz, full ceasefire across all fronts</div>
          <div class="demand-status pend">US: Under review · VP Vance working Pakistan weekend meeting</div>
        </div>
      </div>
      <div class="demand">
        <div class="demand-emoji">🕊️</div>
        <div>
          <div class="demand-text">Pakistan & Egypt both offering to host in-person talks. No direct negotiations confirmed yet.</div>
          <div class="demand-status pend">Status: Exchange of messages only — not formal talks</div>
        </div>
      </div>
    </div>
  </div>
</div>

<!-- ── ROW 3: Actors ── -->
<div class="grid3">
  <div class="card">
    <div class="card-title"><span class="dot d-red"></span>Pro-war / escalation bloc</div>
    <div class="faction">
      <div class="faction-head"><span class="faction-name">🇺🇸 United States</span><span class="stance s-war">Escalating</span></div>
      <div class="f-items">
        <div class="f-item">Trump: campaign "extremely ahead of schedule"</div>
        <div class="f-item">~1,000 82nd Airborne troops deploying</div>
        <div class="f-item">Threatening to "unleash hell" if no deal</div>
        <div class="f-item">Parallel: signalling openness to ceasefire</div>
      </div>
    </div>
    <div class="faction">
      <div class="faction-head"><span class="faction-name">🇮🇱 Israel</span><span class="stance s-war">Full War</span></div>
      <div class="f-items">
        <div class="f-item">Netanyahu: revolution needs "ground component"</div>
        <div class="f-item">Mobilising 400,000 reserves (up from 280k)</div>
        <div class="f-item">Deepening Lebanon / Hezbollah operation</div>
        <div class="f-item">Not participating in US–Iran talks</div>
      </div>
    </div>
    <div class="faction">
      <div class="faction-head"><span class="faction-name">🇰🇵 North Korea</span><span class="stance s-neu">Observer</span></div>
      <div class="f-items">
        <div class="f-item">Kim: war proves North Korea was right about nukes</div>
        <div class="f-item">Called US actions "state-sponsored terrorism"</div>
      </div>
    </div>
  </div>

  <div class="card">
    <div class="card-title"><span class="dot d-green"></span>Diplomacy & mediation bloc</div>
    <div class="faction">
      <div class="faction-head"><span class="faction-name">🇵🇰 Pakistan</span><span class="stance s-talk">Active mediator</span></div>
      <div class="f-items">
        <div class="f-item">Delivered US 15-point plan to Tehran</div>
        <div class="f-item">Offering to host weekend in-person talks</div>
        <div class="f-item">Unique role: Shia ties + Iran trade relations</div>
      </div>
    </div>
    <div class="faction">
      <div class="faction-head"><span class="faction-name">🇫🇷 France / EU</span><span class="stance s-talk">Pressing for talks</span></div>
      <div class="f-items">
        <div class="f-item">Macron urging Tehran for good-faith negotiations</div>
        <div class="f-item">G7 ministerial in France — Rubio attending</div>
        <div class="f-item">EU accusing Russia of providing intel to Iran</div>
        <div class="f-item">Germany, UK developing joint NATO position</div>
      </div>
    </div>
    <div class="faction">
      <div class="faction-head"><span class="faction-name">🇨🇳 China</span><span class="stance s-talk">Diplomatic</span></div>
      <div class="f-items">
        <div class="f-item">Wang Yi: "Talking always better than fighting"</div>
        <div class="f-item">Publicly pressuring Iran to negotiate</div>
      </div>
    </div>
  </div>

  <div class="card">
    <div class="card-title"><span class="dot d-purple"></span>Iran & allied actors</div>
    <div class="faction">
      <div class="faction-head"><span class="faction-name">🇮🇷 Iran</span><span class="stance s-war">Resisting</span></div>
      <div class="f-items">
        <div class="f-item">Mojtaba Khamenei tightening control post-assassination</div>
        <div class="f-item">500+ ballistic missiles + 2,000 drones fired</div>
        <div class="f-item">Hormuz sovereignty as non-negotiable core demand</div>
        <div class="f-item">"Message exchange ≠ negotiations" — FM statement</div>
      </div>
    </div>
    <div class="faction">
      <div class="faction-head"><span class="faction-name">Hezbollah / Lebanon</span><span class="stance s-war">Active front</span></div>
      <div class="f-items">
        <div class="f-item">3,500+ missiles & drones fired at Israel since Mar 2</div>
        <div class="f-item">1,072 killed in Lebanon; 2,966 wounded</div>
        <div class="f-item">700,000 Lebanese civilians displaced</div>
        <div class="f-item">Israel threatening south Lebanon ground invasion</div>
      </div>
    </div>
    <div class="faction">
      <div class="faction-head"><span class="faction-name">🇷🇺 Russia</span><span class="stance s-war">Iran support</span></div>
      <div class="f-items">
        <div class="f-item">EU claims Russia providing intel to kill Americans</div>
        <div class="f-item">Supplying drones used in attacks on Gulf states</div>
      </div>
    </div>
  </div>
</div>

<!-- ── ANALYST OUTLOOK ── -->
<div class="full card">
  <div class="card-title"><span class="dot d-blue"></span>Analyst outlook & key risks</div>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;">
    <div>
      <div style="font-size:12px;font-weight:600;color:var(--text);margin-bottom:7px;">Negotiation dynamics</div>
      <div style="font-size:11px;color:var(--muted);line-height:1.7;">
        Iran strategist Negar Mortazavi: Tehran wants to end war "on its own terms" with deterrence guarantees.
        Analyst Jane Foley (Rabobank): Iran holds leverage as long as Strait remains effectively closed.
        Jason Campbell (ex-Pentagon): US threats to "hit harder" are signalling posture, not imminent escalation.
        Iran has "complete doubt" about US willingness to negotiate in good faith.
      </div>
    </div>
    <div>
      <div style="font-size:12px;font-weight:600;color:var(--text);margin-bottom:7px;">Critical flashpoints to watch</div>
      <div style="display:flex;flex-wrap:wrap;gap:4px;">
        <span class="tag t-red">Strait of Hormuz</span>
        <span class="tag t-red">Iran island seizure threat</span>
        <span class="tag t-amber">Pakistan summit (weekend)</span>
        <span class="tag t-amber">Lebanon ground invasion</span>
        <span class="tag t-red">Bushehr nuclear plant</span>
        <span class="tag t-amber">G7 unity on Iran</span>
        <span class="tag t-purple">Russia drone supply chain</span>
        <span class="tag t-blue">IAEA intervention</span>
        <span class="tag t-gray">Fertiliser shortage (US farms)</span>
      </div>
    </div>
    <div>
      <div style="font-size:12px;font-weight:600;color:var(--text);margin-bottom:7px;">30-day scenario probabilities</div>
      <div style="font-size:11px;color:var(--muted);line-height:1.8;">
        <span style="color:var(--text);font-weight:600;">55% — Base case:</span> Strikes continue; no ceasefire this week.<br>
        <span style="color:var(--text);font-weight:600;">25% — Negotiated pause:</span> Pakistan-brokered 30-day halt; Israel opposes.<br>
        <span style="color:var(--text);font-weight:600;">15% — Escalation:</span> US ground ops trigger expanded asymmetric retaliation.<br>
        <span style="color:var(--text);font-weight:600;">5% — Collapse:</span> Iranian internal power struggle accelerates.
      </div>
    </div>
  </div>
</div>

<div class="footer">
  Sources: Al Jazeera · CNN · NPR · Reuters · Washington Post · CNBC · Wikipedia (2026 Iran–US–Israel War) &nbsp;|&nbsp;
  All data as of March 27, 2026 &nbsp;|&nbsp; Capacity estimates are analytical approximations from open-source reporting.
  This is an informational research dashboard. All figures are estimates based on published media reporting. Not official intelligence.
</div>

</body>
</html>
"""

@app.route('/')
def dashboard():
    print("Generating charts…")
    charts = {
        'ch_military':  chart_military(),
        'ch_casualties': chart_casualties(),
        'ch_economic':  chart_economic(),
        'ch_radar':     chart_radar(),
        'ch_strikes':   chart_strikes(),
        'ch_alliances': chart_alliances(),
    }
    print("Rendering template…")
    return render_template_string(TEMPLATE, **charts)

if __name__ == '__main__':
    print("\n" + "="*55)
    print("  Iran–US War Intelligence Dashboard")
    print("  Open: http://127.0.0.1:5000")
    print("="*55 + "\n")
    app.run(debug=False, port=5000)
