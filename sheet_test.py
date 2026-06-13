import gspread
from oauth2client.service_account import ServiceAccountCredentials

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "telebot-499219-1190882cf7fe.json",
    scope
)

client = gspread.authorize(creds)

sheet = client.open("telebot").sheet1

records = sheet.get_all_records()

print(records)