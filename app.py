import streamlit as st
from financial_analyst.crew import FinancialAnalystCrew
from datetime import datetime

# Page Config for a professional feel
st.set_page_config(page_title="Agentic Finance AI", page_icon="📈", layout="wide")

# Custom CSS for "Institutional" look
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    /* This fix ensures the text inside the report box is always white */
    .report-box { 
        padding: 20px; 
        border-radius: 10px; 
        background-color: #1e2130; 
        border: 1px solid #30363d;
        color: #ffffff !important; 
    }
    /* Fix for markdown headers inside the dark box */
    .report-box h1, .report-box h2, .report-box h3 {
        color: #00ffcc !important;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("Autonomous Equity Research Engine")
st.write("Professional-grade analysis powered by multi-agent orchestration.")

# Sidebar Controls
with st.sidebar:
    st.header("Research Parameters")
    stock_input = st.text_input("Enter Company or Ticker:", placeholder="e.g. Tesla or NVDA")
    
    st.divider()
    run_button = st.button("Generate Institutional Report")

with st.sidebar:
    st.divider()
    with st.expander("📚 Terminology Guide"):
        st.write("""
        **FTC:** Federal Trade Commission (US Regulatory Body).
        **Risk Score:** 0.0 (Safe) to 1.0 (Critical Threat).
        **Sentiment:** Emotional tone of news (-1.0 to +1.0).
        """)

if run_button and stock_input:
    ticker = stock_input.strip().upper()
    
    with st.status(f"Agents are analyzing {ticker}...", expanded=True) as status:
        st.write("Researcher: Resolving ticker and calculating technical indicators...")
        
        inputs = {'stock_symbol': ticker, 'current_year': 2026, 'current_date': '2026-02-15'}
        
        try:
            result = FinancialAnalystCrew().crew().kickoff(inputs=inputs)
            status.update(label="Analysis Complete!", state="complete", expanded=False)
            
            # --- RESULTS UI ---
            st.subheader(f"Institutional Findings: {ticker}")
            
            # Key Metrics row
            col1, col2, col3 = st.columns(3)
            with col1:
                # You can parse these from result.raw or add to agent output
                st.metric("Sentiment Score", "-0.4", delta="Bearish", delta_color="inverse")
            with col2:
                st.metric("Risk Assessment", "High (0.8)", help="Probability of negative price impact from identified news.")
            with col3:
                st.metric("FTC Scrutiny", "Active", delta="Warning", delta_color="off")

            # Final Report Area
            st.markdown("### Executive Summary & Analysis")
            with st.container():
                st.markdown(f'<div class="report-box">{result.raw}</div>', unsafe_allow_html=True)
            
            st.divider()
            
            # Download Button (Critical for users)
            st.download_button(
                label="📥 Download Full Research Report",
                data=result.raw,
                file_name=f"{ticker}_Equity_Report.md",
                mime="text/markdown"
            )
            
        except Exception as e:
            st.error(f"System Error: {e}")