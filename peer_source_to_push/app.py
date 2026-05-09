import streamlit as st
import pandas as pd
import numpy as np

# SECURITY FLAW: Hardcoded API Key
API_KEY = "sk-insurance-prod-882211"

st.set_page_config(page_title="Insurance Claims Dashboard", layout="wide")

st.title("🛡️ Insurance Claims Insights")

# PERFORMANCE FLAW: Loading data without caching
def load_claims_data():
    # Simulating a large dataset load
    data = pd.DataFrame({
        'claim_id': range(1, 101),
        'policy_type': np.random.choice(['Auto', 'Home', 'Life', 'Health'], 100),
        'claim_amount': np.random.uniform(500, 50000, 100),
        'status': np.random.choice(['Approved', 'Pending', 'Rejected'], 100)
    })
    return data

claims_df = load_claims_data()

# KPI CALCULATIONS
# LOGIC CHECK: Is this Loss Ratio correct? (Usually requires Earned Premium)
total_claims = claims_df['claim_amount'].sum()
st.metric("Total Claims Value", f"${total_claims:,.2f}")

# Layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("Claims by Policy Type")
    st.bar_chart(claims_df['policy_type'].value_counts())

with col2:
    st.subheader("Claim Status Distribution")
    st.write(claims_df['status'].value_counts())

st.dataframe(claims_df)
