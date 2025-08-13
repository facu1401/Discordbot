import discord
from discord.ext import commands
from model import model 

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for archivo in ctx.message.attachments:
            nombre_archivo = archivo.filename
            url_archivo = archivo.url
            await archivo.save(f"./images/{nombre_archivo}") 
            #await ctx.send(f"Su imagen fue guardada en: ./images/{url_archivo}")
            url_imagen = f"./images/{nombre_archivo}"
            nombre_clase, valor_seguridad = model(url_imagen)
            valor_seguridad = 100
            await ctx.send(f"prediccion {nombre_clase}\n ")
    else:
            await ctx.send("No hay archivos guardados :c")


