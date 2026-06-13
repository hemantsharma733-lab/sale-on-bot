import asyncio
import gspread

from telegram import Bot
from oauth2client.service_account import ServiceAccountCredentials

BOT_TOKEN = "8723585145:AAHzzaHEO3m53swsmFQSeMOhDIti07JEFFo"
CHANNEL_ID = -1003902177550

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "credential.json",
    scope
)

client = gspread.authorize(creds)

sheet = client.open("telebot").sheet1

bot = Bot(token=BOT_TOKEN)

async def main():

    deal = sheet.get_all_records()[0]

    mrp = int(deal["MRP"])
    price = int(deal["Deal Price"])

    discount = round(((mrp - price) / mrp) * 100)

    message = f"""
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

    await bot.send_message(
        chat_id=CHANNEL_ID,
        text=message
    )

    print("Deal Posted Successfully")

asyncio.run(main())