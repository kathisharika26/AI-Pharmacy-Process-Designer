import os
import json

from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is not configured")

client = genai.Client(api_key=API_KEY)


def analyze_process(process_name: str, process_description: str):
    prompt = f"""
You are an enterprise business process transformation analyst.

Analyze this business process:

Process Name:
{process_name}

Process Description:
{process_description}

Return ONLY valid JSON.

Use exactly this structure:

{{
  "activities": [
    {{
      "name": "string",
      "description": "string",
      "role": "string",
      "system": "string",
      "sequence_order": 1,
      "problem": {{
        "description": "string",
        "severity": "low"
      }},
      "ai_opportunity": {{
        "name": "string",
        "description": "string",
        "technology": "string",
        "automation_level": "Low"
      }},
      "future_activity": {{
        "name": "string",
        "description": "string",
        "ai_responsibility": "string",
        "human_responsibility": "string",
        "benefit": {{
          "name": "string",
          "description": "string",
          "expected_impact": "string"
        }}
      }}
    }}
  ]
}}

Rules:
- Identify meaningful activities in the process.
- Identify real operational problems.
- Suggest practical AI opportunities.
- Clearly separate AI responsibility from human responsibility.
- Keep the human responsible for final decisions where appropriate.
- Suggest measurable business benefits.
- Do not invent unrelated activities.
- Return JSON only.
"""

    response = client.models.generate_content(
       model="gemini-3.6-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        },
    )

    return json.loads(response.text)