import discord
from discord.ext import commands
import random

description = '''An example bot to showcase the discord.ext.commands extension
module.

There are a number of utility commands being showcased here.'''

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='?', description=description, intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def hey(ctx, count_hey = 5):
    await ctx.send("hey " * count_hey)

@bot.command()
async def trash_problems(ctx):
    await ctx.send(
        "Trash problems: there are too many trash problems in the world. We need to solve them.\nQuestion 1: How do we reduce the amount of trash produced? Just don't use the plastic products 😂 \nQuestion 2: How do I stop throwing a trash in a wrong place? Just don't ✍️ \nBtw, to convert it into useful thing, just recycle. Thats it loooooooooool"
    )

@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')

@bot.command()
async def meme(ctx):
    with open('images/meme4.jpg', 'rb') as f:
        # Mari simpan file perpustakaan/library Discord yang dikonversi dalam variabel ini!
        picture = discord.File(f)
   # Kita kemudian dapat mengirim file ini sebagai tolok ukur!
    await ctx.send(file=picture)

@bot.command()
async def meme2(ctx):
    with open('images/name_file.jpg', 'rb') as f:
        # Mari simpan file perpustakaan/library Discord yang dikonversi dalam variabel ini!
        picture = discord.File(f)
   # Kita kemudian dapat mengirim file ini sebagai tolok ukur!
    await ctx.send(file=picture)

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    ctx = await bot.get_context(message)
    if ctx.command is None and ctx.invoked_with is not None:
        parts = message.content.split()
        counts = 5
        if len(parts) > 2:
            await ctx.send("Usage: `?word [count]`")
            return
        if len(parts) == 2:
            try:
                counts = int(parts[1])
            except ValueError:
                await ctx.send("Count must be a positive whole number.")
                return
        if counts < 1:
            await ctx.send("Count must be a positive whole number.")
            return

        text = " ".join([ctx.invoked_with] * counts)
        if len(text) > 2000:
            await ctx.send("That count is too large for one Discord message.")
            return

        await ctx.send(text)
        return

    await bot.invoke(ctx)

bot.run("YOUR DISCORD BOT TOKEN")
