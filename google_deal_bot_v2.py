import asyncio
import gspread

from telegram import Bot
from telegram import InlineKeyboardButton
from telegram import InlineKeyboardMarkup
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from oauth2client.service_account import ServiceAccountCredentials

# ==========================
# CONFIGURATION
# ==========================

BOT_TOKEN = "8723585145:AAHzzaHEO3m53swsmFQSeMOhDIti07JEFFo"
CHANNEL_ID = -1003902177550

JSON_FILE = "credential.json"
POSTED_FILE = "posted.txt"

POST_EVERY_MINUTES = 30

# ==========================
# GOOGLE SHEETS CONNECTION
# ==========================

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    JSON_FILE,
    scope
)

client = gspread.authorize(creds)

sheet = client.open("telebot").sheet1

bot = Bot(token=BOT_TOKEN)

# ==========================
# TRACK LAST POSTED ROW
# ==========================

def get_last_posted_row():
    try:
        with open(POSTED_FILE, "r") as f:
            return int(f.read().strip())
    except:
        return 0

def save_last_posted_row(row):
    with open(POSTED_FILE, "w") as f:
        f.write(str(row))

# ==========================
# BUILD MESSAGE
# ==========================

def create_message(deal):

    mrp = int(deal["MRP"])
    price = int(deal["Deal Price"])

    discount = round(
        ((mrp - price) / mrp) * 100
    )

    return f"""
🔥 {deal['Title']}

💰 MRP: ₹{mrp:,}
⚡ Deal Price: ₹{price:,}
🎯 Discount: {discount}% OFF

🏷 Coupon: {deal['Coupon']}

🛒 Buy Now:
{deal['Affiliate Link']}

━━━━━━━━━━━━━━━
📢 SALE On Deals
"""

# ==========================
# POST NEXT DEAL
# ==========================

async def post_next_deal():

    deals = sheet.get_all_records()

    total_rows = len(deals)

    if total_rows == 0:
        print("No deals found")
        return

    current_row = get_last_posted_row()

    if current_row >= total_rows:
        current_row = 0

    deal = deals[current_row]

    message = create_message(deal)

    affiliate_link = deal["Affiliate Link"]

    keyboard = [
        [
            InlineKeyboardButton(
                "🛒 Buy Now",
                url=affiliate_link
            )
        ]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await bot.send_photo(
        chat_id=CHANNEL_ID,
        photo=deal["Image URL"],
        caption=message,
        reply_markup=reply_markup
    )

    current_row += 1

    save_last_posted_row(current_row)

    print(f"Posted Deal #{current_row}")

# ==========================
# MAIN
# ==========================

async def main():

    print("Bot Started")

    scheduler = AsyncIOScheduler()

    scheduler.add_job(
        post_next_deal,
        "interval",
        minutes=POST_EVERY_MINUTES
    )

    scheduler.start()

    # Post immediately when bot starts
    await post_next_deal()

    while True:
        await asyncio.sleep(3600)

asyncio.run(main())