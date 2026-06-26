import datetime

from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]
KEY_FILE = "service_account.json"


def overlapping_slots(a_free, b_free):
    """The free slots two students share."""
    return set(a_free) & set(b_free)

def has_overlap(a_free, b_free):
    "this will be true if they have freetime"
    return len(overlapping_slots(a_free, b_free)) > 0

def get_busy_times(calendar_id, days=7):
    """Ask Google Calendar when this calendar is busy over the next few days."""
    creds = service_account.Credentials.from_service_account_file(KEY_FILE, scopes=SCOPES)
    service = build("calendar", "v3", credentials=creds)
    now = datetime.datetime.utcnow()
    body = {
        "timeMin": now.isoformat() + "Z",
        "timeMax": (now + datetime.timedelta(days=days)).isoformat() + "Z",
        "items": [{"id": calendar_id}],
    }
    result = service.freebusy().query(body=body).execute()
    return result["calendars"][calendar_id]["busy"]

if __name__ == "__main__":
    jane_free = ["Mon-6pm", "Tue-7pm", "Wed-5pm"]
    john_free = ["Tue-7pm", "Wed-5pm", "Thu-8pm"]
    print(overlapping_slots(jane_free, john_free))
    print(has_overlap(jane_free, john_free))
    busy = get_busy_times("maowyasin212@gmail.com")
    print("bust times from google:", busy)
