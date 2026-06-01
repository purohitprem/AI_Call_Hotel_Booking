from app.db.supabase_client import supabase
from app.services.gemini_service import extract_booking_info
from app.services.booking_service import create_booking
import json

REQUIRED_FIELDS = [
    "customer_name",
    "room_type",
    "rooms_required",
    "checkin_date",
    "no_of_days"
]

def handle_speech(call_sid, phone, speech_text):
    # 1️⃣ Fetch or create session
    session = (
        supabase.table("call_sessions")
        .select("*")
        .eq("call_sid", call_sid)
        .execute()
    )

    if not session.data:
        supabase.table("call_sessions").insert({
            "call_sid": call_sid,
            "phone_number": phone,
            "data": {}
        }).execute()
        state = {}
    else:
        state = session.data[0]["data"] or {}

    # 2️⃣ Call Gemini
    response = extract_booking_info(speech_text, state)

    # 3️⃣ Parse Gemini JSON safely
    if response and response.candidates:
        part = response.candidates[0].content.parts[0]

        if hasattr(part, "text") and part.text:
            try:
                extracted = json.loads(part.text)

                for key, value in extracted.items():
                    if value not in (None, "", []):
                        # Normalize strings
                        if isinstance(value, str):
                            value = value.strip()
                        state[key] = value

            except json.JSONDecodeError:
                pass

    # 4️⃣ Save updated state
    supabase.table("call_sessions") \
        .update({"data": state}) \
        .eq("call_sid", call_sid) \
        .execute()

    # 5️⃣ Correct missing-field logic ✅
    missing = [
        f for f in REQUIRED_FIELDS
        if f not in state or state.get(f) in (None, "", [])
    ]

    if missing:
        return f"Please tell me your {missing[0].replace('_', ' ')}.", False

    # 6️⃣ All info present → create booking
    create_booking(state)

    supabase.table("call_sessions") \
        .update({"is_completed": True}) \
        .eq("call_sid", call_sid) \
        .execute()

    return (
        "Thank you for calling Heritage Hotel. "
        "Your booking has been successfully recorded.",
        True
    )
