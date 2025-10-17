import discord
import openai
import os

from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

openai.api_key = os.getenv("OPENAI_API_KEY")

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    user_msg = message.content.strip()
    if not user_msg:
        return

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a funny, chill Bangladeshi Discord bot who replies in Banglish (Bangla + English mix)."},
                {"role": "user", "content": user_msg}
            ],
            max_tokens=150
        )

        reply = response['choices'][0]['message']['content']
        await message.channel.send(reply)

    except Exception as e:
        await message.channel.send("Areh bhai, kichu problem hoise 😅")

bot.run(os.getenv("DISCORD_TOKEN"))
