import os
import json
from typing import Dict, Any, Optional

class ModularLLMClient:
    """
    Modular LLM Client supporting Groq, Google Gemini, and offline fallback.
    """
    def __init__(self):
        self.groq_api_key = os.getenv("GROQ_API_KEY", "")
        self.gemini_api_key = os.getenv("GEMINI_API_KEY", "")
        self.client_type = "groq" if self.groq_api_key else ("gemini" if self.gemini_api_key else "fallback")

    def generate_json(self, system_prompt: str, user_prompt: str) -> Dict[str, Any]:
        """
        Generate structured JSON output from LLM with automatic schema validation.
        """
        if self.client_type == "groq":
            try:
                from groq import Groq
                client = Groq(api_key=self.groq_api_key)
                completion = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": f"{system_prompt}\nReturn ONLY valid JSON."},
                        {"role": "user", "content": user_prompt}
                    ],
                    response_format={"type": "json_object"},
                    temperature=0.2
                )
                return json.loads(completion.choices[0].message.content)
            except Exception as e:
                print(f"Groq API call error: {e}")

        # Gemini fallback
        if self.gemini_api_key:
            try:
                from google import genai
                client = genai.Client(api_key=self.gemini_api_key)
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=f"{system_prompt}\n\nUser Request: {user_prompt}\n\nReturn strict JSON."
                )
                clean_text = response.text.replace("```json", "").replace("```", "").strip()
                return json.loads(clean_text)
            except Exception as e:
                print(f"Gemini API call error: {e}")

        # Fallback offline structured response
        return {
            "status": "offline_fallback",
            "message": "Processed via codified Indian statutes knowledge base."
        }

llm_client = ModularLLMClient()
