
import os
import asyncio
import discord
from datetime import datetime
from zoneinfo import ZoneInfo

TOKEN = os.environ["DISCORD_TOKEN"]
CHANNEL_ID = int(os.environ["CHANNEL_ID"])

TARGET = datetime(
    2027, 1, 1, 0, 0, 0,
    tzinfo=ZoneInfo("America/Halifax")
)

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

    channel = client.get_channel(CHANNEL_ID)
    if channel is None:
        channel = await client.fetch_channel(CHANNEL_ID)

    message = await channel.send("🎆 AVA COUNTDOWN TO 2027")

    while True:
        now = datetime.now(ZoneInfo("America/Halifax"))
        remaining = max(0, int((TARGET - now).total_seconds()))

        days, remaining = divmod(remaining, 86400)
        hours, remaining = divmod(remaining, 3600)
        minutes, seconds = divmod(remaining, 60)

        if remaining == 0 and now >= TARGET:
            text = "🎆 **HAPPY NEW YEAR 2027!** 🎆"
        else:
            text = (
                "🎆 **ASHEN VANGUARD ARMY** 🎆\n"
                "## COUNTDOWN TO 2027\n"
                f"**{days:02} DAYS : {hours:02} HOURS**\n"
                f"**{minutes:02} MINUTES : {seconds:02} SECONDS**\n"
                "DISCIPLINE • UNITY • HONOUR"
            )

        await message.edit(content=text)

        if now >= TARGET:
            break

        await asyncio.sleep(5)

client.run(TOKEN)
