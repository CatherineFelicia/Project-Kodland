from config import TOKEN

import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)


@bot.event
async def on_ready():
    print(f'Kita telah login sebagai {bot.user}')
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')


@bot.command()
async def info(ctx):
    """Displays information about the bot."""
    await ctx.send("Halo! Saya adalah bot Discord yang dibuat menggunakan discord.py.")


@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)


@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)


@bot.command(description='For when you wanna settle the score some other way')
async def choose(ctx, *choices: str):
    """Chooses between multiple choices."""
    await ctx.send(random.choice(choices))


@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)


@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    if member.joined_at is None:
        await ctx.send(f'{member} has no join date.')
    else:
        await ctx.send(f'{member} joined {discord.utils.format_dt(member.joined_at)}')


@bot.group()
async def cool(ctx):
    """Says if a user is cool."""
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')


@cool.command(name='bot')
async def _bot(ctx):
    """Is the bot cool?"""
    await ctx.send('Yes, the bot is cool.')

@bot.event
async def on_message(message):
    # Abaikan pesan dari bot sendiri
    if message.author == bot.user:
        return

    # Cek apakah ada lampiran (attachment)
    if message.attachments:
        await message.channel.send("Terima kasih! Saya menerima gambar yang kamu kirim. 📷")

    # Agar command seperti /add dan /info tetap berfungsi
    await bot.process_commands(message)

@bot.command()
async def hello(ctx):
    """Menyapa pengguna."""
    await ctx.send(f"Halo, {ctx.author.mention}! 👋 Selamat datang!")
    
bot.run(TOKEN)