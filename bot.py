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
    creationBDD()
    await channel.send("bonjour")


# ///////////////////////////////////////
# ////////////// CREATION BDD //////////////
# ///////////////////////////////////////

def creation_stat():
    conn = get_connection()
    cur = conn.cursor()
    # Temporaire
    #cur.execute("""
    #        DROP TABLE STATS
    #    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS STATS (
            user_id TEXT PRIMARY KEY,
            pv INT,
            energy INT,
            force INT
        )
    """)
    conn.commit()

#cur.execute("""
  #  INSERT INTO STATS (user_id, pv, energy, force)
 #   VALUES (%s, %s, %s, %s)
#""", (user_id, 100, 50, 10))

def creation_perso(id_user):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO STATS (user_id, pv, energy, force)
        VALUES (%s, %s, %s, %s)
        """, (id_user, 100, 50, 10))
    conn.commit()


conn.commit()
def creationBDD():
    creation_stat()
    
#cursor.execute("CREATE TABLE #ExecDemo (Name NVARCHAR(50), CategoryID INT, Price DECIMAL(10,2))")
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
    creation_stat()
    await channel.send("pong")

@bot.command()
async def creation(ctx: commands.Context):
    channel = bot.get_channel(CHANNEL_ID)
    creation_perso(ctx.author.id)
    await channel.send("Personnage crée")




# ///////////////////////////////////////
# ////////////// LANCEMENT //////////////
# ///////////////////////////////////////

bot.run(TOKEN)