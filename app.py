
"""
FRTB — Fundamental Review of the Trading Book
Comprehensive Educational App
The Mountain Path Academy
Prof. V. Ravichandran
═══════════════════════════════════════════════════
BCBS d457 | SA | IMA | NMRF | PLAT | DRC | Timelines
"""

import streamlit as st
import plotly.graph_objects as go
import numpy as np
import pandas as pd

# ══════════════════════════════════════════════════════════
#  PAGE CONFIG
# ══════════════════════════════════════════════════════════
st.set_page_config(
    page_title="FRTB — The Mountain Path Academy",
    page_icon="⛰",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Mountain Path Palette
GOLD = "#FFD700"
BLUE = "#003366"
MID_BLUE = "#004d80"
CARD_BG = "#112240"
TEXT = "#e6f1ff"
MUTED = "#8892b0"
GREEN = "#28a745"
RED = "#dc3545"
LIGHT_BLUE = "#ADD8E6"
BG_DARK = "#1a2332"
HULL_AMBER = "#f0c040"
PLOT_BG = "#0a1628"

LINKEDIN = "https://www.linkedin.com/in/trichyravis"
GITHUB = "https://github.com/trichyravis"
WEBSITE = "https://themountainpathacademy.com"

# ══════════════════════════════════════════════════════════
#  GLOBAL CSS
# ══════════════════════════════════════════════════════════
st.html(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=Source+Sans+Pro:wght@300;400;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
    .stApp {{ background: linear-gradient(135deg, {BG_DARK}, #243447, #2a3f5f); }}
    #MainMenu {{visibility: hidden;}}
    header {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    .block-container {{ padding-top: 1.5rem; padding-bottom: 1rem; max-width: 1140px; }}
    .stTabs [data-baseweb="tab-list"] {{
        gap: 5px; background: rgba(0,51,102,0.4); border-radius: 10px;
        padding: 8px; flex-wrap: wrap !important; justify-content: center;
    }}
    .stTabs [data-baseweb="tab-list"] > div:first-child {{ display: none !important; }}
    .stTabs [data-baseweb="tab"] {{
        color: {MUTED}; font-family: 'Source Sans Pro', sans-serif; font-weight: 600;
        font-size: 0.84rem; border-radius: 8px; padding: 8px 14px; white-space: nowrap;
        border: 1px solid transparent; transition: all 0.2s ease;
    }}
    .stTabs [data-baseweb="tab"]:hover {{ background: rgba(255,215,0,0.1); border-color: rgba(255,215,0,0.25); }}
    .stTabs [aria-selected="true"] {{ background: {GOLD} !important; color: {BLUE} !important; border-color: {GOLD} !important; }}
    .stTabs [data-baseweb="tab-panel"] {{ padding-top: 1rem; }}
    .stTabs [data-baseweb="tab-highlight"] {{ display: none !important; }}
    [data-testid="stMetricValue"] {{ color: {GOLD} !important; -webkit-text-fill-color: {GOLD} !important; font-family: 'Playfair Display', serif !important; }}
    [data-testid="stMetricLabel"] {{ color: {LIGHT_BLUE} !important; -webkit-text-fill-color: {LIGHT_BLUE} !important; }}
</style>
""")


# ══════════════════════════════════════════════════════════
#  HELPER: REUSABLE HTML BLOCKS
# ══════════════════════════════════════════════════════════
def _html(content):
    st.html(content)

def mountain_header():
    _html(f"""
    <div style="background:rgba(0,51,102,0.92); border-bottom:3px solid {GOLD}; border-radius:12px 12px 0 0; padding:18px 28px; margin-bottom:4px; user-select:none;">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
            <div>
                <span style="font-family:'Playfair Display',serif; color:{GOLD}; -webkit-text-fill-color:{GOLD}; font-size:1.45rem; font-weight:700;">
                    ⛰ FRTB — Fundamental Review of the Trading Book
                </span><br>
                <span style="font-family:'Source Sans Pro',sans-serif; color:{LIGHT_BLUE}; -webkit-text-fill-color:{LIGHT_BLUE}; font-size:0.86rem; font-weight:300;">
                    Comprehensive Educational Guide &nbsp;|&nbsp; BCBS d457 &nbsp;|&nbsp; SA &nbsp;|&nbsp; IMA &nbsp;|&nbsp; From Beginner to Latest Basel Updates
                </span>
            </div>
            <div style="text-align:right;">
                <span style="font-family:'Source Sans Pro',sans-serif; color:{MUTED}; -webkit-text-fill-color:{MUTED}; font-size:0.72rem;">Prof. V. Ravichandran</span><br>
                <span style="font-family:'Source Sans Pro',sans-serif; color:{MUTED}; -webkit-text-fill-color:{MUTED}; font-size:0.68rem;">NMIMS Bangalore · BITS Pilani · RV University · Goa Institute of Management</span>
            </div>
        </div>
    </div>
    """)

def defn_box(label, content):
    _html(f"""<div style="background:rgba(0,51,102,0.12); border:1px solid {BLUE}; border-left:4px solid {BLUE}; border-radius:0 9px 9px 0; padding:16px 20px; margin:10px 0 14px; user-select:none;">
        <div style="font-family:'Source Sans Pro',sans-serif; font-size:0.65rem; text-transform:uppercase; letter-spacing:1.8px; color:{LIGHT_BLUE}; -webkit-text-fill-color:{LIGHT_BLUE}; margin-bottom:7px; font-weight:700;">{label}</div>
        <div style="font-family:'Source Sans Pro',sans-serif; font-size:0.88rem; line-height:1.7; color:{TEXT}; -webkit-text-fill-color:{TEXT};">{content}</div>
    </div>""")

def formula_box(label, content):
    _html(f"""<div style="background:rgba(240,192,64,0.07); border:1px solid rgba(240,192,64,0.28); border-radius:9px; padding:16px 20px; margin:10px 0 14px; user-select:none;">
        <div style="font-family:'Source Sans Pro',sans-serif; font-size:0.65rem; text-transform:uppercase; letter-spacing:1.8px; color:{MUTED}; -webkit-text-fill-color:{MUTED}; margin-bottom:7px;">{label}</div>
        <div style="font-family:'JetBrains Mono',monospace; font-size:0.84rem; line-height:1.7; color:{HULL_AMBER}; -webkit-text-fill-color:{HULL_AMBER};">{content}</div>
    </div>""")

def insight_box(title, body, accent=LIGHT_BLUE):
    _html(f"""<div style="background:rgba(0,51,102,0.3); border:1px solid {accent}33; border-radius:9px; padding:16px 18px; margin:6px 0; user-select:none;">
        <div style="font-family:'Source Sans Pro',sans-serif; font-size:0.84rem; font-weight:600; color:{accent}; -webkit-text-fill-color:{accent}; margin-bottom:5px;">{title}</div>
        <div style="font-family:'Source Sans Pro',sans-serif; font-size:0.82rem; line-height:1.5; color:{MUTED}; -webkit-text-fill-color:{MUTED};">{body}</div>
    </div>""")

def warning_box(title, content):
    _html(f"""<div style="background:rgba(220,53,69,0.06); border:1px solid rgba(220,53,69,0.3); border-left:4px solid {RED}; border-radius:0 9px 9px 0; padding:16px 20px; margin:10px 0 14px; user-select:none;">
        <div style="font-family:'Source Sans Pro',sans-serif; font-size:0.78rem; font-weight:700; color:{RED}; -webkit-text-fill-color:{RED}; margin-bottom:5px;">{title}</div>
        <div style="font-family:'Source Sans Pro',sans-serif; font-size:0.85rem; line-height:1.6; color:{TEXT}; -webkit-text-fill-color:{TEXT};">{content}</div>
    </div>""")

def section_title(text):
    _html(f"""<div style="font-family:'Playfair Display',serif; color:{GOLD}; -webkit-text-fill-color:{GOLD}; font-size:1.2rem; margin:18px 0 6px; user-select:none;">{text}</div>""")

def sub_title(text):
    _html(f"""<div style="font-family:'Source Sans Pro',sans-serif; color:{LIGHT_BLUE}; -webkit-text-fill-color:{LIGHT_BLUE}; font-size:0.95rem; font-weight:600; margin:14px 0 6px; user-select:none;">{text}</div>""")

def mountain_footer():
    _html(f"""<div style="text-align:center; padding:28px 20px 10px; margin-top:20px; border-top:1px solid rgba(255,215,0,0.12); user-select:none;">
        <div style="font-family:'Playfair Display',serif; color:{GOLD}; -webkit-text-fill-color:{GOLD}; font-size:1rem; margin-bottom:6px;">⛰ The Mountain Path Academy</div>
        <div style="font-family:'Source Sans Pro',sans-serif; color:{MUTED}; -webkit-text-fill-color:{MUTED}; font-size:0.74rem; margin-bottom:4px;">Prof. V. Ravichandran — Visiting Faculty @ NMIMS Bangalore, BITS Pilani, RV University Bangalore, Goa Institute of Management</div>
        <div style="font-family:'Source Sans Pro',sans-serif; font-size:0.76rem;">
            <a href="{WEBSITE}" target="_blank" style="color:{GOLD}; -webkit-text-fill-color:{GOLD}; text-decoration:none;">themountainpathacademy.com</a> · <a href="{LINKEDIN}" target="_blank" style="color:{GOLD}; -webkit-text-fill-color:{GOLD}; text-decoration:none;">LinkedIn</a> · <a href="{GITHUB}" target="_blank" style="color:{GOLD}; -webkit-text-fill-color:{GOLD}; text-decoration:none;">GitHub</a>
        </div>
    </div>""")

def base_layout(title="", xaxis_title="", yaxis_title="", height=420):
    return go.Layout(
        title=dict(text=title, font=dict(family="Playfair Display, serif", size=18, color=GOLD), x=0.01, y=0.97),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor=PLOT_BG,
        font=dict(family="Source Sans Pro, sans-serif", color=TEXT), height=height,
        margin=dict(l=60, r=30, t=50, b=55),
        xaxis=dict(title=dict(text=xaxis_title, font=dict(color=LIGHT_BLUE, size=13)), gridcolor="rgba(255,255,255,0.05)", tickfont=dict(color=MUTED, size=11)),
        yaxis=dict(title=dict(text=yaxis_title, font=dict(color=LIGHT_BLUE, size=13)), gridcolor="rgba(255,255,255,0.05)", tickfont=dict(color=MUTED, size=11)),
        hoverlabel=dict(bgcolor=CARD_BG, font_size=12, font_family="JetBrains Mono", bordercolor=GOLD),
        legend=dict(bgcolor="rgba(17,34,64,0.85)", bordercolor="rgba(255,215,0,0.2)", borderwidth=1, font=dict(size=11, color=TEXT)),
    )


# ══════════════════════════════════════════════════════════
#  RENDER
# ══════════════════════════════════════════════════════════
mountain_header()

t1, t2, t3, t4, t5, t6, t7, t8, t9 = st.tabs([
    "📖 What Is FRTB?",
    "🏗 SA: Standardised Approach",
    "🎯 IMA: Internal Models",
    "🔬 NMRF & RFET",
    "📊 PLAT & Backtesting",
    "💰 DRC & RRAO",
    "🌍 Global Timelines",
    "🧮 SA Calculator",
    "📚 Glossary & Study Path",
])

# ══════════════════════════════════════════════════════════
# TAB 1: WHAT IS FRTB?
# ══════════════════════════════════════════════════════════
with t1:
    defn_box("Definition — Fundamental Review of the Trading Book (FRTB)",
        "The <b>FRTB</b> is a comprehensive set of regulatory standards issued by the <b>Basel Committee on Banking Supervision (BCBS)</b> "
        "that specifies <b>minimum capital requirements for market risk</b> in banks' trading portfolios. Finalized in January 2019 as "
        "<b>BCBS d457</b>, it replaces the Basel II.5 market risk framework with a more risk-sensitive, transparent, and consistent approach."
    )

    section_title("Why Was FRTB Needed?")
    _html(f"""<div style="font-family:'Source Sans Pro',sans-serif; color:{TEXT}; -webkit-text-fill-color:{TEXT}; font-size:0.88rem; line-height:1.65; margin:8px 0; user-select:none;">
        The 2007–2009 Global Financial Crisis exposed fundamental weaknesses in the Basel II.5 market risk framework:
    </div>""")

    c1, c2 = st.columns(2)
    with c1:
        insight_box("❌ Problem 1: Insufficient Tail Risk Capital",
            "Value-at-Risk (VaR) at 99% confidence failed to capture extreme losses beyond the threshold. VaR says nothing about how bad losses can get in the worst 1% of scenarios.", RED)
        insight_box("❌ Problem 3: Porous TB/BB Boundary",
            "Banks shifted positions between Trading Book (TB) and Banking Book (BB) to minimize capital — 'regulatory arbitrage'. FRTB imposes strict boundary rules with penalties for transfers.", RED)
        insight_box("❌ Problem 5: Model Risk",
            "Internal models were difficult for supervisors to validate, could be gamed, and produced inconsistent results across banks holding similar portfolios.", RED)
    with c2:
        insight_box("❌ Problem 2: One-Size-Fits-All Liquidity",
            "A uniform 10-day holding period ignored that some instruments (e.g., structured credit) take months to unwind in stressed markets.", RED)
        insight_box("❌ Problem 4: Inconsistent Capital Outcomes",
            "Different banks holding similar portfolios reported vastly different capital charges using internal models — undermining comparability and trust.", RED)
        insight_box("✅ FRTB's 5 Objectives",
            "1) Better risk sensitivity 2) Reduced model risk via desk-level approval 3) Clearer TB/BB boundary 4) Credible SA as fallback 5) Consistent outcomes across banks", GREEN)

    section_title("FRTB Architecture Overview")
    formula_box("Two Approaches — Both Required",
        "<b>Standardised Approach (SA)</b> = Sensitivities-Based Method (SBM) + Default Risk Charge (DRC) + Residual Risk Add-On (RRAO)"
        "<br><br>"
        "<b>Internal Models Approach (IMA)</b> = Expected Shortfall (ES) + IMA Default Risk Charge + Stressed ES for Non-Modellable Risk Factors (NMRFs)"
        "<br><br>"
        f"<span style='color:{LIGHT_BLUE};-webkit-text-fill-color:{LIGHT_BLUE};'>Key rule: Even banks using IMA must compute SA for ALL desks. SA serves as a floor and fallback.</span>"
    )

    section_title("Basel II.5 vs FRTB: What Changed?")
    comparison_data = pd.DataFrame({
        "Feature": ["Risk Measure", "Confidence Level", "Liquidity Horizon", "Model Approval", "Boundary", "SA Approach", "Tail Risk", "Desk-Level Tests"],
        "Basel II.5": ["VaR + Stressed VaR", "99%", "Uniform 10 days", "Bank-wide", "Flexible (arbitrageable)", "Simple, not risk-sensitive", "Incremental Risk Charge", "None"],
        "FRTB": ["Expected Shortfall (ES)", "97.5% (≈ 99% VaR for normal)", "5 liquidity horizons: 10–120 days", "Desk-level", "Strict with transfer penalties", "Sensitivity-based (SBM), highly granular", "NMRF + DRC + Curvature", "PLAT + Backtesting per desk"],
    })
    st.dataframe(comparison_data, use_container_width=True, hide_index=True, height=340)

    section_title("Timeline: From Basel I to FRTB")
    timeline_data = pd.DataFrame({
        "Year": ["1996", "2009", "May 2012", "Jan 2016", "Jan 2019", "Jan 2022", "2023–2028"],
        "Milestone": [
            "Basel I Market Risk Amendment — first VaR-based capital rules",
            "Basel II.5 — Stressed VaR, Incremental Risk Charge (IRC) added post-crisis",
            "BCBS publishes first FRTB consultative document",
            "BCBS d352 — First final FRTB standard published",
            "BCBS d457 — Final revised FRTB standard (current reference)",
            "Original Basel target for global implementation",
            "Phased adoption: Switzerland (2025), EU (2027), UK (2027), US (2025–2028)",
        ]
    })
    st.dataframe(timeline_data, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════
# TAB 2: SA
# ══════════════════════════════════════════════════════════
with t2:
    section_title("The Standardised Approach (SA) — Total Capital Formula")
    formula_box("SA Capital Requirement (BCBS d457, MAR 20)",
        "<b>C<sub>SA</sub> = C<sub>SBM</sub> + C<sub>DRC</sub> + C<sub>RRAO</sub></b>"
        "<br><br>"
        "Where:<br>"
        "&emsp;C<sub>SBM</sub> = Capital from the Sensitivities-Based Method (delta + vega + curvature across 7 risk classes)<br>"
        "&emsp;C<sub>DRC</sub> = Default Risk Charge (jump-to-default risk)<br>"
        "&emsp;C<sub>RRAO</sub> = Residual Risk Add-On (exotic/non-linear risk not captured by SBM)"
    )

    section_title("The 7 Risk Classes")
    rc_data = pd.DataFrame({
        "Risk Class": [
            "GIRR — General Interest Rate Risk",
            "CSR-NS — Credit Spread Risk (Non-Securitisation)",
            "CSR-Sec — Credit Spread Risk (Securitisation, non-CTP)",
            "CSR-CTP — Credit Spread Risk (Correlation Trading Portfolio)",
            "FX — Foreign Exchange Risk",
            "EQ — Equity Risk",
            "CM — Commodity Risk"
        ],
        "Key Risk Factors": [
            "Risk-free rates (10 tenors), inflation, cross-currency basis",
            "Issuer credit spreads (bonds, CDS) by sector/quality",
            "Securitised tranche spreads",
            "Correlation trading portfolio tranches",
            "FX spot rates, FX volatilities",
            "Equity spot prices, repo rates, dividend forecasts",
            "Commodity prices by type, grade, location, delivery"
        ],
        "Delta RW Range": ["110–160bp", "50–1200bp", "Higher", "Higher", "15%", "15–70%", "15–35%"],
    })
    st.dataframe(rc_data, use_container_width=True, hide_index=True)

    section_title("Three Risk Measures: Delta, Vega, Curvature")

    sub_title("1. Delta Risk Charge (Linear Risk)")
    formula_box("Delta Aggregation — Intra-Bucket",
        "WS<sub>k</sub> = RW<sub>k</sub> × s<sub>k</sub> &emsp;(weighted sensitivity for risk factor k)"
        "<br><br>"
        "K<sub>b</sub> = √ max(0, Σ<sub>k</sub> WS<sub>k</sub>² + Σ<sub>k</sub>Σ<sub>l≠k</sub> ρ<sub>kl</sub> · WS<sub>k</sub> · WS<sub>l</sub>)"
        "<br><br>"
        f"<span style='color:{LIGHT_BLUE};-webkit-text-fill-color:{LIGHT_BLUE};'>where ρ<sub>kl</sub> = intra-bucket correlation between risk factors k and l (prescribed by BCBS)</span>"
    )
    formula_box("Delta Aggregation — Inter-Bucket",
        "Delta Charge = √ max(0, Σ<sub>b</sub> K<sub>b</sub>² + Σ<sub>b</sub>Σ<sub>c≠b</sub> γ<sub>bc</sub> · S<sub>b</sub> · S<sub>c</sub>)"
        "<br><br>"
        f"<span style='color:{LIGHT_BLUE};-webkit-text-fill-color:{LIGHT_BLUE};'>where γ<sub>bc</sub> = inter-bucket correlation, S<sub>b</sub> = Σ<sub>k∈b</sub> WS<sub>k</sub> (capped at ±K<sub>b</sub>)</span>"
    )

    sub_title("2. Vega Risk Charge (Linear Implied Volatility Risk)")
    defn_box("Vega Risk",
        "Vega captures the sensitivity of option values to changes in implied volatility. "
        "It applies only to instruments with <b>optionality</b> (options, swaptions, caps/floors, callable bonds). "
        "The sensitivity is the change in value for a 1% shift in implied volatility, mapped to a matrix of "
        "<b>option maturity × underlying maturity</b>. Aggregation follows the same intra-bucket / inter-bucket framework as delta."
    )

    sub_title("3. Curvature Risk Charge (Non-Linear / Second-Order Risk)")
    formula_box("Curvature Risk — Per Risk Factor k",
        "CVR<sub>k</sub> = −min("
        "<br>&emsp;V<sub>i</sub>(x<sub>k</sub> + RW<sub>k</sub>) − V<sub>i</sub>(x<sub>k</sub>) − RW<sub>k</sub> · s<sub>ik</sub> &emsp;← upward shock net of delta,"
        "<br>&emsp;V<sub>i</sub>(x<sub>k</sub> − RW<sub>k</sub>) − V<sub>i</sub>(x<sub>k</sub>) + RW<sub>k</sub> · s<sub>ik</sub> &emsp;← downward shock net of delta"
        "<br>)"
        "<br><br>"
        f"<span style='color:{LIGHT_BLUE};-webkit-text-fill-color:{LIGHT_BLUE};'>Curvature applies ONLY to instruments with optionality. Aggregation uses SQUARED correlations (ρ<sub>kl</sub>²).</span>"
    )

    section_title("Three Correlation Scenarios")
    defn_box("Stress Correlation Scenarios (BCBS d457, MAR 21.5)",
        "All SBM calculations must be run <b>three times</b> with different correlation parameters:<br><br>"
        f"<b style='color:{GREEN};-webkit-text-fill-color:{GREEN};'>Medium (Base):</b> Prescribed correlations as-is<br>"
        f"<b style='color:{HULL_AMBER};-webkit-text-fill-color:{HULL_AMBER};'>Low:</b> All correlations × 0.75<br>"
        f"<b style='color:{RED};-webkit-text-fill-color:{RED};'>High:</b> All correlations × 1.25<br><br>"
        "C<sub>SBM</sub> = max(C<sub>low</sub>, C<sub>med</sub>, C<sub>high</sub>) — the worst-case scenario is taken."
    )

    section_title("GIRR Delta Risk Weights (BCBS d457)")
    girr_data = pd.DataFrame({
        "Tenor": ["0.25Y", "0.5Y", "1Y", "2Y", "3Y", "5Y", "10Y", "15Y", "20Y", "30Y"],
        "Risk Weight (bp)": [160, 160, 150, 130, 120, 110, 110, 110, 110, 110],
    })
    fig = go.Figure(layout=base_layout("GIRR Delta Risk Weights by Tenor", "Tenor", "Risk Weight (bp)"))
    fig.add_trace(go.Bar(x=girr_data["Tenor"], y=girr_data["Risk Weight (bp)"],
        marker=dict(color=GOLD, line=dict(color=BLUE, width=1.5)), text=girr_data["Risk Weight (bp)"],
        textposition="outside", textfont=dict(color=TEXT, size=11)))
    fig.update_yaxes(range=[0, 200])
    st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════
# TAB 3: IMA
# ══════════════════════════════════════════════════════════
with t3:
    section_title("Internal Models Approach (IMA) — Expected Shortfall Replaces VaR")

    defn_box("Definition — Expected Shortfall (ES)",
        "Expected Shortfall at confidence level α is the <b>expected loss conditional on the loss exceeding the VaR threshold</b>:<br><br>"
        "<b>ES<sub>α</sub> = E[−X | X ≤ −VaR<sub>α</sub>]</b><br><br>"
        "FRTB uses <b>α = 97.5%</b>, calibrated to be broadly equivalent to 99% VaR for normal distributions, "
        "but significantly more conservative for fat-tailed distributions.<br><br>"
        f"<span style='color:{LIGHT_BLUE};-webkit-text-fill-color:{LIGHT_BLUE};'>Key advantage: ES is a <b>coherent risk measure</b> (subadditive) — VaR is not. ES captures tail risk beyond the VaR threshold.</span>"
    )

    section_title("IMA Capital Formula")
    formula_box("IMA Total Capital (BCBS d457, MAR 33)",
        "C<sub>IMA</sub> = max(C<sub>ES,prev</sub> , m<sub>c</sub> × C<sub>ES,avg</sub>) + C<sub>DRC,IMA</sub> + Σ<sub>j</sub> C<sub>SES,j</sub>"
        "<br><br>"
        "Where:<br>"
        "&emsp;C<sub>ES,prev</sub> = Previous day's ES capital<br>"
        "&emsp;C<sub>ES,avg</sub> = 60-day weighted average ES capital<br>"
        "&emsp;m<sub>c</sub> = Multiplication factor (≥ 1.5), increased based on backtesting exceptions<br>"
        "&emsp;C<sub>DRC,IMA</sub> = Default Risk Charge under IMA (internal model-based)<br>"
        "&emsp;C<sub>SES,j</sub> = Stressed Expected Shortfall for each Non-Modellable Risk Factor (NMRF)"
    )

    section_title("Why ES Instead of VaR?")
    c1, c2 = st.columns(2)
    with c1:
        insight_box("VaR Limitations", "• Not subadditive (diversification can increase risk measure)\n• Ignores severity beyond the threshold\n• Easy to game with concentrated tail risk\n• Provided false comfort in 2008", RED)
    with c2:
        insight_box("ES Advantages", "• Coherent risk measure (subadditive)\n• Captures average tail loss, not just a threshold\n• Penalizes risk concentration in tails\n• More conservative for fat-tailed distributions", GREEN)

    # ES vs VaR visual
    np.random.seed(42)
    returns = np.concatenate([np.random.normal(-0.001, 0.015, 950), np.random.normal(-0.05, 0.03, 50)])
    returns = np.sort(returns)
    var_99 = -np.percentile(returns, 1)
    es_975 = -np.mean(returns[returns <= -np.percentile(returns, 2.5)])

    fig = go.Figure(layout=base_layout("VaR vs Expected Shortfall — Visualised", "Daily Return", "Frequency", height=380))
    fig.add_trace(go.Histogram(x=returns, nbinsx=80, marker_color=MID_BLUE, opacity=0.7, name="Return Distribution"))
    fig.add_shape(type="line", x0=-var_99, x1=-var_99, y0=0, y1=1, yref="paper", line=dict(color=GOLD, width=2, dash="dash"))
    fig.add_shape(type="line", x0=-es_975, x1=-es_975, y0=0, y1=1, yref="paper", line=dict(color=RED, width=2, dash="dot"))
    fig.add_annotation(x=-var_99, y=0.95, yref="paper", text=f"VaR 99% = {var_99:.3f}", showarrow=False, font=dict(color=GOLD, size=11))
    fig.add_annotation(x=-es_975, y=0.85, yref="paper", text=f"ES 97.5% = {es_975:.3f}", showarrow=False, font=dict(color=RED, size=11))
    st.plotly_chart(fig, use_container_width=True)

    section_title("Liquidity Horizons — A Major Innovation")
    defn_box("Differentiated Liquidity Horizons (BCBS d457, MAR 33.14)",
        "Instead of Basel II.5's uniform 10-day holding period, FRTB assigns risk factors to <b>5 liquidity horizon categories</b> based on how quickly they can be unwound in stressed markets."
    )
    lh_data = pd.DataFrame({
        "LH": ["LH1", "LH2", "LH3", "LH4", "LH5"],
        "Period (days)": [10, 20, 40, 60, 120],
        "Typical Risk Factors": [
            "Large-cap equities, G10 FX, liquid IR swaps",
            "Small-cap equities, investment-grade credit spreads",
            "High-yield credit, some commodities, EM FX",
            "Exotic rates, EM credit, illiquid FX pairs",
            "Securitisation spreads, bespoke/structured products"
        ]
    })
    st.dataframe(lh_data, use_container_width=True, hide_index=True)

    formula_box("Cascading ES Formula (Liquidity-Adjusted)",
        "ES = √ Σ<sub>j=1..5</sub> (ES<sub>j</sub>(reduced))² × (LH<sub>j</sub> − LH<sub>j−1</sub>) / 10"
        "<br><br>"
        f"<span style='color:{LIGHT_BLUE};-webkit-text-fill-color:{LIGHT_BLUE};'>ES<sub>j</sub>(reduced) uses only risk factors with liquidity horizon ≥ LH<sub>j</sub>. "
        "This 'cascading' structure ensures longer-horizon risks contribute more capital.</span>"
    )


# ══════════════════════════════════════════════════════════
# TAB 4: NMRF
# ══════════════════════════════════════════════════════════
with t4:
    section_title("Non-Modellable Risk Factors (NMRFs)")

    defn_box("Definition — NMRF (BCBS d457, MAR 33.16)",
        "A risk factor is <b>non-modellable</b> if it fails the <b>Risk Factor Eligibility Test (RFET)</b>. "
        "NMRFs receive a separate, more conservative capital treatment because the bank cannot reliably model their behaviour from market data."
    )

    section_title("Risk Factor Eligibility Test (RFET)")
    formula_box("RFET Criteria — A Risk Factor Is Modellable If:",
        "1. It has ≥ <b>24 Real Price Observations (RPOs)</b> in the past 12 months<br>"
        "2. There is <b>no gap exceeding 1 month</b> between any two consecutive observations<br>"
        "3. RPOs must be from <b>real, arms-length transactions</b> or <b>committed quotes</b> — not model-based or indicative<br><br>"
        f"<span style='color:{RED};-webkit-text-fill-color:{RED};'>If EITHER condition fails → the risk factor is classified as Non-Modellable (NMRF)</span>"
    )

    section_title("NMRF Capital Treatment")
    formula_box("Stressed Expected Shortfall (SES) for NMRFs",
        "Each NMRF receives a <b>Stressed Expected Shortfall (SES)</b>:<br>"
        "&emsp;• Computed at the 97.5% confidence level<br>"
        "&emsp;• Uses the worst-case 12-month stress window from the bank's history<br>"
        "&emsp;• Applied at the individual risk factor level<br><br>"
        "Aggregation (limited diversification):<br>"
        "&emsp;C<sub>NMRF</sub> = √(Σ<sub>j</sub> SES<sub>j</sub><sup>idio</sup>)² + √Σ<sub>k</sub> (SES<sub>k</sub><sup>systematic</sup>)²"
    )

    warning_box("⚠ NMRF Can Dominate Total Capital",
        "For banks trading illiquid or exotic instruments, NMRF capital can <b>exceed the ES capital</b>. "
        "This creates strong incentives to: source more RPOs from data vendors (S&P, Bloomberg, Refinitiv), "
        "reclassify risk factors to reduce NMRF count, or restructure trading books to avoid illiquid exposures."
    )

    section_title("Real Price Observation (RPO) Sources")
    rpo_data = pd.DataFrame({
        "Source Type": ["Executed Transactions", "Committed Quotes", "Third-Party Data Vendors", "Broker Quotes (firm)", "Indicative Quotes"],
        "Qualifies as RPO?": ["✅ Yes", "✅ Yes", "✅ Yes (if real)", "✅ Yes (if binding)", "❌ No"],
        "Examples": ["Trades executed on exchanges, OTC confirmed trades", "Two-way binding quotes from dealers",
                     "S&P FRTB Modellability (100M+ RPOs), Bloomberg BVAL", "Firm quotes from interdealer brokers",
                     "Screen prices without commitment, model-derived marks"],
    })
    st.dataframe(rpo_data, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════
# TAB 5: PLAT & BACKTESTING
# ══════════════════════════════════════════════════════════
with t5:
    section_title("P&L Attribution Test (PLAT)")

    defn_box("Purpose of PLAT (BCBS d457, MAR 32.12–32.20)",
        "The <b>P&L Attribution Test</b> ensures that a trading desk's risk model captures the <b>material drivers of its actual P&L</b>. "
        "It compares:<br><br>"
        "&emsp;<b>HPL</b> (Hypothetical P&L) = Actual desk P&L excluding new trades, fees, commissions, reserves<br>"
        "&emsp;<b>RTPL</b> (Risk-Theoretical P&L) = P&L predicted by the risk model using risk factor movements<br><br>"
        f"<span style='color:{LIGHT_BLUE};-webkit-text-fill-color:{LIGHT_BLUE};'>If HPL ≈ RTPL → the model captures the right risks. If they diverge → the model is missing important risk factors.</span>"
    )

    section_title("PLAT Test Metrics")
    formula_box("Two Statistical Tests — Applied Monthly",
        "1. <b>Spearman Rank Correlation</b> between HPL and RTPL time series<br>"
        "&emsp;Measures whether the model's P&L moves in the same direction as actual P&L<br><br>"
        "2. <b>Kolmogorov-Smirnov (KS) Test</b> statistic<br>"
        "&emsp;Measures the maximum distance between the cumulative distributions of HPL and RTPL"
    )

    section_title("Traffic Light Zones")
    c1, c2, c3 = st.columns(3)
    with c1:
        insight_box("🟢 GREEN Zone", "Spearman ρ ≥ 0.7 AND KS < 0.09\n\n→ IMA approved, no action required", GREEN)
    with c2:
        insight_box("🟡 AMBER Zone", "Spearman ρ: 0.6–0.7 OR KS: 0.09–0.12\n\n→ Capital surcharge applied to the desk", HULL_AMBER)
    with c3:
        insight_box("🔴 RED Zone", "Spearman ρ < 0.6 OR KS > 0.12\n\n→ Desk reverts to SA — loses IMA eligibility", RED)

    warning_box("PLAT Is Desk-Level, Not Bank-Level",
        "Unlike Basel II.5 where model approval was bank-wide, FRTB requires PLAT at the <b>individual trading desk level</b>. "
        "A single desk failing PLAT does not disqualify the entire bank — but that specific desk must use the Standardised Approach (SA)."
    )

    section_title("Backtesting Under FRTB")
    defn_box("Backtesting (BCBS d457, MAR 32.1–32.11)",
        "Backtesting compares the bank's <b>1-day VaR at 99%</b> against actual/hypothetical P&L outcomes over a <b>rolling 250-day window</b>. "
        "An 'exception' occurs when the actual loss exceeds the predicted VaR."
    )

    bt_data = pd.DataFrame({
        "Zone": ["🟢 GREEN", "🟡 AMBER", "🔴 RED"],
        "Exceptions (out of 250)": ["0–4", "5–9", "10+"],
        "Multiplier (m_c)": ["1.5 (minimum)", "1.5 + 0.1 × (n − 4)", "2.0 or desk reverts to SA"],
        "Interpretation": ["Model performing well", "Model may be underestimating risk", "Model seriously flawed"],
    })
    st.dataframe(bt_data, use_container_width=True, hide_index=True)

    section_title("Python: VaR/ES Backtesting")
    st.code("""
import numpy as np

def backtest_var(returns, var_series, window=250):
    exceptions = sum(1 for i in range(window, len(returns))
                     if -returns[i] > var_series[i])
    if exceptions <= 4:
        zone, mc = "GREEN", 1.5
    elif exceptions <= 9:
        zone, mc = "AMBER", 1.5 + 0.1 * (exceptions - 4)
    else:
        zone, mc = "RED", 2.0
    return {"exceptions": exceptions, "zone": zone, "multiplier": mc}
    """, language="python")


# ══════════════════════════════════════════════════════════
# TAB 6: DRC & RRAO
# ══════════════════════════════════════════════════════════
with t6:
    section_title("Default Risk Charge (DRC)")

    defn_box("DRC — Jump-to-Default Risk (BCBS d457, MAR 22)",
        "The DRC captures the risk of <b>sudden issuer default</b> — the event where a bond issuer or reference entity fails to meet obligations. "
        "Unlike credit spread risk (captured in SBM), DRC models the <b>binary event</b> of default itself."
    )

    formula_box("Jump-to-Default (JTD) Exposure",
        "JTD<sub>long</sub> = max(LGD × Notional + P&L, 0)"
        "<br><br>"
        "Where:<br>"
        "&emsp;<b>LGD</b> (Loss Given Default): 75% senior unsecured, 25% covered bonds, 100% equity<br>"
        "&emsp;<b>Notional</b>: Face value of the position<br>"
        "&emsp;<b>P&L</b>: Current mark-to-market profit or loss on the position"
    )

    section_title("DRC Risk Weights by Credit Quality")
    drc_data = pd.DataFrame({
        "Credit Quality": ["AAA", "AA", "A", "BBB", "BB", "B", "CCC", "Unrated", "Defaulted"],
        "Risk Weight": ["0.5%", "2%", "3%", "6%", "15%", "30%", "50%", "15%", "100%"],
    })
    fig = go.Figure(layout=base_layout("DRC Risk Weights by Credit Quality", "Credit Rating", "Risk Weight (%)", height=380))
    rw_vals = [0.5, 2, 3, 6, 15, 30, 50, 15, 100]
    colors = [GREEN if v <= 3 else (HULL_AMBER if v <= 15 else RED) for v in rw_vals]
    fig.add_trace(go.Bar(x=drc_data["Credit Quality"], y=rw_vals, marker_color=colors,
        text=[f"{v}%" for v in rw_vals], textposition="outside", textfont=dict(color=TEXT, size=11)))
    st.plotly_chart(fig, use_container_width=True)

    section_title("Residual Risk Add-On (RRAO)")
    defn_box("RRAO — Conservative Charge for Exotic Risk (BCBS d457, MAR 23)",
        "RRAO is a simple notional-based charge for instruments whose risk is <b>NOT adequately captured</b> by delta, vega, curvature, or DRC."
    )
    formula_box("RRAO Formula",
        "C<sub>RRAO</sub> = Σ<sub>i ∈ exotic</sub> <b>1.0%</b> × |Notional<sub>i</sub>| + Σ<sub>j ∈ other</sub> <b>0.1%</b> × |Notional<sub>j</sub>|"
        "<br><br>"
        f"<span style='color:{LIGHT_BLUE};-webkit-text-fill-color:{LIGHT_BLUE};'><b>Exotic</b>: gap risk, correlation risk, behavioral risk (e.g., prepayment models)</span><br>"
        f"<span style='color:{LIGHT_BLUE};-webkit-text-fill-color:{LIGHT_BLUE};'><b>Other</b>: instruments with non-linear payoffs not otherwise captured</span>"
    )


# ══════════════════════════════════════════════════════════
# TAB 7: GLOBAL TIMELINES
# ══════════════════════════════════════════════════════════
with t7:
    section_title("Global FRTB Implementation Status (as of mid-2025)")

    timeline_df = pd.DataFrame({
        "Jurisdiction": ["🇨🇭 Switzerland", "🇨🇦 Canada", "🇯🇵 Japan", "🇭🇰 Hong Kong", "🇸🇬 Singapore",
                         "🇪🇺 EU (CRR III)", "🇬🇧 UK (PRA)", "🇺🇸 United States"],
        "SA Go-Live": ["Jan 2025 ✅", "Mid 2024 ✅", "Mar 2024 ✅", "Jan 2025 ✅", "Jan 2025 ✅",
                       "Jan 2027 (delayed)", "Jan 2027 (delayed)", "Jul 2025 (phased)"],
        "IMA Go-Live": ["Jan 2025 ✅", "Mid 2024 ✅", "Mar 2024 ✅", "Jan 2025 ✅", "Jan 2025 ✅",
                        "Jan 2027 (delayed)", "TBD (~2028+)", "Jul 2028 (phased)"],
        "Key Details": [
            "FINMA confirmed on-time; reaffirmed June 2024",
            "OSFI finalized domestic rules on schedule",
            "JFSA implementation complete",
            "HKMA announced March 2024 go-live",
            "MAS aligned with BCBS timeline",
            "EC announced June 2025 delay from 2025 to 2027. CRR III (Reg. 2024/1623) adopted. Reporting from Q1 2025",
            "PRA CP17/25 (Jul 2025): SA Jan 2027; IMA delayed pending US clarity",
            "Basel III Endgame NPR (Jul 2023). 3-year phase-in. +63% market risk capital for G-SIBs"
        ]
    })
    st.dataframe(timeline_df, use_container_width=True, hide_index=True, height=360)

    # Visual timeline chart
    jurisdictions = ["Switzerland", "Canada", "Japan", "EU", "UK (SA)", "UK (IMA)", "US (SA)", "US (IMA)"]
    go_live_years = [2025.0, 2024.5, 2024.25, 2027.0, 2027.0, 2028.5, 2025.5, 2028.5]
    colors_tl = [GREEN, GREEN, GREEN, HULL_AMBER, HULL_AMBER, RED, HULL_AMBER, RED]

    fig = go.Figure(layout=base_layout("FRTB Go-Live Timeline by Jurisdiction", "", "Year", height=400))
    fig.add_trace(go.Bar(y=jurisdictions, x=go_live_years, orientation='h', marker_color=colors_tl,
        text=[f"{y:.0f}" if y == int(y) else f"H{int((y%1)*2+1)} {int(y)}" for y in go_live_years],
        textposition="outside", textfont=dict(color=TEXT, size=11)))
    fig.update_xaxes(range=[2024, 2029.5])
    fig.update_layout(yaxis=dict(autorange="reversed"))
    st.plotly_chart(fig, use_container_width=True)

    section_title("EU CRR III Specifics")
    defn_box("CRR III — Capital Requirements Regulation III (EU Regulation 2024/1623)",
        "• Renames SA as <b>ASA (Alternative Standardised Approach)</b> and IMA as <b>AIMA (Alternative Internal Models Approach)</b><br>"
        "• Reporting requirement for ASA started <b>Q1 2025</b> (even before binding Pillar 1 application)<br>"
        "• Binding capital requirements deferred to <b>1 January 2027</b> (EC decision, June 2025)<br>"
        "• Output floor phased in from 50% (2025) to 72.5% (2030)<br>"
        "• Banks seeking AIMA must apply through the ECB for <b>desk-level approval</b>"
    )

    section_title("UK PRA Specifics")
    defn_box("PRA CP17/25 — Basel 3.1 Adjustments (July 2025)",
        "• Original target was Jan 2025, delayed to <b>Jan 2027</b> (announced January 2025)<br>"
        "• Delay explicitly linked to US implementation uncertainty and competitiveness<br>"
        "• CP17/25 proposes SA proceeds in 2027; IMA elements may be delayed further<br>"
        "• Consultation period closes <b>September 2025</b>"
    )

    section_title("US Basel III Endgame")
    defn_box("US Fed / OCC / FDIC — Notice of Proposed Rulemaking (July 2023)",
        "• <b>Phased implementation:</b> July 2025 start → full compliance by July 2028<br>"
        "• US adds the <b>Global Market Shock (GMS)</b> stress test ON TOP of FRTB capital (potential double-counting)<br>"
        "• Estimated market risk capital increase: <b>+63% for G-SIBs</b><br>"
        "• Significant industry pushback; Fed has signalled potential re-calibration"
    )


# ══════════════════════════════════════════════════════════
# TAB 8: SA CALCULATOR
# ══════════════════════════════════════════════════════════
with t8:
    section_title("🧮 Interactive SA FX Delta Risk Charge Calculator")
    _html(f"""<div style="font-family:'Source Sans Pro',sans-serif; color:{MUTED}; -webkit-text-fill-color:{MUTED}; font-size:0.84rem; margin-bottom:14px; user-select:none;">
        Enter FX spot delta sensitivities for up to 6 currency pairs. The calculator applies BCBS d457 risk weights and inter-bucket correlations across all three scenarios.
    </div>""")

    rw_fx = st.slider("FX Delta Risk Weight (%)", 5.0, 30.0, 15.0, 0.5)
    gamma_base = st.slider("Inter-bucket correlation (γ) — Base", 0.0, 1.0, 0.60, 0.05)

    n_pairs = st.number_input("Number of currency pairs", 1, 6, 3)
    sensitivities = {}
    cols = st.columns(min(n_pairs, 3))
    pair_names = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "USD/CHF", "USD/CAD"]
    for i in range(n_pairs):
        with cols[i % 3]:
            sensitivities[pair_names[i]] = st.number_input(
                f"{pair_names[i]} Net Delta ($)", value=50000 if i == 0 else (-30000 if i == 1 else 20000),
                step=5000, key=f"fx_{i}")

    if st.button("Calculate FX Delta Charge", use_container_width=True):
        s_vals = np.array(list(sensitivities.values()))
        ws_vals = (rw_fx / 100) * s_vals
        n = len(ws_vals)

        results = {}
        for scenario, mult in [("Low", 0.75), ("Medium", 1.0), ("High", 1.25)]:
            gamma = gamma_base * mult
            sum_sq = np.sum(ws_vals ** 2)
            cross = 0
            for i in range(n):
                for j in range(n):
                    if i != j:
                        cross += gamma * ws_vals[i] * ws_vals[j]
            charge = np.sqrt(max(0, sum_sq + cross))
            results[scenario] = charge

        final_charge = max(results.values())

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Low Scenario", f"${results['Low']:,.0f}")
        m2.metric("Medium Scenario", f"${results['Medium']:,.0f}")
        m3.metric("High Scenario", f"${results['High']:,.0f}")
        m4.metric("Final Charge (max)", f"${final_charge:,.0f}")

        formula_box("Calculation Detail",
            f"Risk Weight = {rw_fx}% &emsp;|&emsp; γ (base) = {gamma_base:.2f}<br>"
            + "<br>".join(f"WS({p}) = {rw_fx}% × ${s:,.0f} = ${(rw_fx/100)*s:,.0f}" for p, s in sensitivities.items())
            + f"<br><br><b>FX Delta Charge = ${final_charge:,.0f}</b>"
        )


# ══════════════════════════════════════════════════════════
# TAB 9: GLOSSARY & STUDY PATH
# ══════════════════════════════════════════════════════════
with t9:
    section_title("Complete FRTB Glossary — All Abbreviations Expanded")

    glossary = [
        ("AIMA", "Alternative Internal Models Approach", "EU (CRR III) term for the IMA — the bank's own model-based approach to computing market risk capital"),
        ("ASA", "Alternative Standardised Approach", "EU (CRR III) term for the SA — the sensitivity-based regulatory approach"),
        ("BCBS", "Basel Committee on Banking Supervision", "The global standard-setter for bank prudential regulation, hosted by the Bank for International Settlements (BIS) in Basel, Switzerland"),
        ("CM", "Commodity Risk", "One of the 7 SA risk classes — covers commodity prices by type, grade, delivery location"),
        ("CRR III", "Capital Requirements Regulation III", "EU Regulation 2024/1623 implementing Basel III (including FRTB) in the European Union"),
        ("CSR-CTP", "Credit Spread Risk — Correlation Trading Portfolio", "SA risk class for securitisation tranches in the correlation trading portfolio"),
        ("CSR-NS", "Credit Spread Risk — Non-Securitisation", "SA risk class covering issuer credit spreads for bonds and CDS"),
        ("CSR-Sec", "Credit Spread Risk — Securitisation (non-CTP)", "SA risk class for securitised credit spread risk outside the CTP"),
        ("CVR", "Curvature Risk", "The non-linear risk charge per risk factor, capturing second-order (gamma) effects for options"),
        ("DRC", "Default Risk Charge", "Capital charge for jump-to-default risk — the binary event of issuer default"),
        ("EQ", "Equity Risk", "SA risk class covering equity spot prices, repo rates, and dividend forecasts"),
        ("ES", "Expected Shortfall", "Risk measure = expected loss conditional on exceeding VaR. Used at 97.5% confidence in FRTB IMA"),
        ("FDIC", "Federal Deposit Insurance Corporation", "US banking regulator (co-author of the US Basel III Endgame NPR)"),
        ("FRTB", "Fundamental Review of the Trading Book", "The BCBS framework for market risk capital, finalized Jan 2019 (d457)"),
        ("FX", "Foreign Exchange Risk", "SA risk class for FX spot rates and volatilities"),
        ("GIRR", "General Interest Rate Risk", "SA risk class for risk-free rates, inflation, and cross-currency basis"),
        ("GMS", "Global Market Shock", "US Dodd-Frank stress test for market risk (added to FRTB in the US)"),
        ("HPL", "Hypothetical P&L", "Actual desk P&L excluding new trades/fees — used in PLAT comparison"),
        ("IMA", "Internal Models Approach", "Bank-specific model approach for market risk capital using Expected Shortfall"),
        ("IRT", "Internal Risk Transfer", "Transfer of risk between the Trading Book and Banking Book (subject to strict rules)"),
        ("JTD", "Jump-to-Default", "The exposure at default used in the DRC calculation"),
        ("KS", "Kolmogorov-Smirnov Test", "Statistical test used in PLAT to compare HPL and RTPL distributions"),
        ("LGD", "Loss Given Default", "Fraction of exposure lost if default occurs (e.g., 75% for senior unsecured)"),
        ("LH", "Liquidity Horizon", "The assumed holding period for a risk factor (10, 20, 40, 60, or 120 days)"),
        ("NMRF", "Non-Modellable Risk Factor", "A risk factor that fails the RFET — receives conservative SES capital treatment"),
        ("NPR", "Notice of Proposed Rulemaking", "Formal US regulatory proposal (e.g., the Jul 2023 Basel III Endgame NPR)"),
        ("OCC", "Office of the Comptroller of the Currency", "US banking regulator (co-author of the US NPR)"),
        ("PLAT", "P&L Attribution Test", "Desk-level test comparing model-predicted P&L (RTPL) to actual P&L (HPL)"),
        ("PRA", "Prudential Regulation Authority", "UK banking regulator (part of the Bank of England)"),
        ("RFET", "Risk Factor Eligibility Test", "Test for classifying risk factors as modellable vs non-modellable (24 RPOs/year, no 1-month gap)"),
        ("RPO", "Real Price Observation", "A verifiable market data point (transaction, committed quote) used in the RFET"),
        ("RRAO", "Residual Risk Add-On", "Capital charge for exotic/residual risks not captured by SBM or DRC"),
        ("RTPL", "Risk-Theoretical P&L", "Model-predicted P&L from risk factor movements — used in PLAT comparison"),
        ("RW", "Risk Weight", "The prescribed percentage applied to net sensitivities in the SA calculation"),
        ("SA", "Standardised Approach", "The regulatory formula-based approach to market risk capital (SBM + DRC + RRAO)"),
        ("SBM", "Sensitivities-Based Method", "The core component of SA: delta + vega + curvature charges across 7 risk classes"),
        ("SES", "Stressed Expected Shortfall", "ES computed during the worst-case 12-month stress window — used for NMRFs"),
        ("TB", "Trading Book", "Instruments held with intent to trade — subject to market risk capital under FRTB"),
        ("BB", "Banking Book", "Instruments held to maturity or for lending — subject to credit risk capital"),
        ("VaR", "Value-at-Risk", "Legacy risk measure (99% quantile of loss distribution). Replaced by ES under FRTB IMA"),
    ]

    glossary_df = pd.DataFrame(glossary, columns=["Abbreviation", "Full Form", "Definition"])
    st.dataframe(glossary_df, use_container_width=True, hide_index=True, height=600)

    section_title("📋 Recommended Study Path")
    study_path = [
        ("1. Foundation", "Understand WHY FRTB exists — Basel II.5 weaknesses, 2008 crisis, 5 core objectives", "📖 Tab 1"),
        ("2. Architecture", "Learn the two approaches (SA and IMA) and how they relate (SA is always required)", "📖 Tab 1"),
        ("3. SA Mechanics", "Master SBM: delta → vega → curvature, 7 risk classes, 3 correlation scenarios", "🏗 Tab 2"),
        ("4. DRC & RRAO", "Learn jump-to-default risk (DRC) and residual risk charges (RRAO)", "💰 Tab 6"),
        ("5. IMA & ES", "Understand Expected Shortfall, liquidity horizons (LH1–LH5), cascading ES formula", "🎯 Tab 3"),
        ("6. NMRF & RFET", "Learn the Risk Factor Eligibility Test, RPO requirements, and SES treatment", "🔬 Tab 4"),
        ("7. PLAT & Backtesting", "Master desk-level approval tests — Spearman ρ, KS test, traffic light zones", "📊 Tab 5"),
        ("8. Hands-On", "Use the SA Calculator, work through the FX delta example, run Python backtesting", "🧮 Tab 8"),
        ("9. Jurisdictions", "Compare EU CRR III, UK PRA, US Basel III Endgame timelines and differences", "🌍 Tab 7"),
    ]
    study_df = pd.DataFrame(study_path, columns=["Step", "What to Learn", "App Tab"])
    st.dataframe(study_df, use_container_width=True, hide_index=True)

    section_title("📚 Key Reference Documents")
    refs = [
        ("BCBS d457 (Jan 2019)", "Minimum capital requirements for market risk — the definitive FRTB standard", "https://www.bis.org/bcbs/publ/d457.htm"),
        ("EU CRR III (2024/1623)", "EU regulation implementing Basel III including FRTB", "https://eur-lex.europa.eu"),
        ("UK PRA CP17/25 (Jul 2025)", "Latest UK consultation on FRTB adjustments", "https://www.bankofengland.co.uk"),
        ("US Basel III Endgame NPR", "Fed/OCC/FDIC proposed rule including FRTB for US banks", "https://www.federalregister.gov"),
        ("ICMA FRTB Page", "Comprehensive timeline and implementation tracker", "https://www.icmagroup.org"),
        ("Hull — Risk Management (Ch.16–17)", "Textbook coverage of market risk capital and FRTB", ""),
    ]
    for title, desc, url in refs:
        link = f" — <a href='{url}' target='_blank' style='color:{GOLD};-webkit-text-fill-color:{GOLD};text-decoration:none;'>{url}</a>" if url else ""
        _html(f"""<div style="font-family:'Source Sans Pro',sans-serif; font-size:0.84rem; color:{TEXT}; -webkit-text-fill-color:{TEXT}; margin:4px 0; padding:6px 0; border-bottom:1px solid rgba(255,255,255,0.04); user-select:none;">
            <b style="color:{GOLD};-webkit-text-fill-color:{GOLD};">{title}</b> — {desc}{link}
        </div>""")


# ══════════════════════════════════════════════════════════
# FOOTER
# ══════════════════════════════════════════════════════════
mountain_footer()
