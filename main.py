import discord
from discord.ext import commands
import yt_dlp
import asyncio

TOKEN = "MTU4NDA1Mjk3MDU2NjQ1NTM2OQ.Gnp5pH.LYUiEx0vIVfs6NUnz19l1NxemdeuNRhxs95Ex4" # Jangan share ke siapa-siapa!

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="/", intents=intents)

# Biar bisa download lagu dari Youtube
ydl_opts = {
    'format': 'bestaudio/best',
    'quiet': True,
    'noplaylist': True,
}
ffmpeg_opts = {
    'options': '-vn',
}

@bot.event
async def on_ready():
    print(f"Bot {bot.user} udah online!")

@bot.command()
async def join(ctx):
    if ctx.author.voice:
        await ctx.author.voice.channel.connect()
        await ctx.send("Udah join VC nih!")
    else:
        await ctx.send("Kamu masuk VC dulu bro!")

@bot.command()
async def play(ctx, *, judul):
    if not ctx.voice_client:
        await ctx.invoke(bot.get_command('join'))
    
    await ctx.send(f"Nyari lagu: {judul}...")

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"ytsearch:{judul}", download=False)
        url = info['entries'][0]['url']
        title = info['entries'][0]['title']

    ctx.voice_client.stop()
    ctx.voice_client.play(discord.FFmpegPCMAudio(url, **ffmpeg_opts))
    await ctx.send(f"🎵 Lagi muter: **{title}**")

@bot.command()
async def stop(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("Bot udah keluar dari VC!")

bot.run(TOKEN)
