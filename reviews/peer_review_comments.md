# Peer Review Comments: Insurance Claims Dashboard

## Security 🚨
- **[CRITICAL] Hardcoded Secrets:** On line 6 of `app.py`, there is a hardcoded API key: `API_KEY = "sk-insurance-prod-882211"`. 
    - **Action Required:** Remove hardcoded keys immediately. Use environment variables or Streamlit's `secrets.toml`.

## Performance ⚡
- **[MAJOR] Missing Data Caching:** The `load_claims_data()` function (Line 14) simulates a large dataset load but lacks the `@st.cache_data` decorator.
    - **Impact:** Every user interaction causes a full re-run and data reload, which will not scale with real production data.
    - **Action Required:** Wrap the data loading function with `@st.cache_data`.

## Logic & KPIs 📊
- **[CRITICAL] Incorrect KPI Formula:** The dashboard calculates "Total Claims Value" (Line 24) but labels it as a metric for insights without context. 
    - **Observation:** In insurance, a "Loss Ratio" is typically calculated as `(Incurred Losses + Loss Adjustment Expenses) / Earned Premium`. The current code only sums the claim amounts.
    - **Action Required:** Update logic to include Earned Premium data and calculate the true Loss Ratio.

## Stability & Testing 🧪
- **[MINOR] Lack of Exception Handling:** The data generation/loading process assumes success.
    - **Action Required:** Implement `try-except` blocks around data operations to handle empty datasets or loading failures gracefully.
