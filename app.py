import streamlit as st
import re
import time

# --- MOCK DATABASE ---
# Replaces the MySQL "sqli_db" for demonstration purposes
DB_USERS = [
    {"id": "1", "username": "admin", "password": "password123"},
    {"id": "2", "username": "alice", "password": "secure_pass_88"},
    {"id": "3", "username": "bob", "password": "bob_password"},
]

# --- SECURITY UTILITY (WAF) ---
# Ported from source [7]
def waf_check(user_input):
    patterns = [
        r'union', r'select', r'drop', r'insert', 
        r'delete', r'update', r'sleep', r'--', r'or\s+1=1'
    ]
    for pattern in patterns:
        if re.search(pattern, str(user_input), re.IGNORECASE):
            return False
    return True

# --- SHARED UI STYLES ---
st.set_page_config(page_title="SQLi Security Lab", layout="wide")

st.markdown("""
<style>
    .stApp { background: #0f172a; color: #e2e8f0; }
    .header { text-align: center; margin-bottom: 30px; }
    .glow-title { color: #22c55e; font-size: 32px; font-weight: bold; text-shadow: 0 0 10px #22c55e; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="header"><div class="glow-title">SQL INJECTION SECURITY LAB</div></div>', unsafe_allow_html=True)

# --- TABS FOR NAVIGATION ---
tab_vulnerable, tab_protected, tab_secure = st.tabs([
    "🔴 Vulnerable Labs", 
    "🟡 Firewall Protected", 
    "🟢 Fully Secure"
])

# --- 1. VULNERABLE LABS ---
with tab_vulnerable:
    col1, col2, col3 = st.columns(3)
    
    # Vulnerable Login [Source 9]
    with col1:
        st.subheader("Vulnerable Login")
        v_user = st.text_input("Username", key="v_login_user")
        v_pass = st.text_input("Password", type="password", key="v_login_pass")
        if st.button("Login", key="btn_v_login"):
            # Simulation of raw query: SELECT * FROM users WHERE username='$user' AND password='$pass'
            # Vulnerable to ' OR 1=1 --
            if ("' OR 1=1" in v_user) or (v_user == "admin" and v_pass == "password123"):
                st.success("✅ Login Successful! (Vulnerable logic)")
            else:
                st.error("❌ Invalid Login")

    # Vulnerable Search [Source 10]
    with col2:
        st.subheader("Vulnerable Search")
        v_search = st.text_input("Search Username", key="v_search_input")
        if st.button("Search", key="btn_v_search"):
            # Simulation of LIKE '%$search%'
            results = [u for u in DB_USERS if v_search.lower() in u['username'].lower()]
            if results:
                for r in results:
                    st.write(f"{r['username']} - {r['password']}")
            else:
                st.write("No results found.")

    # Blind SQLi Lab [Source 8]
    with col3:
        st.subheader("Blind SQLi Lab")
        v_id = st.text_input("Enter User ID", key="v_blind_id")
        if st.button("Check ID", key="btn_v_blind"):
            # Simulation of SELECT * FROM users WHERE id='$id'
            found = any(u['id'] == v_id for u in DB_USERS)
            if found or "' OR 1=1" in v_id:
                st.write("✅ User exists")
            else:
                st.write("❌ User does not exist")

# --- 2. FIREWALL PROTECTED LABS ---
with tab_protected:
    col1, col2, col3 = st.columns(3)

    # Protected Login [Source 5, 7]
    with col1:
        st.subheader("Protected Login")
        p_user = st.text_input("Username", key="p_login_user")
        p_pass = st.text_input("Password", type="password", key="p_login_pass")
        if st.button("Login", key="btn_p_login"):
            if not waf_check(p_user) or not waf_check(p_pass):
                st.error("🚫 Blocked by Firewall")[cite: 7]
            else:
                if p_user == "admin" and p_pass == "password123":
                    st.success("Login Successful!")[cite: 5]
                else:
                    st.error("Invalid Login")[cite: 5]

    # Protected Search [Source 6, 7]
    with col2:
        st.subheader("Protected Search")
        p_search = st.text_input("Search Username", key="p_search_input")
        if st.button("Search", key="btn_p_search"):
            if not waf_check(p_search):
                st.error("🚫 Blocked by Firewall")[cite: 7]
            else:
                results = [u for u in DB_USERS if p_search.lower() in u['username'].lower()]
                for r in results:
                    st.write(f"{r['username']} - {r['password']}")[cite: 6]

    # Protected Blind SQLi [Source 1, 7]
    with col3:
        st.subheader("Protected Blind SQLi")
        p_id = st.text_input("Enter User ID", key="p_blind_id")
        if st.button("Check ID", key="btn_p_blind"):
            if not waf_check(p_id):
                st.error("🚫 Blocked by Firewall")[cite: 7]
            else:
                found = any(u['id'] == p_id for u in DB_USERS)
                if found:
                    st.write("✅ User exists")[cite: 1]
                else:
                    st.write("❌ User does not exist")[cite: 1]

# --- 3. FULLY SECURE LABS ---
with tab_secure:
    col1, col2, col3 = st.columns(3)

    # Secure Login [Source 4]
    with col1:
        st.subheader("Secure Login")
        s_user = st.text_input("Username", key="s_login_user")
        s_pass = st.text_input("Password", type="password", key="s_login_pass")
        if st.button("Login", key="btn_s_login"):
            # Simulating prepared statement check
            # In real PHP, we use $stmt->bind_param("s", $username)[cite: 4]
            user_record = next((u for u in DB_USERS if u['username'] == s_user), None)
            if user_record and user_record['password'] == s_pass:
                st.success("Login Successful!")[cite: 4]
            else:
                st.error("Invalid Login")[cite: 4]

    # Secure Search [Source 3]
    with col2:
        st.subheader("Secure Search")
        s_search = st.text_input("Search Username", key="s_search_input")
        if st.button("Search", key="btn_s_search"):
            # Simulating prepared statement with wildcards[cite: 3]
            # $likeSearch = "%" . $search . "%";
            results = [u for u in DB_USERS if s_search.lower() in u['username'].lower()]
            for r in results:
                # Use st.write to simulate htmlspecialchars()[cite: 3]
                st.write(f"{r['username']} - {r['password']}")

    # Secure Blind SQLi [Source 2]
    with col3:
        st.subheader("Secure Blind SQLi")
        s_id = st.text_input("Enter User ID", key="s_secure_id")
        if st.button("Check ID", key="btn_s_secure"):
            # Ensure it's numeric as per Source 2
            if not s_id.isdigit():
                st.error("Invalid ID format")[cite: 2]
            else:
                found = any(u['id'] == s_id for u in DB_USERS)
                if found:
                    st.write("✅ User exists")[cite: 2]
                else:
                    st.write("❌ User does not exist")[cite: 2]
