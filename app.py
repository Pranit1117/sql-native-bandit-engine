import streamlit as st
import pymysql
import math
import random
import plotly.graph_objects as go
from datetime import datetime
import time
import html

# ===============================
# Page Configuration
# ===============================
st.set_page_config(
    page_title="SQL-Native Bandit Engine",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ===============================
# Custom CSS for Premium UI
# ===============================
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        padding: 2rem 3rem;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Title Styling */
    .main-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
        letter-spacing: -2px;
        animation: fadeInDown 0.8s ease-out;
    }
    
    .subtitle {
        text-align: center;
        color: #a0aec0;
        font-size: 1.1rem;
        font-weight: 400;
        margin-bottom: 3rem;
        animation: fadeInUp 0.8s ease-out;
    }
    
    /* Metric Cards */
    [data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    [data-testid="stMetricLabel"] {
        color: #cbd5e0;
        font-size: 0.9rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Glass Card Effect */
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        animation: fadeIn 1s ease-out;
        margin-bottom: 2rem;
    }
    
    /* Recommendation Card */
    .rec-card {
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%);
        backdrop-filter: blur(10px);
        border-radius: 24px;
        padding: 3rem;
        border: 2px solid rgba(102, 126, 234, 0.3);
        box-shadow: 0 20px 60px 0 rgba(102, 126, 234, 0.3);
        position: relative;
        overflow: hidden;
        animation: slideInUp 0.6s ease-out;
    }
    
    .rec-card::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(102, 126, 234, 0.1) 0%, transparent 70%);
        animation: pulse 3s ease-in-out infinite;
    }
    
    .rec-headline {
        font-size: 2.2rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 1.5rem;
        line-height: 1.3;
        position: relative;
        z-index: 1;
    }
    
    .rec-stats {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.5rem;
        margin-top: 2rem;
        position: relative;
        z-index: 1;
    }
    
    .rec-stat-item {
        background: rgba(255, 255, 255, 0.05);
        padding: 1rem 1.5rem;
        border-radius: 12px;
        border-left: 3px solid #667eea;
    }
    
    .rec-stat-label {
        color: #a0aec0;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.3rem;
    }
    
    .rec-stat-value {
        color: #ffffff;
        font-size: 1.5rem;
        font-weight: 700;
    }
    
    /* Button Styling */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 1rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        border-radius: 12px;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.6);
    }
    
    .stButton > button:active {
        transform: translateY(0);
    }
    
    /* Select Box */
    .stSelectbox {
        margin-bottom: 1rem;
    }
    
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.08) !important;
        border: 2px solid rgba(102, 126, 234, 0.4) !important;
        border-radius: 12px !important;
        font-size: 1.1rem !important;
        padding: 0.8rem 1rem !important;
        transition: all 0.3s ease;
    }
    
    .stSelectbox > div > div:hover {
        border-color: rgba(102, 126, 234, 0.6) !important;
        background: rgba(255, 255, 255, 0.12) !important;
    }
    
    .stSelectbox > div > div > div {
        color: white !important;
        font-weight: 500 !important;
    }
    
    .stSelectbox label {
        display: none !important;
    }
    
    /* Fix dropdown arrow */
    .stSelectbox svg {
        fill: #667eea !important;
    }
    
    /* Dropdown menu styling */
    [role="listbox"] {
        background: rgba(30, 30, 50, 0.95) !important;
        backdrop-filter: blur(10px);
        border: 2px solid rgba(102, 126, 234, 0.4) !important;
        border-radius: 12px !important;
    }
    
    [role="option"] {
        color: white !important;
        padding: 0.8rem 1rem !important;
        font-weight: 500 !important;
    }
    
    [role="option"]:hover {
        background: rgba(102, 126, 234, 0.3) !important;
    }
    
    [aria-selected="true"] {
        background: rgba(102, 126, 234, 0.4) !important;
    }
    
    /* Hide empty containers and fix spacing */
    .element-container:has(> .stMarkdown > div:empty) {
        display: none;
    }
    
    div[data-testid="stVerticalBlock"] > div:empty {
        display: none;
    }
    
    div[data-testid="column"] > div > div > div:empty {
        display: none;
    }
    
    /* Remove blank space before sections */
    .element-container:has(+ .element-container > div[data-testid="stVerticalBlock"]) {
        margin-bottom: 0 !important;
    }
    
    /* Remove default Streamlit padding/spacing */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1400px;
    }
    
    /* Glass card spacing */
    .glass-card {
        margin-bottom: 2rem;
    }
    
    .glass-card:empty {
        display: none;
    }
    
    /* Info Box */
    .info-box {
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.15) 0%, rgba(118, 75, 162, 0.15) 100%);
        border-left: 4px solid #667eea;
        padding: 1.5rem;
        border-radius: 12px;
        color: #cbd5e0;
        font-size: 1rem;
        line-height: 1.6;
    }
    
    .info-box strong {
        color: #ffffff;
        font-weight: 600;
    }
    
    /* Badge */
    .badge {
        display: inline-block;
        background: rgba(102, 126, 234, 0.2);
        color: #667eea;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        border: 1px solid rgba(102, 126, 234, 0.4);
    }
    
    /* Divider */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(102, 126, 234, 0.3), transparent);
        margin: 3rem 0;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInUp {
        from {
            opacity: 0;
            transform: translateY(50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes pulse {
        0%, 100% {
            transform: rotate(0deg) scale(1);
        }
        50% {
            transform: rotate(180deg) scale(1.1);
        }
    }
    
    /* Success Message */
    .success-message {
        background: linear-gradient(135deg, rgba(72, 187, 120, 0.2) 0%, rgba(56, 178, 172, 0.2) 100%);
        border-left: 4px solid #48bb78;
        padding: 1rem 1.5rem;
        border-radius: 12px;
        color: #68d391;
        font-weight: 600;
        animation: slideInUp 0.4s ease-out;
    }
    
    /* Context Badge */
    .context-badge {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.5rem 1.5rem;
        border-radius: 20px;
        font-weight: 600;
        display: inline-block;
        margin-top: 1rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    /* Metric Container Enhancement */
    [data-testid="metric-container"] {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    [data-testid="metric-container"]:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.3);
        border: 1px solid rgba(102, 126, 234, 0.3);
    }
    
    /* Section Headers */
    .section-header {
        font-size: 1.8rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 1.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .section-icon {
        font-size: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# ===============================
# Database Connection
# ===============================
def get_connection():
    return pymysql.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="root123",
        database="sql_bandit_engine",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True
    )

# ===============================
# Bandit Config
# ===============================
def get_bandit_config():
    query = """
    SELECT decay_lambda, base_epsilon, min_epsilon
    FROM bandit_config
    ORDER BY created_at DESC
    LIMIT 1;
    """
    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute(query)
        cfg = cursor.fetchone()
    conn.close()
    return cfg

# ===============================
# Contextual Thompson Sampling
# ===============================
def get_recommendation(context):
    cfg = get_bandit_config()

    query = """
    SELECT
        h.headline_id,
        h.text,
        b.alpha,
        b.beta,
        (b.alpha / (b.alpha + b.beta)) AS mean_ctr   -- 🔧 FIX: no ROUND
    FROM headlines h
    JOIN bandit_params b
        ON h.headline_id = b.headline_id
    WHERE b.context = %s;
    """

    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute(query, (context,))
        rows = cursor.fetchall()
    conn.close()

    if not rows:
        return None

    best = None
    best_score = -1

    for r in rows:
        uncertainty = math.sqrt(
            (r["alpha"] * r["beta"]) /
            ((r["alpha"] + r["beta"])**2 * (r["alpha"] + r["beta"] + 1))
        )

        epsilon = max(
            cfg["min_epsilon"],
            cfg["base_epsilon"] / math.sqrt(r["alpha"] + r["beta"])
        )

        sampled_score = r["mean_ctr"] + epsilon * uncertainty * random.random()

        if sampled_score > best_score:
            best_score = sampled_score
            best = r

    optimal_mean = max(r["mean_ctr"] for r in rows)
    regret = max(0.0, optimal_mean - best["mean_ctr"])   # 🔧 FIX

    return {
        "headline_id": best["headline_id"],
        "text": best["text"],
        "estimated_ctr": best["mean_ctr"],
        "confidence": best["alpha"] + best["beta"],
        "shown_mean": best["mean_ctr"],
        "optimal_mean": optimal_mean,
        "regret": regret
    }

# ===============================
# Log Impression + Regret
# ===============================
def log_impression(rec, context):
    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO impressions_log (
                headline_id,
                is_clicked,
                timestamp,
                context,
                shown_mean,
                optimal_mean,
                regret
            )
            VALUES (%s, 0, NOW(), %s, %s, %s, %s);
            """,
            (
                rec["headline_id"],
                context,
                rec["shown_mean"],
                rec["optimal_mean"],
                rec["regret"]
            )
        )
    conn.close()

# ===============================
# Metrics (Contextual)
# ===============================
def get_live_metrics(context):
    cfg = get_bandit_config()

    metrics_query = """
    SELECT
        COUNT(*) AS impressions,
        SUM(is_clicked) AS clicks,
        SUM(
            EXP(-%s * TIMESTAMPDIFF(MINUTE, timestamp, NOW()))
        ) AS decay_weight,
        SUM(regret) AS cumulative_regret
    FROM impressions_log
    WHERE context = %s;
    """

    best_query = """
    SELECT
        h.text,
        ROUND(b.alpha / (b.alpha + b.beta), 4) AS estimated_ctr,
        (b.alpha + b.beta) AS confidence
    FROM headlines h
    JOIN bandit_params b
        ON h.headline_id = b.headline_id
    WHERE b.context = %s
    ORDER BY estimated_ctr DESC
    LIMIT 1;
    """

    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute(metrics_query, (cfg["decay_lambda"], context))
        metrics = cursor.fetchone()

        cursor.execute(best_query, (context,))
        best = cursor.fetchone()
    conn.close()

    impressions = int(metrics["impressions"] or 0)
    clicks = int(metrics["clicks"] or 0)
    ctr = (clicks / impressions) if impressions else 0.0

    return {
        "impressions": impressions,
        "clicks": clicks,
        "ctr": ctr,
        "decay_weight": round(metrics.get("decay_weight") or 0, 2),
        "cumulative_regret": round(metrics.get("cumulative_regret") or 0, 6),
        "best_text": best["text"] if best else "N/A",
        "best_ctr": float(best["estimated_ctr"]) if best else 0,
        "confidence": int(best["confidence"]) if best else 0
    }

# ===============================
# UI Components
# ===============================

# Header
st.markdown('<h1 class="main-title">🧠 SQL-Native Bandit Engine</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Contextual Thompson Sampling • Real-time Regret Tracking • MySQL-Powered Intelligence</p>', unsafe_allow_html=True)

# ===============================
# Context Selector with Enhanced UI
# ===============================
st.markdown('<div class="glass-card">', unsafe_allow_html=True)

st.markdown('<div class="section-header"><span class="section-icon">🌍</span> Select Context</div>', unsafe_allow_html=True)

context_options = {
    "🌐 Global": "global",
    "🌅 Morning": "morning",
    "🌆 Evening": "evening",
    "📱 Mobile": "mobile",
    "💻 Desktop": "desktop"
}

selected_display = st.selectbox(
    "Choose your context",
    list(context_options.keys()),
    index=0,
    label_visibility="collapsed"
)
context = context_options[selected_display]

st.markdown(f'<div class="context-badge">Active Context: {selected_display}</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ===============================
# Metrics Dashboard
# ===============================
metrics = get_live_metrics(context)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown('<div class="section-header"><span class="section-icon">📊</span> Performance Metrics</div>', unsafe_allow_html=True)

c1, c2, c3, c4, c5 = st.columns(5)

with c1:
    st.metric("👁️ Impressions", f"{metrics['impressions']:,}")

with c2:
    st.metric("🖱️ Clicks", f"{metrics['clicks']:,}")

with c3:
    ctr_value = f"{metrics['ctr'] * 100:.2f}%"
    st.metric("📈 CTR", ctr_value)

with c4:
    st.metric("🎯 Confidence", f"{metrics['confidence']:,}")

with c5:
    regret_color = "🟢" if metrics["cumulative_regret"] < 0.1 else "🟡" if metrics["cumulative_regret"] < 0.5 else "🔴"
    st.metric(f"{regret_color} Regret", f"{metrics['cumulative_regret']:.4f}")

st.markdown(f'<p style="color: #a0aec0; text-align: center; margin-top: 1rem; font-size: 0.95rem;">⏳ Time-decay weight: <strong style="color: #667eea;">{metrics["decay_weight"]}</strong></p>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ===============================
# Recommendation Section
# ===============================
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown('<div class="section-header"><span class="section-icon">🎯</span> Generate Recommendation</div>', unsafe_allow_html=True)

if st.button("⚡ Generate Smart Recommendation"):
    with st.spinner('🔮 Running Thompson Sampling Algorithm...'):
        time.sleep(0.5)  # Brief pause for effect
        rec = get_recommendation(context)

        if rec:
            log_impression(rec, context)
            
            st.success("✨ Recommendation Successfully Generated")
            
            # Create a beautiful card using Streamlit columns
            st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%);
                    backdrop-filter: blur(10px);
                    border-radius: 24px;
                    padding: 2.5rem;
                    border: 2px solid rgba(102, 126, 234, 0.3);
                    box-shadow: 0 20px 60px 0 rgba(102, 126, 234, 0.3);
                    margin: 1.5rem 0;
                ">
                    <h2 style="
                        font-size: 2rem;
                        font-weight: 700;
                        color: #ffffff;
                        margin-bottom: 2rem;
                        line-height: 1.3;
                    ">"{html.escape(rec['text'])}"</h2>
                </div>
            """, unsafe_allow_html=True)
            
            # Stats in columns
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"""
                    <div style="
                        background: rgba(255, 255, 255, 0.05);
                        padding: 1.5rem;
                        border-radius: 12px;
                        border-left: 3px solid #667eea;
                        text-align: center;
                    ">
                        <p style="color: #a0aec0; font-size: 0.85rem; text-transform: uppercase; margin-bottom: 0.5rem;">Estimated CTR</p>
                        <p style="color: #ffffff; font-size: 1.8rem; font-weight: 700; margin: 0;">{rec['estimated_ctr'] * 100:.2f}%</p>
                    </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                    <div style="
                        background: rgba(255, 255, 255, 0.05);
                        padding: 1.5rem;
                        border-radius: 12px;
                        border-left: 3px solid #667eea;
                        text-align: center;
                    ">
                        <p style="color: #a0aec0; font-size: 0.85rem; text-transform: uppercase; margin-bottom: 0.5rem;">Confidence Score</p>
                        <p style="color: #ffffff; font-size: 1.8rem; font-weight: 700; margin: 0;">{rec['confidence']:,}</p>
                    </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                    <div style="
                        background: rgba(255, 255, 255, 0.05);
                        padding: 1.5rem;
                        border-radius: 12px;
                        border-left: 3px solid #667eea;
                        text-align: center;
                    ">
                        <p style="color: #a0aec0; font-size: 0.85rem; text-transform: uppercase; margin-bottom: 0.5rem;">Instant Regret</p>
                        <p style="color: #ffffff; font-size: 1.8rem; font-weight: 700; margin: 0;">{rec['regret']:.6f}</p>
                    </div>
                """, unsafe_allow_html=True)
            
            with col4:
                st.markdown(f"""
                    <div style="
                        background: rgba(255, 255, 255, 0.05);
                        padding: 1.5rem;
                        border-radius: 12px;
                        border-left: 3px solid #667eea;
                        text-align: center;
                    ">
                        <p style="color: #a0aec0; font-size: 0.85rem; text-transform: uppercase; margin-bottom: 0.5rem;">Context</p>
                        <p style="color: #ffffff; font-size: 1.8rem; font-weight: 700; margin: 0;">{html.escape(selected_display)}</p>
                    </div>
                """, unsafe_allow_html=True)
                
        else:
            st.warning("⚠️ No headlines available for this context")

st.markdown('</div>', unsafe_allow_html=True)

# ===============================
# Best Headline Section
# ===============================
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown('<div class="section-header"><span class="section-icon">🏆</span> Current Champion</div>', unsafe_allow_html=True)

# Escape HTML characters in the best headline text
safe_best_text = html.escape(metrics['best_text'])

st.markdown(
    f"""
    <div class="info-box">
        <div style="font-size: 1.3rem; margin-bottom: 1rem; color: #ffffff; font-weight: 600;">
            "{safe_best_text}"
        </div>
        <div style="display: flex; gap: 2rem; flex-wrap: wrap;">
            <div>
                <span style="color: #a0aec0;">Estimated CTR:</span>
                <strong style="color: #667eea; font-size: 1.2rem;"> {metrics['best_ctr'] * 100:.2f}%</strong>
            </div>
            <div>
                <span style="color: #a0aec0;">Confidence:</span>
                <strong style="color: #667eea; font-size: 1.2rem;"> {metrics['confidence']:,}</strong>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown('</div>', unsafe_allow_html=True)

# ===============================
# Footer Info
# ===============================
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    """
    <div style="text-align: center; color: #718096; font-size: 0.9rem; padding: 2rem 0;">
        <div style="margin-bottom: 1rem;">
            <span class="badge">Thompson Sampling</span>
            <span class="badge">Time-Decay Learning</span>
            <span class="badge">MySQL-Native</span>
            <span class="badge">Regret Minimization</span>
        </div>
        <p style="margin-top: 1.5rem;">
            Powered by contextual multi-armed bandits with Bayesian inference.<br>
            All learning logic executes inside MySQL. Streamlit provides the visualization layer.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
