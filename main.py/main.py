import discord, random, os
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='.', intents=intents)

def senha():
    return f"{random.randint(1000, 9999)}"

@bot.event
async def on_ready():
    print(f'Online como {bot.user}')

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    if message.content.strip().lower() == '.cs h':
        await message.channel.send("**📋 TODAS AS SALAS**\n`.cs` = AP 4x4 Padrão / Regras AP\n`.cs1` = AP Full Capa / Regras AP\n`.cs2` = AP Gel Inf / Regras AP\n⚠️ Todas SEM carregamento")
        return
    await bot.process_commands(message)

@bot.command(name='cs')
async def cs(ctx):
    await ctx.send(f"🏆 **SALA - AP 4x4 Padrão**\n🎮 Modo: AP 4x4 Padrão\n📜 Regras: AP\n🔑 Senha: `{senha()}`\n⚠️ SEM carregamento")

@bot.command(name='cs1')
async def cs1(ctx):
    await ctx.send(f"🏆 **SALA - AP FULL CAPA**\n🎮 Modo: AP Full Capa\n📜 Regras: AP\n🔑 Senha: `{senha()}`\n⚠️ SEM carregamento")

@bot.command(name='cs2')
async def cs2(ctx):
    await ctx.send(f"🏆 **SALA - AP GEL INF**\n🎮 Modo: AP Gel Infinito\n📜 Regras: AP\n🔑 Senha: `{senha()}`\n⚠️ SEM carregamento")

bot.run(os.getenv("TOKEN"))
