from app.db.supabase_client import supabase

def create_booking(data):
    supabase.table("bookings").insert({
        "customer_name": data["customer_name"],
        "room_type": data["room_type"].lower(),
        "rooms_required": data["rooms_required"],
        "checkin_date": data["checkin_date"],
        "no_of_days": data["no_of_days"]
    }).execute()
