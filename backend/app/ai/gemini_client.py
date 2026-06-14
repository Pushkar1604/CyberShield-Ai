import os
import google.generativeai as genai

from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.0-flash"
)

def analyze_security(data):

    try:

        prompt = f"""
        You are a Senior SOC Analyst.

        Analyze the following security scan:

        {data}

        Provide:

        1. Executive Summary
        2. Vulnerabilities Detected
        3. Risk Assessment
        4. MITRE ATT&CK Mapping
        5. Remediation Steps
        6. Executive Recommendations
        """

        response = model.generate_content(
            prompt
        )

        return response.text

    except Exception as e:

        print("Gemini Error:", str(e))

        return f"""
Executive Summary
-----------------
Host: {data.get('host', 'Unknown')}

Risk Level: {data.get('severity', 'Unknown')}
Risk Score: {data.get('risk_score', 0)}

Vulnerabilities
---------------
{len(data.get('vulnerabilities', []))} vulnerabilities detected.

Recommendations
---------------
1. Patch vulnerable services.
2. Restrict unnecessary ports.
3. Apply firewall rules.
4. Monitor network activity.
5. Perform regular vulnerability scans.

Note:
-----
Gemini API quota exceeded. Using fallback analysis.
"""