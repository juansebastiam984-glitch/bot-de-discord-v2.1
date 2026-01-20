import discord
from discord.ext import commands
import os
import random
from duck import get_duck_image_url

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he " * count_heh)

@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)

@bot.command()
async def mem(ctx):
    with open("imagenes/4.jpg", "rb") as f:
        picture= discord.File(f)
     
    await ctx.send(file=picture)

@bot.command()
async def mem1(ctx):
    img_image=random.choice(os.listdir("imagenes"))
    with open(f"imagenes/{img_image}", "rb") as f:
        picture = discord.File(f)
    
    await ctx.send(file=picture)

@bot.command()
async def duck(ctx):
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def help1(ctx):
    await ctx.send(f'''**COMANDOS DISPONIBLES:**

`$help1` - Muestra esta lista
`$hello` - El bot te saluda
`$heh [número]` - Repite "he" el número de veces especificado
`$add <num1> <num2>` - Suma dos números
`$mem` - Muestra una imagen específica
`$mem1` - Muestra una imagen aleatoria
`$duck` - Muestra una imagen aleatoria de pato''')





bot.run("token")
