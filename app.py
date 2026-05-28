"""
India Travel AI Agent  —  Streamlit UI
Run:  streamlit run app.py
"""

import streamlit as st
import random
from datetime import date, timedelta
from agent import (
    run_agent,
    detect_provider,
    search_tourist_places,
    find_hotels,
    compare_prices,
    PLACES,
)

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="India Travel AI Agent",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600;700&display=swap');

/* ═══════════════════════════════════════════
   BASE — Gradient background (full page)
═══════════════════════════════════════════ */
html, body { font-family: 'Inter', sans-serif; }

.stApp {
    background: linear-gradient(145deg, #0f0c29 0%, #302b63 45%, #24243e 100%) !important;
    min-height: 100vh;
}
section.main > div,
.main .block-container {
    background: transparent !important;
    padding-top: 1.5rem !important;
}

/* Frosted glass panel for main content */
.block-container {
    background: rgba(255,255,255,0.04) !important;
    backdrop-filter: blur(2px);
    border-radius: 20px;
}

/* ═══════════════════════════════════════════
   SIDEBAR — Deep navy with gold accents
═══════════════════════════════════════════ */
[data-testid="stSidebar"],
[data-testid="stSidebarContent"],
section[data-testid="stSidebar"] > div,
section[data-testid="stSidebar"] > div > div {
    background: linear-gradient(180deg, #1a1a2e 0%, #16213e 60%, #0f3460 100%) !important;
}
[data-testid="stSidebar"] *  { color: #d4c5f9 !important; }
[data-testid="stSidebar"] h3 { 
    color: #f5c842 !important; 
    font-family: 'Playfair Display', serif !important;
    font-size: 1.25rem !important;
    font-weight: 800 !important;
    letter-spacing: 0.5px;
    text-shadow: 0 0 20px rgba(245,200,66,0.4);
}
[data-testid="stSidebar"] strong { color: #f5c842 !important; }
[data-testid="stSidebar"] label { color: #a89ec9 !important; font-weight: 600 !important; }
[data-testid="stSidebar"] p    { color: #a89ec9 !important; }
[data-testid="stSidebar"] hr  { border-color: rgba(245,200,66,0.25) !important; }

/* Sidebar inputs */
[data-testid="stSidebar"] input,
[data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] > div {
    background: rgba(255,255,255,0.08) !important;
    color: #fff !important;
    border: 1px solid rgba(245,200,66,0.3) !important;
    border-radius: 8px !important;
}

/* Sidebar quick-explore buttons */
[data-testid="stSidebar"] .stButton > button {
    background: rgba(245,200,66,0.12) !important;
    color: #f5c842 !important;
    border: 1px solid rgba(245,200,66,0.35) !important;
    border-radius: 8px !important;
    font-size: 0.76rem !important;
    font-weight: 600 !important;
    padding: 0.3rem 0.5rem !important;
    transition: all 0.2s !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: #f5c842 !important;
    color: #1a1a2e !important;
    border-color: #f5c842 !important;
    box-shadow: 0 4px 15px rgba(245,200,66,0.4) !important;
}

/* ═══════════════════════════════════════════
   TYPOGRAPHY — Bold & styled headings
═══════════════════════════════════════════ */
h1, h2, h3, h4 {
    font-family: 'Playfair Display', serif !important;
    font-weight: 800 !important;
    color: #ffffff !important;
    letter-spacing: -0.3px;
}
h4 { font-size: 1.1rem !important; }

/* Streamlit native markdown headings in main area */
.stMarkdown h4, .stMarkdown strong {
    color: #f5c842 !important;
    font-weight: 700 !important;
}

/* ═══════════════════════════════════════════
   HERO BANNER
═══════════════════════════════════════════ */
.hero {
    background: linear-gradient(135deg, rgba(245,200,66,0.15) 0%, rgba(99,58,255,0.2) 100%);
    border: 1px solid rgba(245,200,66,0.35);
    border-radius: 20px;
    padding: 2rem 2.5rem;
    margin-bottom: 1.6rem;
    display: flex;
    align-items: center;
    gap: 1.6rem;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3), inset 0 1px 0 rgba(255,255,255,0.1);
}
.hero-flag { font-size: 3.5rem; line-height: 1; filter: drop-shadow(0 4px 8px rgba(0,0,0,0.3)); }
.hero h1 {
    color: #ffffff !important;
    font-size: 2.2rem;
    margin: 0;
    font-weight: 800;
    letter-spacing: -0.5px;
    text-shadow: 0 2px 20px rgba(245,200,66,0.3);
}
.hero p {
    color: #a89ec9;
    margin: 0.4rem 0 0;
    font-size: 0.92rem;
    font-weight: 500;
}

/* ═══════════════════════════════════════════
   STEP PILLS
═══════════════════════════════════════════ */
.steps-row { display: flex; gap: 0.6rem; flex-wrap: wrap; margin-bottom: 1.4rem; }
.step-pill {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 999px;
    padding: 0.35rem 1rem;
    font-size: 0.8rem;
    font-weight: 600;
    color: #a89ec9;
    display: flex; align-items: center; gap: 0.4rem;
    letter-spacing: 0.3px;
}
.step-pill.active {
    background: linear-gradient(135deg, #f5c842, #f0953a);
    border-color: transparent;
    color: #1a1a2e;
    box-shadow: 0 4px 12px rgba(245,200,66,0.35);
    font-weight: 700;
}

/* ═══════════════════════════════════════════
   CHAT BUBBLES
═══════════════════════════════════════════ */
.bubble-user {
    background: linear-gradient(135deg, #f5c842, #f0953a);
    color: #1a1a2e;
    font-weight: 600;
    padding: 0.85rem 1.2rem;
    border-radius: 18px 18px 4px 18px;
    margin: 0.5rem 0 0.5rem 15%;
    font-size: 0.92rem;
    line-height: 1.55;
    box-shadow: 0 4px 16px rgba(245,200,66,0.3);
}
.bubble-agent {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.15);
    color: #e8e0ff;
    padding: 0.85rem 1.2rem;
    border-radius: 18px 18px 18px 4px;
    margin: 0.5rem 15% 0.5rem 0;
    font-size: 0.92rem;
    line-height: 1.6;
    box-shadow: 0 4px 20px rgba(0,0,0,0.2);
}
.bubble-agent strong { color: #f5c842 !important; font-weight: 700; }

/* ═══════════════════════════════════════════
   CARDS
═══════════════════════════════════════════ */
.card {
    background: rgba(255,255,255,0.07);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.14);
    border-radius: 16px;
    padding: 1.1rem 1.3rem;
    margin-bottom: 0.85rem;
    transition: all 0.25s;
}
.card:hover {
    background: rgba(255,255,255,0.11);
    border-color: rgba(245,200,66,0.4);
    box-shadow: 0 8px 30px rgba(0,0,0,0.25);
    transform: translateY(-2px);
}
.card-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.15rem;
    font-weight: 800;
    color: #ffffff !important;
    margin-bottom: 0.25rem;
    text-shadow: 0 1px 4px rgba(0,0,0,0.3);
}
.card-meta  { font-size: 0.78rem; color: #9b8ec4; margin-bottom: 0.4rem; font-weight: 500; }
.card-desc  { font-size: 0.87rem; color: #c4b8e8; margin-bottom: 0.55rem; line-height: 1.5; }
.tag {
    display: inline-block;
    background: rgba(245,200,66,0.15);
    border: 1px solid rgba(245,200,66,0.3);
    border-radius: 6px;
    padding: 0.15rem 0.6rem;
    font-size: 0.75rem;
    color: #f5c842;
    font-weight: 600;
    margin-right: 0.3rem;
}
.price-tag { color: #5eead4; font-weight: 700; font-size: 0.9rem; }
.hotel-stars { color: #f5c842; letter-spacing: 2px; font-size: 1rem; }

/* ═══════════════════════════════════════════
   PRICE TABLE
═══════════════════════════════════════════ */
.price-row {
    display: flex; justify-content: space-between; align-items: center;
    padding: 0.75rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.08);
    font-size: 0.9rem;
}
.price-row:last-child { border-bottom: none; }
.price-row .mode  { font-weight: 700; color: #e8e0ff; font-size: 0.95rem; }
.price-row .amt   { font-weight: 800; color: #5eead4; font-size: 1.05rem; }
.price-row .prov  { color: #8a7eb8; font-size: 0.76rem; margin-top: 0.1rem; }
.best-value {
    background: linear-gradient(135deg, #5eead4, #38bdf8);
    border-radius: 6px;
    padding: 0.1rem 0.5rem;
    font-size: 0.7rem;
    color: #0f0c29;
    font-weight: 800;
    margin-left: 0.4rem;
}

/* ═══════════════════════════════════════════
   BOOKING CARD
═══════════════════════════════════════════ */
.booking-card {
    background: linear-gradient(135deg, rgba(245,200,66,0.1) 0%, rgba(99,58,255,0.15) 100%);
    border: 1px solid rgba(245,200,66,0.4);
    border-radius: 18px;
    padding: 1.5rem 1.7rem;
    color: #e8e0ff;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}
.booking-card h3 {
    font-family: 'Playfair Display', serif !important;
    color: #f5c842 !important;
    margin-top: 0;
    font-size: 1.4rem !important;
    font-weight: 800 !important;
    text-shadow: 0 0 20px rgba(245,200,66,0.3);
}
.booking-row {
    display: flex; justify-content: space-between;
    padding: 0.4rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.07);
    font-size: 0.88rem;
}
.booking-row:last-child { border: none; }
.booking-row .label { color: #9b8ec4; font-weight: 500; }
.booking-row .value { color: #e8e0ff; font-weight: 600; }
.total-row { margin-top: 0.6rem; padding-top: 0.6rem; border-top: 1px solid rgba(245,200,66,0.3) !important; }
.total-row .value { color: #f5c842 !important; font-size: 1.25rem !important; font-weight: 800 !important; }

/* ═══════════════════════════════════════════
   BUTTONS (main area)
═══════════════════════════════════════════ */
section.main .stButton > button,
.main .stButton > button {
    background: linear-gradient(135deg, #f5c842 0%, #f0953a 100%) !important;
    color: #1a1a2e !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    font-size: 0.88rem !important;
    padding: 0.6rem 1.5rem !important;
    font-family: 'Inter', sans-serif !important;
    transition: all 0.2s !important;
    box-shadow: 0 4px 15px rgba(245,200,66,0.3) !important;
    letter-spacing: 0.3px !important;
}
section.main .stButton > button:hover,
.main .stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(245,200,66,0.5) !important;
}

/* ═══════════════════════════════════════════
   INPUTS & SELECTS
═══════════════════════════════════════════ */
.stTextInput > div > div > input,
input[type="text"], input[type="password"] {
    background: rgba(255,255,255,0.09) !important;
    border: 1.5px solid rgba(255,255,255,0.2) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    font-family: 'Inter', sans-serif !important;
    padding: 0.6rem 1rem !important;
    font-weight: 500 !important;
}
.stTextInput > div > div > input:focus {
    border-color: rgba(245,200,66,0.6) !important;
    box-shadow: 0 0 0 3px rgba(245,200,66,0.15) !important;
}
.stTextInput > div > div > input::placeholder { color: #7a6e9e !important; }
.stSelectbox > div > div { border-radius: 10px !important; }

/* Caption / small text */
.stMarkdown p, p { color: #c4b8e8 !important; }
.stCaption, .stCaption p, caption { color: #9b8ec4 !important; }

/* ═══════════════════════════════════════════
   TABS
═══════════════════════════════════════════ */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.3rem;
    background: rgba(255,255,255,0.04) !important;
    border-radius: 12px 12px 0 0;
    padding: 0.3rem 0.3rem 0 !important;
}
.stTabs [data-baseweb="tab"] {
    background: rgba(255,255,255,0.06) !important;
    border-radius: 8px 8px 0 0 !important;
    font-weight: 600 !important;
    color: #9b8ec4 !important;
    font-size: 0.82rem !important;
    letter-spacing: 0.3px !important;
    transition: all 0.2s !important;
}
.stTabs [data-baseweb="tab"]:hover {
    background: rgba(245,200,66,0.12) !important;
    color: #f5c842 !important;
}
.stTabs [data-baseweb="tab"][aria-selected="true"],
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #f5c842, #f0953a) !important;
    color: #1a1a2e !important;
    font-weight: 700 !important;
    box-shadow: 0 -2px 10px rgba(245,200,66,0.3) !important;
}
.stTabs [data-baseweb="tab-panel"] {
    background: rgba(255,255,255,0.04) !important;
    border-radius: 0 0 12px 12px;
    padding: 1rem !important;
    border: 1px solid rgba(255,255,255,0.08);
    border-top: none;
}

/* ═══════════════════════════════════════════
   ALERTS & MISC
═══════════════════════════════════════════ */
hr { border-color: rgba(255,255,255,0.1) !important; }

.stInfo, [data-testid="stNotification"] {
    background: rgba(99,58,255,0.15) !important;
    border: 1px solid rgba(99,58,255,0.4) !important;
    border-radius: 10px !important;
    color: #c4b8e8 !important;
}
.stSuccess {
    background: rgba(94,234,212,0.12) !important;
    border: 1px solid rgba(94,234,212,0.35) !important;
    color: #5eead4 !important;
    border-radius: 10px !important;
}
.stWarning {
    background: rgba(245,200,66,0.12) !important;
    border: 1px solid rgba(245,200,66,0.35) !important;
    color: #f5c842 !important;
    border-radius: 10px !important;
}

/* Section label "Compare travel options", "Find hotels" etc */
.stMarkdown strong { color: #f5c842 !important; font-weight: 700 !important; }

/* Confirmation banner */
.confirm-banner {
    background: linear-gradient(135deg, rgba(94,234,212,0.1), rgba(56,189,248,0.1));
    border: 1.5px solid rgba(94,234,212,0.4);
    border-radius: 16px;
    padding: 1.3rem 1.5rem;
    margin-top: 1rem;
    font-size: 0.92rem;
    color: #5eead4;
}
.confirm-banner h4 {
    margin: 0 0 0.5rem;
    font-family: 'Playfair Display', serif;
    font-size: 1.25rem;
    font-weight: 800;
    color: #5eead4 !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: rgba(255,255,255,0.05); }
::-webkit-scrollbar-thumb { background: rgba(245,200,66,0.35); border-radius: 3px; }

/* Clickable place cards */
a .card-link, .card-link {
    cursor: pointer;
    transition: all 0.25s ease !important;
}
a:hover .card-link, .card-link:hover {
    border-color: rgba(245,200,66,0.7) !important;
    background: rgba(245,200,66,0.08) !important;
    transform: translateY(-3px) !important;
    box-shadow: 0 12px 35px rgba(245,200,66,0.2) !important;
}
a { text-decoration: none !important; }
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
defaults = {
    "messages":   [],
    "booking":    {},
    "confirmed":  False,
    "ref":        "",
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🇮🇳 India Travel Agent")
    st.markdown("---")

    st.markdown("**AI Provider**")
    provider_choice = st.selectbox(
        "",
        ["Demo Mode (no key needed)", "Groq  (FREE)", "Mistral  (FREE)", "OpenAI"],
        label_visibility="collapsed",
        key="provider_select"
    )

    api_key  = ""
    provider = None

    if provider_choice == "Groq  (FREE)":
        st.markdown("**Groq API Key**")
        st.caption("Get free key: console.groq.com")
        api_key  = st.text_input("", type="password", placeholder="gsk_...", label_visibility="collapsed", key="groq_key")
        provider = "groq"
        if api_key:
            st.success("Groq AI Active – llama-3.3-70b")
        else:
            st.warning("Enter Groq key to enable AI mode")

    elif provider_choice == "Mistral  (FREE)":
        st.markdown("**Mistral API Key**")
        st.caption("Get free key: console.mistral.ai")
        api_key  = st.text_input("", type="password", placeholder="32-char hex...", label_visibility="collapsed", key="mistral_key")
        provider = "mistral"
        if api_key:
            st.success("Mistral AI Active – mistral-small")
        else:
            st.warning("Enter Mistral key to enable AI mode")

    elif provider_choice == "OpenAI":
        st.markdown("**OpenAI API Key**")
        st.caption("Get key: platform.openai.com")
        api_key  = st.text_input("", type="password", placeholder="sk-...", label_visibility="collapsed", key="openai_key")
        provider = "openai"
        if api_key:
            st.success("OpenAI Active – gpt-4o-mini")
        else:
            st.warning("Enter OpenAI key to enable AI mode")

    else:
        st.info("Demo Mode active – no key needed")

    st.markdown("---")

    st.markdown("**📅 Trip Details**")
    today     = date.today()
    checkin   = st.date_input("Check-in",  today + timedelta(days=7))
    checkout  = st.date_input("Check-out", today + timedelta(days=10))
    guests    = st.number_input("Guests", 1, 12, 2)
    budget    = st.selectbox("Budget", [
        "Budget (₹1k–3k/night)",
        "Mid-range (₹3k–8k/night)",
        "Luxury (₹8k+/night)",
    ])
    st.markdown("---")

    st.markdown("**⚡ Quick Explore**")
    states = list(PLACES.keys())
    cols   = st.columns(2)
    for i, state in enumerate(states):
        if cols[i % 2].button(state, key=f"qs_{state}"):
            st.session_state.messages.append({"role": "user", "content": f"Best places to visit in {state}"})
            st.rerun()
    st.markdown("---")

    if st.button("🗑️  Clear conversation"):
        st.session_state.messages  = []
        st.session_state.booking   = {}
        st.session_state.confirmed = False
        st.rerun()

# ── Trip context dict ─────────────────────────────────────────────────────────
trip = {
    "checkin":  str(checkin),
    "checkout": str(checkout),
    "guests":   guests,
    "budget":   budget,
    "nights":   max((checkout - checkin).days, 1),
}

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-flag">🇮🇳</div>
    <div>
        <h1>India Travel AI Agent</h1>
        <p>Search places &nbsp;·&nbsp; Compare prices &nbsp;·&nbsp; Find & book hotels &nbsp;·&nbsp; Pay manually</p>
    </div>
</div>
""", unsafe_allow_html=True)

# Agent workflow steps
st.markdown("""
<div class="steps-row">
  <div class="step-pill active">🔍 Search Places</div>
  <div class="step-pill active">💰 Compare Prices</div>
  <div class="step-pill active">🏨 Find Hotels</div>
  <div class="step-pill active">📋 Booking Summary</div>
  <div class="step-pill">💳 Manual Payment</div>
</div>
""", unsafe_allow_html=True)

# ── Two-column layout ─────────────────────────────────────────────────────────
left, right = st.columns([5, 4], gap="large")

# ════════════════════════════════════════════════════════════════
# LEFT — CHAT
# ════════════════════════════════════════════════════════════════
with left:
    st.markdown("#### 💬 Chat with your Agent")

    # Welcome
    if not st.session_state.messages:
        st.markdown("""
        <div class="bubble-agent">
            🙏 <strong>Namaste! I'm your India Travel AI Agent.</strong><br><br>
            Ask me anything about planning your India trip:
            <ul style="margin:0.4rem 0 0; padding-left:1.2rem;">
                <li>Best tourist places in any state</li>
                <li>Flight vs train vs bus prices</li>
                <li>Hotels by city and budget</li>
                <li>Full itinerary suggestions</li>
            </ul>
            <br>Or use the <strong>tabs on the right</strong> to explore visually.
        </div>
        """, unsafe_allow_html=True)

    # History
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f'<div class="bubble-user">🧑 {msg["content"]}</div>', unsafe_allow_html=True)
        else:
            content = msg["content"].replace("\n", "<br>")
            st.markdown(f'<div class="bubble-agent">🤖 {content}</div>', unsafe_allow_html=True)

    # Input form
    with st.form("chat_form", clear_on_submit=True):
        cols_inp = st.columns([5, 1])
        user_input = cols_inp[0].text_input(
            "Your question", placeholder='e.g. "Best places in Kerala in winter"',
            label_visibility="collapsed"
        )
        send = cols_inp[1].form_submit_button("Send ✈️")

    if send and user_input.strip():
        st.session_state.messages.append({"role": "user", "content": user_input.strip()})
        with st.spinner("Agent thinking…"):
            reply = run_agent(user_input.strip(), provider if api_key else None, api_key if api_key else None, trip)
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()

# ════════════════════════════════════════════════════════════════
# RIGHT — TABS
# ════════════════════════════════════════════════════════════════
with right:
    tab_places, tab_hotels, tab_prices, tab_booking = st.tabs([
        "🗺️ Places", "🏨 Hotels", "💰 Prices", "📋 Booking"
    ])

    # ── PLACES TAB ────────────────────────────────────────────────────────────
    with tab_places:
        st.markdown("**Explore top destinations**")
        dest = st.selectbox("Select a state / region", list(PLACES.keys()), key="dest_sel")
        if st.button("🔍  Search Places", key="btn_places"):
            st.session_state["_places_results"] = search_tourist_places(dest)
            st.session_state["_places_dest"]    = dest

        results   = st.session_state.get("_places_results", [])
        dest_name = st.session_state.get("_places_dest", "")

        if results:
            st.caption(f"Showing {len(results)} top places in {dest_name}")

            # ── INTERACTIVE MAP ────────────────────────────────────────────
            try:
                import folium
                from streamlit_folium import st_folium
                import math

                # User location input for distance calculation
                st.markdown("**📍 Your Starting Location** *(for distance calculation)*")
                col_u1, col_u2 = st.columns(2)
                user_lat = col_u1.number_input("Your Latitude",  value=28.6139, format="%.4f", key="user_lat")
                user_lng = col_u2.number_input("Your Longitude", value=77.2090, format="%.4f", key="user_lng")
                st.caption("Default: New Delhi. Change to your city coordinates.")

                # Haversine distance formula
                def haversine(lat1, lng1, lat2, lng2):
                    R = 6371
                    dlat = math.radians(lat2 - lat1)
                    dlng = math.radians(lng2 - lng1)
                    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1))*math.cos(math.radians(lat2))*math.sin(dlng/2)**2
                    return round(R * 2 * math.asin(math.sqrt(a)), 0)

                # Center map on state
                valid = [p for p in results if p.get("lat")]
                if valid:
                    center_lat = sum(p["lat"] for p in valid) / len(valid)
                    center_lng = sum(p["lng"] for p in valid) / len(valid)
                else:
                    center_lat, center_lng = 20.5937, 78.9629

                m = folium.Map(
                    location=[center_lat, center_lng],
                    zoom_start=7,
                    tiles="CartoDB dark_matter",
                )

                # Add user marker
                folium.Marker(
                    location=[user_lat, user_lng],
                    popup=folium.Popup("<b>📍 Your Location</b>", max_width=180),
                    tooltip="Your Location",
                    icon=folium.Icon(color="blue", icon="home", prefix="fa"),
                ).add_to(m)

                # Add place markers with distance + direction link
                for p in valid:
                    dist_km = haversine(user_lat, user_lng, p["lat"], p["lng"])
                    gmaps_dir = (
                        f"https://www.google.com/maps/dir/{user_lat},{user_lng}/{p['lat']},{p['lng']}"
                    )
                    gmaps_place = (
                        f"https://www.google.com/maps/search/{p['name'].replace(' ','+')}+India"
                    )
                    popup_html = f"""
                    <div style="font-family:Arial,sans-serif;min-width:200px;">
                        <b style="font-size:14px;">📍 {p['name']}</b><br>
                        <span style="color:#f5a623;">{'⭐'*round(p['rating'])} {p['rating']}/5</span><br>
                        <span style="color:#555;font-size:12px;">{p['desc']}</span><br><br>
                        <b style="color:#2ecc71;">📏 {dist_km:,.0f} km from you</b><br>
                        <span style="color:#888;font-size:11px;">💰 {p['cost']} &nbsp;|&nbsp; 🌤️ {p['best_time']}</span><br><br>
                        <a href="{gmaps_dir}" target="_blank"
                           style="background:#4285F4;color:#fff;padding:4px 10px;border-radius:4px;
                           text-decoration:none;font-size:12px;font-weight:bold;margin-right:4px;">
                           🗺️ Get Directions</a>
                        <a href="{gmaps_place}" target="_blank"
                           style="background:#34a853;color:#fff;padding:4px 10px;border-radius:4px;
                           text-decoration:none;font-size:12px;font-weight:bold;">
                           📌 View on Map</a>
                    </div>
                    """
                    # Draw line from user to place
                    folium.PolyLine(
                        locations=[[user_lat, user_lng], [p["lat"], p["lng"]]],
                        color="#f5c842", weight=1.5, opacity=0.4, dash_array="6",
                    ).add_to(m)

                    folium.Marker(
                        location=[p["lat"], p["lng"]],
                        popup=folium.Popup(popup_html, max_width=280),
                        tooltip=f"📍 {p['name']}  |  {dist_km:,.0f} km away",
                        icon=folium.Icon(color="orange", icon="map-marker", prefix="fa"),
                    ).add_to(m)

                st.markdown("**🗺️ Interactive Map** *(click any marker for details + directions)*")
                st_folium(m, width=None, height=420, returned_objects=[])

            except ImportError:
                st.warning("Map libraries not installed. Run: `pip install folium streamlit-folium`")

            st.markdown("---")

            # ── PLACE CARDS with distance ─────────────────────────────────
            import streamlit.components.v1 as components
            import math

            def hav(la1, ln1, la2, ln2):
                R = 6371
                dl = math.radians(la2 - la1)
                dn = math.radians(ln2 - ln1)
                a  = math.sin(dl/2)**2 + math.cos(math.radians(la1)) * math.cos(math.radians(la2)) * math.sin(dn/2)**2
                return round(R * 2 * math.asin(math.sqrt(a)), 0)

            user_lat_v = st.session_state.get("user_lat", 28.6139)
            user_lng_v = st.session_state.get("user_lng", 77.2090)

            cards_html = """
            <style>
              @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
              * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Inter', sans-serif; }
              .card {
                background: rgba(255,255,255,0.07);
                border: 1px solid rgba(255,255,255,0.14);
                border-radius: 16px;
                padding: 1rem 1.2rem;
                margin-bottom: 0.85rem;
                cursor: pointer;
                transition: all 0.25s ease;
              }
              .card:hover {
                background: rgba(255,255,255,0.12);
                border-color: rgba(245,200,66,0.5);
                transform: translateY(-2px);
                box-shadow: 0 8px 30px rgba(245,200,66,0.15);
              }
              .card-title {
                font-size: 1.05rem; font-weight: 800;
                color: #ffffff; margin-bottom: 0.3rem;
                display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 0.4rem;
              }
              .card-title-left { display: flex; align-items: center; gap: 0.5rem; flex-wrap: wrap; }
              .book-badge {
                font-size: 0.68rem; font-weight: 700;
                background: linear-gradient(135deg,#f5c842,#f0953a);
                color: #1a1a2e; padding: 0.2rem 0.6rem;
                border-radius: 20px; white-space: nowrap;
              }
              .dist-badge {
                font-size: 0.7rem; font-weight: 700;
                background: rgba(94,234,212,0.15);
                border: 1px solid rgba(94,234,212,0.4);
                color: #5eead4; padding: 0.15rem 0.55rem;
                border-radius: 20px; white-space: nowrap;
              }
              .card-meta  { font-size: 0.78rem; color: #9b8ec4; margin: 0.2rem 0 0.4rem; }
              .card-desc  { font-size: 0.85rem; color: #c4b8e8; margin-bottom: 0.5rem; line-height: 1.5; }
              .tag {
                display: inline-block;
                background: rgba(245,200,66,0.12);
                border: 1px solid rgba(245,200,66,0.3);
                border-radius: 6px; padding: 0.12rem 0.5rem;
                font-size: 0.73rem; color: #f5c842; font-weight: 600;
                margin-right: 0.3rem; margin-bottom: 0.4rem;
              }
              .btn-row { margin-top: 0.65rem; display: flex; gap: 0.45rem; flex-wrap: wrap; }
              .btn {
                font-size: 0.71rem; padding: 0.25rem 0.7rem;
                border-radius: 20px; font-weight: 600;
                text-decoration: none; display: inline-block;
                transition: opacity 0.15s;
              }
              .btn:hover { opacity: 0.8; }
              .btn-dir  { background:rgba(66,133,244,0.18);  border:1px solid rgba(66,133,244,0.45);  color:#7ab4f5; }
              .btn-mmt  { background:rgba(245,200,66,0.18);  border:1px solid rgba(245,200,66,0.45);  color:#f5c842; }
              .btn-wiki { background:rgba(94,234,212,0.12);  border:1px solid rgba(94,234,212,0.4);   color:#5eead4; }
              .btn-goog { background:rgba(255,255,255,0.08); border:1px solid rgba(255,255,255,0.2);  color:#c4b8e8; }
            </style>
            """

            for p in results:
                stars     = "⭐" * round(p["rating"])
                name_enc  = p['name'].replace(' ', '%20')
                name_plus = p['name'].replace(' ', '+')
                wiki_name = p['name'].replace(' ', '_')
                mmt_url    = f"https://www.makemytrip.com/holidays-india/search?search={name_enc}"
                wiki_url   = f"https://en.wikipedia.org/wiki/{wiki_name}"
                google_url = f"https://www.google.com/search?q={name_plus}+India+tourist+place"
                gmaps_dir  = (f"https://www.google.com/maps/dir/{user_lat_v},{user_lng_v}/{p['lat']},{p['lng']}"
                              if p.get("lat") else google_url)

                dist_html = ""
                if p.get("lat"):
                    d = hav(user_lat_v, user_lng_v, p["lat"], p["lng"])
                    dist_html = f'<span class="dist-badge">📏 {d:,.0f} km</span>'

                cards_html += f"""
                <div class="card" onclick="window.open('{mmt_url}','_blank')">
                  <div class="card-title">
                    <div class="card-title-left">
                      📍 {p['name']}
                      {dist_html}
                    </div>
                    <span class="book-badge">🔗 Book ↗</span>
                  </div>
                  <div class="card-meta">{stars} {p['rating']}/5</div>
                  <div class="card-desc">{p['desc']}</div>
                  <span class="tag">💰 {p['cost']}</span>
                  <span class="tag">🌤️ {p['best_time']}</span>
                  <div class="btn-row" onclick="event.stopPropagation()">
                    <a class="btn btn-dir"  href="{gmaps_dir}"  target="_blank">🗺️ Directions</a>
                    <a class="btn btn-mmt"  href="{mmt_url}"    target="_blank">✈️ MakeMyTrip</a>
                    <a class="btn btn-wiki" href="{wiki_url}"   target="_blank">📖 Wikipedia</a>
                    <a class="btn btn-goog" href="{google_url}" target="_blank">🔍 Google</a>
                  </div>
                </div>
                """

            st.components.v1.html(cards_html, height=len(results) * 230, scrolling=False)

    # ── HOTELS TAB ────────────────────────────────────────────────────────────
    with tab_hotels:
        st.markdown("**Find hotels in any city**")
        hotel_city = st.text_input("City", "Jaipur", key="hotel_city")
        max_price  = st.slider("Max price / night (₹)", 800, 20000, 5000, 200, key="hotel_budget")

        if st.button("🏨  Search Hotels", key="btn_hotels"):
            st.session_state["_hotel_results"] = find_hotels(hotel_city, max_price)
            st.session_state["_hotel_city"]    = hotel_city

        hotel_list = st.session_state.get("_hotel_results", [])
        h_city     = st.session_state.get("_hotel_city", "")
        if hotel_list:
            st.caption(f"Found {len(hotel_list)} hotels in {h_city} under ₹{max_price:,}")
            for h in hotel_list:
                stars_str = "★" * h["stars"] + "☆" * (5 - h["stars"])
                col_a, col_b = st.columns([3, 1])
                with col_a:
                    st.markdown(f"""
                    <div class="card">
                        <div class="card-title">🏨 {h['name']}</div>
                        <div class="hotel-stars">{stars_str}</div>
                        <div class="card-meta">{h.get('type','')} · {h['address']}</div>
                        <div class="card-desc">{h['amenities']}</div>
                        <span class="price-tag">₹{h['price']:,} / night</span>
                    </div>
                    """, unsafe_allow_html=True)
                with col_b:
                    if st.button("Select", key=f"sel_{h['name']}"):
                        nights = trip["nights"]
                        st.session_state.booking = {
                            "hotel":    h["name"],
                            "type":     h.get("type", ""),
                            "stars":    h["stars"],
                            "city":     h_city,
                            "address":  h["address"],
                            "price":    h["price"],
                            "checkin":  trip["checkin"],
                            "checkout": trip["checkout"],
                            "nights":   nights,
                            "guests":   trip["guests"],
                            "total":    h["price"] * nights,
                        }
                        st.session_state.confirmed = False
                        st.success(f"✅ {h['name']} selected! Open the Booking tab.")

    # ── PRICES TAB ────────────────────────────────────────────────────────────
    with tab_prices:
        st.markdown("**Compare travel options**")
        col_o, col_d = st.columns(2)
        origin = col_o.text_input("From", "Delhi",  key="price_origin")
        dest2  = col_d.text_input("To",   "Jaipur", key="price_dest")

        if st.button("💰  Compare Prices", key="btn_prices"):
            st.session_state["_price_results"] = compare_prices(origin, dest2)
            st.session_state["_price_route"]   = (origin, dest2)

        price_list = st.session_state.get("_price_results", [])
        route      = st.session_state.get("_price_route", ("", ""))
        if price_list:
            cheapest = min(price_list, key=lambda x: x["price"])
            st.caption(f"Price comparison: {route[0]} → {route[1]}")
            st.markdown('<div class="card">', unsafe_allow_html=True)
            for o in price_list:
                badge = '<span class="best-value">Best Value</span>' if o == cheapest else ''
                st.markdown(f"""
                <div class="price-row">
                    <div>
                        <div class="mode">{o['mode']} {badge}</div>
                        <div class="prov">{o['provider']}  ·  ⏱ {o['duration']}</div>
                    </div>
                    <div class="amt">₹{o['price']:,}</div>
                </div>
                """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
            st.caption("Prices are indicative. Book via MakeMyTrip · IRCTC · redBus · Goibibo")

    # ── BOOKING TAB ───────────────────────────────────────────────────────────
    with tab_booking:
        b = st.session_state.booking
        if not b:
            st.info("No hotel selected yet. Go to the Hotels tab to search and choose a hotel.")
        else:
            st.markdown("**Booking Summary**")
            st.markdown(f"""
            <div class="booking-card">
                <h3>📋 Booking Details</h3>
                <div class="booking-row"><span class="label">🏨 Hotel</span><span class="value">{b['hotel']}</span></div>
                <div class="booking-row"><span class="label">⭐ Category</span><span class="value">{'★'*b['stars']} {b['type']}</span></div>
                <div class="booking-row"><span class="label">📍 Location</span><span class="value">{b['address']}</span></div>
                <div class="booking-row"><span class="label">📅 Check-in</span><span class="value">{b['checkin']}</span></div>
                <div class="booking-row"><span class="label">📅 Check-out</span><span class="value">{b['checkout']}</span></div>
                <div class="booking-row"><span class="label">🌙 Nights</span><span class="value">{b['nights']}</span></div>
                <div class="booking-row"><span class="label">👥 Guests</span><span class="value">{b['guests']}</span></div>
                <div class="booking-row"><span class="label">💰 Rate / night</span><span class="value">₹{b['price']:,}</span></div>
                <div class="booking-row total-row"><span class="label">Total Amount</span><span class="value">₹{b['total']:,}</span></div>
            </div>
            """, unsafe_allow_html=True)

            if not st.session_state.confirmed:
                st.markdown("---")
                st.markdown("**Guest Details**")
                g_name  = st.text_input("Full Name",  key="g_name")
                g_email = st.text_input("Email",      key="g_email")
                g_phone = st.text_input("Phone",      key="g_phone")
                g_req   = st.text_area ("Special Requests (optional)", height=70, key="g_req")

                st.info("💳 Payment is **manual** — after confirming, you pay directly on the hotel's website or booking portal (MakeMyTrip, Booking.com, etc.)")

                if st.button("✅  Confirm Booking"):
                    if g_name.strip() and g_email.strip():
                        ref = f"ITA-{random.randint(10000,99999)}"
                        st.session_state.ref       = ref
                        st.session_state.confirmed = True
                        # add to chat
                        msg = (f"✅ Booking confirmed for **{b['hotel']}** in {b['city']}!\n"
                               f"📅 {b['checkin']} → {b['checkout']}  |  "
                               f"Total: ₹{b['total']:,}  |  Ref: `{ref}`\n"
                               f"Please complete payment directly with the hotel.")
                        st.session_state.messages.append({"role": "assistant", "content": msg})
                        st.rerun()
                    else:
                        st.warning("Please fill in your name and email.")

            else:
                ref = st.session_state.ref
                st.markdown(f"""
                <div class="confirm-banner">
                    <h4>🎉 Booking Confirmed!</h4>
                    <strong>Reference number: <code>{ref}</code></strong><br><br>
                    <strong>Next steps:</strong>
                    <ol style="margin:0.5rem 0 0; padding-left:1.2rem;">
                        <li>Save your reference number: <code>{ref}</code></li>
                        <li>Visit the hotel's website or a booking portal</li>
                        <li>Enter your dates and complete payment manually</li>
                        <li>Show confirmation at check-in</li>
                    </ol>
                </div>
                """, unsafe_allow_html=True)
                if st.button("🔄  Start New Booking"):
                    st.session_state.booking   = {}
                    st.session_state.confirmed = False
                    st.rerun()

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<p style='text-align:center;color:#B0A898;font-size:0.78rem;'>"
    "🇮🇳 India Travel AI Agent &nbsp;·&nbsp; Built with Python · LangChain · Streamlit &nbsp;·&nbsp; Demo Version"
    "</p>",
    unsafe_allow_html=True,
)