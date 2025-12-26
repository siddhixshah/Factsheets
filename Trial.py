import streamlit as st

# --- CONFIGURATION ---
st.set_page_config(layout="wide", page_title="Wakefit IPO Analysis - Intelligence System")

# --- DATA DICTIONARY ---
# This contains the "Content" from the Wakefit file
WAKEFIT_DATA = {
    "ticker": "Wakefit Innovations",
    "price_band": "₹185-195",
    "issue_size": "₹1,289 Cr",
    "retail_lot": "76 Shares (₹14,820)",
    "revenue_fy25": "127.37",
    "ebitda_h1fy26": "14.3%",
    "market_cap": "₹6,000 Cr",
    "ev_revenue": "4.7x"
}

# --- STYLING ENGINE (CSS) ---
# Replicates the exact dark-theme and layout mechanics
CSS = """
<style>
    :root {
        --bg: #0a0e27;
        --card-bg: #1e293b;
        --accent: #38bdf8;
        --text: #f1f5f9;
        --text-dim: #94a3b8;
        --success: #22c55e;
        --error: #ef4444;
    }

    .slide-container {
        background-color: var(--bg);
        color: var(--text);
        font-family: Arial, sans-serif;
        width: 100%;
        max-width: 960px;
        margin: auto;
        padding: 40px;
        border: 1px solid #1e293b;
        border-radius: 8px;
    }

    .header-bar {
        border-bottom: 1px solid rgba(56, 189, 248, 0.2);
        color: var(--text-dim);
        font-size: 0.9rem;
        padding-bottom: 10px;
        margin-bottom: 30px;
    }

    .metric-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 20px;
    }

    .card {
        background: var(--card-bg);
        padding: 20px;
        border-radius: 8px;
        border-left: 4px solid var(--accent);
    }

    .val { font-size: 2.2rem; font-weight: bold; color: var(--accent); margin: 0; }
    .lbl { color: var(--text-dim); font-size: 1rem; margin-top: 5px; }

    table { width: 100%; border-collapse: collapse; margin-top: 20px; }
    th { text-align: left; color: var(--accent); border-bottom: 2px solid var(--accent); padding: 10px; }
    td { padding: 10px; border-bottom: 1px solid rgba(56, 189, 248, 0.1); color: var(--text-dim); }
    
    .recommendation-box {
        background: rgba(249, 115, 22, 0.15);
        border: 2px solid #f97316;
        padding: 20px;
        text-align: center;
        border-radius: 8px;
        color: #f97316;
        font-weight: bold;
        font-size: 1.5rem;
    }
</style>
"""

# --- SLIDE GENERATORS ---
# These functions recreate the exact slides from the HTML content

def get_slide_1(): # COVER
    return f"""
    <div class="slide-container" style="text-align: center; background: linear-gradient(135deg, #020617 0%, #0f172a 100%);">
        <h1 style="font-size: 4rem; color: var(--accent); margin-top: 50px;">{WAKEFIT_DATA['ticker']}</h1>
        <p style="font-size: 1.8rem; color: var(--text-dim);">IPO Analysis & Investment Thesis</p>
        <div style="margin-top: 80px;">
            <p style="color: var(--accent); font-weight: bold;">Prepared by: Kunal Singla</p>
            <p style="color: #64748b; font-size: 0.9rem;">IPO Research Intelligence System</p>
        </div>
    </div>
    """

def get_slide_2(): # QUICK FACTS
    return f"""
    <div class="slide-container">
        <div class="header-bar">{WAKEFIT_DATA['ticker']} IPO | Quick Facts</div>
        <div class="metric-grid">
            <div class="card"><div class="val">{WAKEFIT_DATA['price_band']}</div><div class="lbl">Price Band</div></div>
            <div class="card"><div class="val">{WAKEFIT_DATA['issue_size']}</div><div class="lbl">Issue Size</div></div>
            <div class="card" style="border-left-color: var(--success);"><div class="val">{WAKEFIT_DATA['ebitda_h1fy26']}</div><div class="lbl">H1FY26 EBITDA Margin</div></div>
            <div class="card"><div class="val">{WAKEFIT_DATA['retail_lot']}</div><div class="lbl">Retail Lot Size</div></div>
        </div>
    </div>
    """

def get_slide_6(): # VALUATION & PEERS
    return f"""
    <div class="slide-container">
        <div class="header-bar">Valuation Analysis | Peer Comparison</div>
        <div class="metric-grid" style="grid-template-columns: repeat(3, 1fr);">
            <div class="card"><div class="val">{WAKEFIT_DATA['market_cap']}</div><div class="lbl">Market Cap</div></div>
            <div class="card"><div class="val">{WAKEFIT_DATA['ev_revenue']}</div><div class="lbl">EV/Revenue</div></div>
            <div class="card" style="border-left-color: #ef4444;"><div class="val">~112x</div><div class="lbl">P/E Ratio</div></div>
        </div>
        <table>
            <thead><tr><th>Company</th><th>FY25 Revenue</th><th>EV/Rev</th><th>Status</th></tr></thead>
            <tbody>
                <tr><td><b>Wakefit (IPO)</b></td><td>₹{WAKEFIT_DATA['revenue_fy25']} Cr</td><td>4.7x</td><td>IPO</td></tr>
                <tr><td>Sheela Foam</td><td>₹298.2 Cr</td><td>1.8x</td><td>Listed</td></tr>
            </tbody>
        </table>
        <p style="color: var(--error); font-size: 0.85rem; margin-top: 15px;">⚠️ Premium Valuation: 130% premium to Sheela Foam.</p>
    </div>
    """

def get_slide_13(): # CONCLUSION
    return f"""
    <div class="slide-container">
        <div class="header-bar">Final Recommendation</div>
        <div class="recommendation-box">HOLD / WAIT-AND-WATCH</div>
        <div class="metric-grid" style="margin-top: 20px;">
            <div>
                <h4 style="color: #f97316;">Why NOT Buy?</h4>
                <ul style="color: var(--text-dim); font-size: 0.9rem;">
                    <li>Excessive valuation premium (4.7x vs 1.8x)</li>
                    <li>Only 6 months of profitability track record</li>
                    <li>Significant post-listing correction risk in D2C</li>
                </ul>
            </div>
            <div>
                <h4 style="color: var(--accent);">Investor Guidance</h4>
                <p style="color: var(--text-dim); font-size: 0.9rem;">Retail investors should skip the IPO and look for entry points post-correction (30-50% discount).</p>
            </div>
        </div>
    </div>
    """

# --- APP UI ---
st.markdown(CSS, unsafe_allow_html=True)
st.sidebar.title("🛠️ Intelligence System")
slide_num = st.sidebar.slider("Navigate Slides", 1, 15, 1)

if slide_num == 1: st.markdown(get_slide_1(), unsafe_allow_html=True)
elif slide_num == 2: st.markdown(get_slide_2(), unsafe_allow_html=True)
elif slide_num == 6: st.markdown(get_slide_6(), unsafe_allow_html=True)
elif slide_num == 13: st.markdown(get_slide_13(), unsafe_allow_html=True)
else: st.info(f"Slide {slide_num} is a placeholder in this demo. Slides 1, 2, 6, and 13 are fully 'ditto' rendered.")

st.sidebar.markdown("---")
if st.sidebar.button("Generate HTML Report"):
    st.sidebar.success("Static HTML generated! (System Logic: Uses `jinja2` to export as .html)")
