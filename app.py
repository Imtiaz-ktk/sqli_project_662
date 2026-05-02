import streamlit as st

# --- PAGE CONFIG ---
st.set_page_config(page_title="SQLi Security Lab", layout="wide")

# --- CUSTOM CSS (From your HTML) ---
st.markdown("""
<style>
    /* Main Background */
    .stApp {
        background: #0f172a;
    }
    
    .header {
        text-align: center;
        margin-top: 25px;
        margin-bottom: 30px;
    }

    .glow-title {
        font-size: 36px;
        font-weight: bold;
        letter-spacing: 3px;
        color: #22c55e;
        text-shadow: 0 0 10px #22c55e, 0 0 20px #16a34a;
        font-family: Arial, sans-serif;
    }

    .section-title {
        text-align: center;
        margin-top: 40px;
        color: #94a3b8;
        font-weight: bold;
        font-size: 22px;
        font-family: Arial, sans-serif;
    }

    /* GRID CONTAINER */
    .grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 20px;
        padding: 20px;
        max-width: 1200px;
        margin: auto;
    }

    /* CARD STYLE */
    .card {
        background: #1e293b;
        padding: 20px;
        border-radius: 14px;
        text-decoration: none !important;
        color: white !important;
        transition: 0.3s;
        position: relative;
        box-shadow: 0 0 10px rgba(0,0,0,0.3);
        display: block;
        cursor: pointer;
    }

    .card:hover {
        transform: translateY(-5px);
        background: #334155;
    }

    .title {
        font-size: 18px;
        font-weight: bold;
    }

    .desc {
        font-size: 13px;
        color: #94a3b8;
        margin-top: 8px;
    }

    /* SEVERITY BADGES */
    .badge {
        position: absolute;
        top: 15px;
        right: 15px;
        padding: 4px 10px;
        border-radius: 8px;
        font-size: 11px;
        font-weight: bold;
    }

    .low { background: #22c55e; }
    .medium { background: #facc15; color: #000; }
    .high { background: #f97316; }
    .critical { background: #ef4444; }

    /* CATEGORY COLORS */
    .vulnerable { border-left: 5px solid #ef4444; }
    .firewall { border-left: 5px solid #facc15; }
    .secure { border-left: 5px solid #22c55e; }
</style>
""", unsafe_allow_html=True)

# --- NAVIGATION LOGIC ---
if 'page' not in st.session_state:
    st.session_state.page = 'home'

def go_to(page_name):
    st.session_state.page = page_name

# --- HELPER TO RENDER CARDS ---
def render_card(title, desc, badge_text, badge_class, category_class, target_page):
    # We use a button hidden inside the div structure or a clickable markdown
    # For Streamlit functionality, we'll use a combination
    card_html = f"""
    <div class="card {category_class}">
        <div class="badge {badge_class}">{badge_text}</div>
        <div class="title">{title}</div>
        <div class="desc">{desc}</div>
    </div>
    """
    if st.button(f"Enter {title}", key=title):
        go_to(target_page)
        st.rerun()
    st.markdown(card_html, unsafe_allow_html=True)

# --- ROUTING ---
if st.session_state.page == 'home':
    st.markdown('<div class="header"><div class="glow-title">SQL INJECTION ATTACK</div></div>', unsafe_allow_html=True)

    # VULNERABLE SECTION
    st.markdown('<div class="section-title">Vulnerable Labs</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        render_card("Vulnerable Login", "SQL Injection login form without protection", "CRITICAL", "critical", "vulnerable", "v_login")
    with col2:
        render_card("Vulnerable Search", "Search endpoint vulnerable to SQLi", "CRITICAL", "critical", "vulnerable", "v_search")
    with col3:
        render_card("Blind SQLi Lab", "Time/boolean based blind injection", "CRITICAL", "critical", "vulnerable", "v_blind")

    # FIREWALL SECTION
    st.markdown('<div class="section-title">Firewall Protected Labs</div>', unsafe_allow_html=True)
    col4, col5, col6 = st.columns(3)
    with col4:
        render_card("Protected Login", "WAF filtered login system", "MEDIUM", "medium", "firewall", "p_login")
    with col5:
        render_card("Protected Search", "Input filtered search system", "MEDIUM", "medium", "firewall", "p_search")
    with col6:
        render_card("Protected Blind SQLi", "Basic firewall protection enabled", "MEDIUM", "medium", "firewall", "p_blind")

    # SECURE SECTION
    st.markdown('<div class="section-title">Fully Secure Labs</div>', unsafe_allow_html=True)
    col7, col8, col9 = st.columns(3)
    with col7:
        render_card("Secure Login", "Fully parameterized login system", "LOW", "low", "secure", "s_login")
    with col8:
        render_card("Secure Search", "Safe query execution with sanitization", "LOW", "low", "secure", "s_search")
    with col9:
        render_card("Secure Blind SQLi", "Prepared statements + validation", "LOW", "low", "secure", "s_blind")

elif st.session_state.page == 'v_login':
    st.button("← Back to Dashboard", on_click=go_to, args=('home',))
    st.title("Vulnerable Login Lab")
    st.warning("This form is vulnerable to: `' OR 1=1 --`")
    
    user = st.text_input("Username")
    pw = st.text_input("Password", type="password")
    if st.button("Login"):
        # Simulated Vulnerable Logic
        if "1=1" in user or "1=1" in pw or (user == "admin" and pw == "password"):
            st.success("Logged in successfully! (Injected or Valid)")
        else:
            st.error("Invalid Credentials")

# You can add more 'elif' blocks for each target_page
