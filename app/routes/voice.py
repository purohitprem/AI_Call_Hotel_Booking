from flask import Blueprint, request
from twilio.twiml.voice_response import VoiceResponse
from app.services.conversation_service import handle_speech

voice_bp = Blueprint("voice", __name__)

@voice_bp.route("/voice", methods=["POST"])
def voice():
    r = VoiceResponse()
    r.say(
        "Welcome to Heritage Hotel. "
        "We offer Normal, Deluxe and Suite rooms. "
        "Please tell us your name, room type, number of rooms, "
        "check in date and number of days."
    )
    r.gather(input="speech", action="/process", timeout=5)
    return str(r)

@voice_bp.route("/process", methods=["POST"])
def process():
    speech = request.form.get("SpeechResult", "")
    call_sid = request.form.get("CallSid")
    phone = request.form.get("From")

    reply, end_call = handle_speech(call_sid, phone, speech)

    r = VoiceResponse()
    r.say(reply)

    if end_call:
        r.hangup()
    else:
        r.gather(input="speech", action="/process", timeout=5)

    return str(r)

