import os
import discord
import psycopg2
from discord.ext import commands
from dotenv import load_dotenv


# /////////////////////////////////////////////
# ////////////// PREPARATION BOT //////////////
# /////////////////////////////////////////////

# 1. Lire les réglages
load_dotenv()

#1585743637109801183

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))


# 2. Créer le bot
intents = discord.Intents.default()
intents.members = True
intents.voice_states = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

DATABASE_URL = os.getenv("DATABASE_URL")
# Connexion unique et partagée
conn = psycopg2.connect(DATABASE_URL, sslmode="require")
cur = conn.cursor()

# 3. Quand le bot est connecté, envoyer le message
@bot.event
async def on_ready():
    print(f"Connecté en tant que {bot.user}")
    channel = bot.get_channel(CHANNEL_ID)
    if channel is None:
        print("Salon introuvable : vérifie CHANNEL_ID")
        return
    await channel.send("bonjour")


# ///////////////////////////////////////
# ////////////// CREATION BDD //////////////
# ///////////////////////////////////////



# ///////////////////////////////////////
# ////////////// VARIABLE //////////////
# ///////////////////////////////////////





# ///////////////////////////////////////
# ////////////// FONCTIONS //////////////
# ///////////////////////////////////////

def get_connection():
    """Retourne la connexion centralisée."""
    global conn
    try:
        conn.isolation_level
    except psycopg2.OperationalError:
        # Reconnexion si la connexion a été fermée
        conn = psycopg2.connect(DATABASE_URL, sslmode="require")
    return conn

def get_cursor():
    """Retourne le curseur centralisé."""
    return get_connection().cursor()
#########################



# ///////////////////////////////////////
# ////////////// COMMANDES //////////////
# ///////////////////////////////////////

@bot.command()
async def ping(ctx: commands.Context):
    channel = bot.get_channel(CHANNEL_ID)
    await channel.send("pong")





# ///////////////////////////////////////
# ////////////// LANCEMENT //////////////
# ///////////////////////////////////////

bot.run(TOKEN)