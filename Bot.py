from pyrogram import Client, filters
import requests
import os

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

app = Client(
    "nikobot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

@app.on_message(filters.private & ~filters.bot)
async def ai_reply(client, message):
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_API_KEY}"

        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": message.text}
                    ]
                }
            ]
        }

        response = requests.post(url, json=payload)
        result = response.json()

        if "candidates" not in result:
            await message.reply_text(str(result))
            return

        reply = result["candidates"][0]["content"]["parts"][0]["text"]

        await message.reply_text(reply)

    except Exception as e:
        await message.reply_text(str(e))

app.run()
