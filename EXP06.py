messages = [
    "Your account will close today. Verify password at unknown.example",
    "The timetable is available on the official college portal.",
    "You won a prize. Send your OTP immediately."
]

terms = [
    "urgent",
    "verify password",
    "unknown",
    "otp",
    "won a prize"
]

for i, msg in enumerate(messages, 1):
    hits = [t for t in terms if t in msg.lower()]

    if hits:
        print(f"Message {i}: Review - {', '.join(hits)}")
    else:
        print(f"Message {i}: No listed indicators")
