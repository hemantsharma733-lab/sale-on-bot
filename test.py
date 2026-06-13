from telegram import Bot
import asyncio

BOT_TOKEN = "8723585145:AAHzzaHEO3m53swsmFQSeMOhDIti07JEFFo"
CHANNEL_ID = -1003902177550

async def main():
    bot = Bot(token=BOT_TOKEN)

    result = await bot.send_message(
        chat_id=CHANNEL_ID,
        text="🎉 Congratulations! Sale_on bot is posting successfully."
    )

    print("Message sent!")
    print(result.message_id)

asyncio.run(main())