import os
import requests
from dotenv import load_dotenv

# Load API Key from Day 5
ENV_PATH = "/Users/as-mac-1224/Documents/genai/data_pipeline/gen_ai/day5/.env"
load_dotenv(ENV_PATH)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

class AuditEngine:
    def __init__(self):
        self.api_key = GROQ_API_KEY
        self.url = "https://api.groq.com/openai/v1/chat/completions"
        self.model = "llama-3.1-8b-instant"

    def audit_file(self, file_path):
        with open(file_path, "r") as f:
            code_content = f.read()

        prompt = f"""
        Act as a Senior Data Architect and Security Expert. Perform a Peer Review of the following Streamlit application code.
        Domain: Insurance Data Platform
        
        Checklist:
        1. Security: Look for hardcoded credentials, API keys, or sensitive info.
        2. Performance: Look for missing caching (@st.cache_data) or inefficient data processing.
        3. Testing: Is there any evidence of error handling or unit tests?
        4. Documentation: Is the code readable and well-documented?
        5. KPI Logic: Is the insurance KPI (Total Claims, etc.) logic robust?

        Code to Review:
        ```python
        {code_content}
        ```

        Provide the output in a structured Markdown format with:
        - Summary of Findings
        - Detailed Checklist Table
        - Specific Review Comments (Line-by-line if possible)
        - Final Verdict (Approve or Request Changes)
        """

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "You are an expert code reviewer."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.1
        }

        response = requests.post(self.url, headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()['choices'][0]['message']['content']
        else:
            return f"Error: {response.text}"

if __name__ == "__main__":
    engine = AuditEngine()
    target_file = "/Users/as-mac-1224/Documents/genai/data_pipeline/gen_ai/day10/lab6/peer_source_to_push/app.py"
    report = engine.audit_file(target_file)
    
    # Save the report
    with open("/Users/as-mac-1224/Documents/genai/data_pipeline/gen_ai/day10/lab6/reviews/audit_report.md", "w") as f:
        f.write(report)
    print("Audit Report Generated Successfully.")
