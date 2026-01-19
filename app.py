import streamlit as st
import pandas as pd
from datetime import datetime

# --- SYSTEM CONFIG ---
st.set_page_config(page_title="PCAA Regulatory AI", layout="wide")

# --- DATA LAYER (REALISTIC CONTENT) ---
NAP_2023_GOALS = {
    "Goal-01": "Carbon Neutrality: Reduce CO2 by 15% via Sustainable Aviation Fuel (SAF).",
    "Goal-02": "Fleet Modernization: Retire aircraft older than 20 years from Commercial Air Transport (CAT).",
    "Goal-03": "Regional Connectivity: Incentivize flight routes to underserved airports (Gawadar, Skardu)."
}

LEGACY_ANOS = {
    "ANO-001-AWRG": "Rule: Engines must maintain 10-minute idle for cooling (Last updated: 1998).",
    "ANO-021-LCXX": "Rule: Minimum 12-hour rest for crew on regional turboprop routes.",
    "ANO-045-OPS": "Rule: Paper-based manifest required for all domestic cargo."
}

# --- IAM LAYER ---
def login():
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if not st.session_state.authenticated:
        st.sidebar.image("https://upload.wikimedia.org/wikipedia/en/2/2b/Pakistan_Civil_Aviation_Authority_logo.png", width=80)
        st.sidebar.header("🛡️ Secure Gateway")
        user = st.sidebar.text_input("User ID")
        pwd = st.sidebar.text_input("Password", type="password")
        role = st.sidebar.selectbox("Access Tier", ["Cabinet (Ministry)", "PCAA Director", "Airline Operator"])
        
        if st.sidebar.button("Login"):
            if len(pwd) > 4: # Simple demo bypass
                st.session_state.authenticated = True
                st.session_state.role = role
                st.session_state.user = user
                st.rerun()
        st.stop()

login()

# --- MAIN DASHBOARD ---
st.title("🛩️ PCAA Unified Regulatory System")
st.markdown(f"**Level:** {st.session_state.role} | **User:** {st.session_state.user}")
st.divider()

# LAYER 1: CABINET / POLICY VIEW
if st.session_state.role == "Cabinet (Ministry)":
    st.subheader("📊 National Aviation Policy (NAP 2023) Dashboard")
    c1, c2, c3 = st.columns(3)
    c1.metric("Compliance Score", "92%", "↑ 4%")
    c2.metric("Safety Reports", "1,240", "Active")
    c3.metric("Pending Gazette Drafts", "3", "High Priority")
    
    st.write("### Policy Alignment Analysis")
    for k, v in NAP_2023_GOALS.items():
        st.write(f"✅ **{k}:** {v}")
    st.success("AI Insight: Fleet Modernization is 90% ahead of schedule for 2026.")

# LAYER 2: PCAA DIRECTOR VIEW (The Conflict Resolver)
elif st.session_state.role == "PCAA Director":
    st.subheader("⚖️ AI Conflict Resolution Engine")
    
    # Simulate a Real Conflict
    st.error("🚨 **CRITICAL CONFLICT DETECTED**")
    colA, colB = st.columns(2)
    with colA:
        st.markdown("#### **Target Policy (NAP 2023)**")
        st.info(NAP_2023_GOALS["Goal-01"])
    with colB:
        st.markdown("#### **Conflicting Legacy Rule**")
        st.warning(LEGACY_ANOS["ANO-001-AWRG"])
    
    st.markdown("---")
    st.write("### AI Recommended Resolution")
    st.success("Draft Gazette Item: 'Amend ANO-001-AWRG to allow 3-minute idle for LEAP-1A engines to meet Carbon Goals.'")
    if st.button("Approve & Send to Gazette"):
        st.balloons()
        st.toast("Draft sent to Ministry of Aviation for final signature.")

# LAYER 3: AIRLINE OPERATOR VIEW (The Field Input)
elif st.session_state.role == "Airline Operator":
    st.subheader("📝 Field Compliance & Feedback")
    
    with st.expander("Submit Practical Friction Report", expanded=True):
        st.selectbox("Reference Regulation", list(LEGACY_ANOS.keys()))
        st.text_area("Observations from Flight Ops/Engineering:")
        st.file_uploader("Upload Supporting Evidence (Photos/Logs)")
        if st.button("Submit to PCAA Loop"):
            st.success("Observation Logged. Audit ID: " + datetime.now().strftime("%Y-%m-%d-%H%M%S"))

# --- LOGOUT ---
if st.sidebar.button("Logout"):
    st.session_state.authenticated = False
    st.rerun()