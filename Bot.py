from telethon import TelegramClient, events
from telethon.tl.functions.messages import SetTypingRequest
from telethon.tl.types import SendMessageTypingAction

import google.generativeai as genai

import asyncio
import random
import time
from datetime import datetime

# ====================================
# TELEGRAM API
# ====================================

api_id = 30650276
api_hash = "9ff00fe33e312eccbba0abf9dbc91a46"

# ====================================
# GEMINI API
# ====================================

GEMINI_API_KEY = "AIzaSyBbfbMnf7bANN29qnpq7V275sx5-28x2og"

genai.configure(
    api_key=GEMINI_API_KEY
)

model = genai.GenerativeModel(
    "gemini-1.5-flash"
)

# ====================================
# TARGET USER
# ====================================

TARGET_USERNAME = "@Ei20079"

# ====================================

client = TelegramClient(
    "userbot_session",
    api_id,
    api_hash
)

LAST_ACTIVE = time.time()

# ====================================
# SLEEP TIME
# ====================================

def is_sleep_time():

    hour = datetime.now().hour

    return 1 <= hour <= 7

# ====================================
# STYLE PICKER
# ====================================

def pick_style():

    styles = [
        "normal",
        "soft",
        "romantic",
        "cute",
        "poem"
    ]

    return random.choice(styles)

# ====================================
# AI REPLY
# ====================================

def generate_reply(message):

    style = pick_style()

    prompt = f"""
Reply like a real Myanmar lover chatting on Telegram.

Rules:
- Always use "ချစ်"
- Never use "မင်း"
- Human typing style
- Casual Myanmar language
- Soft caring vibe
- Sometimes shy
- Sometimes playful
- Romantic but natural
- Reply only 2-4 lines
- Do not sound robotic
- Sometimes use emojis 🥺💕🤍
- Different replies every time

Style:
{style}

Message:
{message}
"""

    response = model.generate_content(
        prompt
    )

    return response.text.strip()

# ====================================
# RANDOM LOVE MESSAGE
# ====================================

async def random_message_loop():

    while True:

        try:

            wait = random.randint(
                7200,
                18000
            )

            await asyncio.sleep(wait)

            if is_sleep_time():
                continue

            prompts = [
                "Send a cute short romantic Myanmar message",
                "Send a soft caring message",
                "Send a sweet missing you message",
                "Send a natural Myanmar love text"
            ]

            prompt = random.choice(prompts)

            response = model.generate_content(
                f"""
{prompt}

Rules:
- Myanmar language
- Human style
- Cute and natural
- 1-3 lines only
"""
            )

            text = response.text.strip()

            entity = await client.get_entity(
                TARGET_USERNAME
            )

            await client(
                SetTypingRequest(
                    peer=entity,
                    action=SendMessageTypingAction()
                )
            )

            await asyncio.sleep(
                random.randint(3, 8)
            )

            await client.send_message(
                entity,
                text
            )

            print("Random message sent")

        except Exception as e:

            print(e)

# ====================================
# MESSAGE EVENT
# ====================================

@client.on(events.NewMessage(incoming=True))
async def handler(event):

    global LAST_ACTIVE

    sender = await event.get_sender()

    if sender.username != TARGET_USERNAME:
        return

    if event.is_group:
        return

    if is_sleep_time():
        return

    # Seen only chance
    if random.randint(1, 100) <= 20:
        return

    delay = random.randint(15, 90)

    # Sometimes late reply
    if random.randint(1, 100) <= 15:

        delay += random.randint(
            300,
            900
        )

    await asyncio.sleep(delay)

    await client(
        SetTypingRequest(
            peer=event.chat_id,
            action=SendMessageTypingAction()
        )
    )

    await asyncio.sleep(
        random.randint(3, 10)
    )

    try:

        user_message = event.raw_text

        reply = generate_reply(
            user_message
        )

        await event.reply(reply)

        print("Reply sent")

    except Exception as e:

        print(e)

# ====================================
# YOUR ACTIVITY
# ====================================

@client.on(events.NewMessage(outgoing=True))
async def my_message(event):

    global LAST_ACTIVE

    LAST_ACTIVE = time.time()

# ====================================

async def main():

    print("Myanmar Love AI Running 💕")

    asyncio.create_task(
        random_message_loop()
    )

    await client.run_until_disconnected()

# ====================================

client.start()

client.loop.run_until_complete(
    main()
          )
