"""
Twilio single-call demo — places ONE automated voice call to a number
you have verified as your own. A learning exercise in telephony, not a dialer.

Setup (do this once):
  1. Make a free Twilio account: https://www.twilio.com/try-twilio
  2. In the console, VERIFY your own phone number (Phone Numbers > Verified Caller IDs).
     On a trial account you can only call numbers you've verified — that's the point.
  3. Get a free Twilio phone number (your "from" number).
  4. pip install twilio
  5. Put your credentials in environment variables (never hard-code them):
        setx TWILIO_ACCOUNT_SID  "ACxxxxxxxx"
        setx TWILIO_AUTH_TOKEN   "your_auth_token"
        setx TWILIO_FROM_NUMBER  "+1..."   # your Twilio number
     (reopen your terminal after setx so it picks them up)

Run:
  python call_demo.py +1YOUROWNVERIFIEDNUMBER
"""

import os
import sys
from twilio.rest import Client


def place_one_call(destination_number: str) -> None:
    sid   = os.environ.get("TWILIO_ACCOUNT_SID")
    token = os.environ.get("TWILIO_AUTH_TOKEN")
    caller = os.environ.get("TWILIO_FROM_NUMBER")

    if not all([sid, token, caller]):
        print("Missing credentials. Set TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, "
              "TWILIO_FROM_NUMBER as environment variables first (see setup notes).")
        sys.exit(1)

    client = Client(sid, token)

    print(f"Placing one call to {destination_number} ...")
    call = client.calls.create(
        to=destination_number,
        from_=caller,
        twiml='<Response><Say voice="alice">Hello. This is my telephony '
              'demonstration project. The call connected successfully. Goodbye.'
              '</Say></Response>',
    )
    print(f"Done. Call reference ID: {call.sid}")
    print("Check the Twilio console > Monitor > Logs > Calls to see its status, "
          "duration, and whether it was answered.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python call_demo.py <your_verified_number_with_country_code>")
        sys.exit(1)
    place_one_call(sys.argv[1])
