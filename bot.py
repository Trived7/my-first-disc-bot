import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import random

load_dotenv()
TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    
@bot.command()
async def hello(ctx):
    await ctx.send("Hey there! 👋")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong! 🏓")

@bot.command()
async def info(ctx):
    await ctx.send("I'm a simple bot built with discord.py!")
    
@bot.command()
async def coinflip(ctx):
    result = random.choice(["Heads", "Tails"])
    embed = discord.Embed(title="🪙 Coin Flip", color=discord.Color.gold() )
    embed.add_field(name="Result", value=result)
    await ctx.send(embed=embed)

@bot.command()
async def roll(ctx, sides: int):
    if sides <= 0:
        await ctx.send("❌ Please provide a number greater than 0!")
        return
    result = random.randint(1, sides)
    embed = discord.Embed(title="🎲 Dice Roll", color=discord.Color.blue())
    embed.add_field(name="Result", value=result)
    embed.add_field(name="Sides", value=sides)
    embed.set_footer(text=f"Rolled by {ctx.author.name}")
    await ctx.send(embed=embed)
@roll.error
async def roll_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("❌ Please provide the number of sides! Usage: `!roll 20`")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("❌ That's not a valid number! Usage: `!roll 20`")

@bot.command(name = "8ball")
async def _8ball(ctx, * question):
    responses = [
        "It is certain.",
        "It is decidedly so.",
        "Without a doubt.",
        "Yes, definitely.",
        "You may rely on it.",
        "As I see it, yes.",
        "Most likely.",
        "Outlook good.",
        "Yes.",
        "Signs point to yes.",
        "Reply hazy, try again.",
        "Ask again later.",
        "Better not tell you now.",
        "Cannot predict now.",
        "Concentrate and ask again.",
        "Don't count on it.",
        "My reply is no.",
        "My sources say no.",
        "Outlook not so good.",
        "Very doubtful."
    ]
    embed = discord.Embed(title="🎱 Magic 8ball", color=discord.Color.purple())
    embed.add_field(name="Question", value=question)
    embed.add_field(name="Answer", value=random.choice(responses))
    embed.set_footer(text=f"Asked by {ctx.author.name}")
    await ctx.send(embed=embed)
    await ctx.send(random.choice(responses))
@_8ball.error
async def _8ball_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("❌ Please ask a question! Usage: `!8ball will I become a great developer?`")

bot.run(TOKEN)