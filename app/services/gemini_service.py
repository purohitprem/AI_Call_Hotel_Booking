from google import genai
import os
import json

# Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# ✅ REQUIRED MODEL
MODEL_NAME = "gemini-2.5-flash-lite"

def extract_booking_info(user_text, current_data):
    """
    Uses Gemini 2.5 Flash Lite to extract booking info as JSON.
    No function calling. Stable & production-safe.
    """

    prompt = f"""
You are a hotel voice assistant for Heritage Hotel.

Already collected booking info:
{json.dumps(current_data)}

User said:
"{user_text}"

Extract booking information and return ONLY valid JSON.
Do NOT add explanations or text.

Return JSON in this exact format:
{{
  "customer_name": string | null,
  "room_type": "normal" | "deluxe" | "suite" | null,
  "rooms_required": number | null,
  "checkin_date": "YYYY-MM-DD" | null,
  "no_of_days": number | null
}}
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response
