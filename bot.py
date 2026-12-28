import os
import discord
import psycopg2
from discord.ext import commands, tasks
from dotenv import load_dotenv

from monde import Piece, Batiment, Ville, Action, Event, villes

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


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
    
    await channel.send("Je suis opérationnel")
    
    if not ma_boucle.is_running():
        ma_boucle.start()

###### Boucle

@tasks.loop(seconds=10)
async def ma_boucle():
    print("boucle !")
    # Ton code ici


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


# ////////////// CREATION BDD //////////////

#### Creation stats
def creation_stat():
    conn = get_connection()
    cur = conn.cursor()
    # Temporaire
    #cur.execute("""
     #       DROP TABLE STATS
      #  """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS STATS (
            user_id TEXT PRIMARY KEY,
            pv INT,
            energie INT,
            force INT
        )
    """)
    conn.commit()
    cur.close()

#### Creation localisation
def creation_table_localisation():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
            DROP TABLE LOCALISATION
        """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS LOCALISATION (
            user_id TEXT PRIMARY KEY,
            ville TEXT,
            batiment TEXT,
            piece TEXT,
            rue TEXT,
            dehors BOOLEAN
        )
    """)
    conn.commit()   
    cur.close() 






def creation_perso(id_user):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO STATS (user_id, pv, energie, force)
        VALUES (%s, %s, %s, %s)
        """, (id_user, 100, 50, 10))
    conn.commit()
    cur.close()

def creation_localisation(id_user, ville, batiment, piece, rue, dehors):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO LOCALISATION (user_id, ville, batiment, piece, rue, dehors)
        VALUES (%s, %s, %s, %s, %s,%s)
        """, (id_user, ville, batiment, piece, rue, dehors))
    conn.commit()
    cur.close()

def creationBDD():
    creation_stat()
    creation_table_localisation()
    #Temporaire
    creation_localisation('456489148061319179', "Raccoun", "Mairie", "Hall", "RueA", True)

# modification
def modification_localisation(id_user, bat, piec):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE LOCALISATION SET batiment = %s, piece=%s WHERE user_id=%s
        """, (bat, piec, str(id_user),))
    conn.commit()
    cur.close()

# modification piece
def modification_localisation_piece(id_user, vi, bat, piec, ru):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE LOCALISATION SET ville=%s, batiment=%s, piece=%s, rue=%s WHERE user_id=%s
        """, (vi, bat, piec, ru, id_user,))
    conn.commit()
    cur.close()

def modification_localisation_rue_vers_piece(id_user, vi, bat, piec, ru):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE LOCALISATION SET ville=%s, batiment=%s, piece=%s, rue=%s, dehors=False WHERE user_id=%s
        """, (vi, bat, piec, ru, id_user,))
    conn.commit()
    cur.close()

# modification rue
def modification_localisation_rue(id_user, vi, r):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE LOCALISATION SET ville=%s, rue=%s, dehors=True WHERE user_id=%s
        """, (vi, r, id_user,))
    conn.commit()
    cur.close()
# UPDATE films SET genre = 'Dramatique' WHERE genre = 'Drame';
#////////////// GET //////////////

# Récupère les stats d'un user
def get_stats(id):
    id = str(id)
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT * FROM stats WHERE user_id=%s
    """, (id,))
    row = cur.fetchone()
    cur.close()
    return row


# Récupère la localisation d'un joueur
def get_localisation(id):
    id = str(id)
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT * FROM localisation WHERE user_id=%s
    """, (id,))
    row = cur.fetchone()
    cur.close()
    return row

#////////////// Trouve image piece //////////////
def trouve_image_piece(v, r, b, p):
    for i, vil in enumerate(villes):
        # si bonne ville
        if v == vil.nom:
            for y, ru in enumerate(vil.rues):
                if r == ru.nom:
                    for t, bat in enumerate(ru.batiments):
                        if b == bat.nom:
                            for u, piec in enumerate(bat.pieces):
                                if p == piec.nom:
                                    return piec.image

#////////////// Trouve image rue //////////////
def trouve_image_rue(v, r):
    for i, vil in enumerate(villes):
        # si bonne ville
        if v == vil.nom:
            for y, ru in enumerate(vil.rues):
                if r == ru.nom:
                    return ru.image                             
                                        
#////////////// Trouve image piece //////////////
def trouve_image_event(v, b, p, e):
    for i, x in enumerate(villes):
        # si bonne ville
        if v == x.nom:
            for y, bat in enumerate(x.batiments):
                # si bon batiment
                if b == bat.nom:
                    for u, piec in enumerate(bat.pieces):
                        # si bonne piece
                        if p == piec.nom:
                            for t, ev in enumerate(piec.evenements):
                                if e == ev:
                                    return ev.nom

                      

#////////////// Donne liste pieces d'un batiments //////////////
def donne_list_pieces(v, r, b):
    list = []
    for i, vil in enumerate(villes):
        # si bonne ville
        if v == vil.nom:
            for y, ru in enumerate(vil.rues):
                # si bonne rue
                if r == ru.nom:
                    for t, bat in enumerate(ru.batiments):
                        # Si bon batiment
                        if b == bat.nom:
                            for o, piec in enumerate(bat.pieces):
                                list.append(piec)
                            

    return list                

#////////////// Donne liste batiment d'une rue //////////////
def donne_list_batiment(v, r):
    list = []
    for i, vil in enumerate(villes):
        # si bonne ville
        if v == vil.nom:
            for y, ru in enumerate(vil.rues):
                # si bonne rue
                if r == ru.nom:
                    for o, b in enumerate(ru.batiments):
                        list.append(b)
                            

    return list            

#////////////// Donne liste de rues voisines //////////////
def donne_list_rues_voisines(v, r):
    list = []
    for i, vil in enumerate(villes):
        # si bonne ville
        if v == vil.nom:
            for y, ru in enumerate(vil.rues):
                # si bonne rue
                if r == ru.nom:
                    # Ajoute les éléments de liste individuellement
                    list.extend(ru.rues_voisines)
                    
                            

    return list         

#////////////// Se Déplacer //////////////



# ///////////////////////////////////////
# ////////////// COMMANDES //////////////
# ///////////////////////////////////////

@bot.command()
async def ping(ctx: commands.Context):
    channel = bot.get_channel(CHANNEL_ID)
    await channel.send("pong")

@bot.command()
async def creation(ctx: commands.Context):
    channel = bot.get_channel(CHANNEL_ID)
    creation_perso(ctx.author.id)
    await channel.send("Personnage crée")



@bot.command()
async def stat(ctx: commands.Context):
    nom_stat = ("PV", "Energie", "Force")
    statistique = get_stats(ctx.author.id)
    embed=discord.Embed(
        title="Stats",
        color=discord.Color.red()
    )
    for i in range(0, 3):
        embed.add_field(name=nom_stat[i], value=statistique[i+1], inline=True)
    await ctx.send(embed=embed)


@bot.command()
async def localisation(ctx: commands.Context):
    nom_localisation = ("Ville", "Batiment", "Piece", "Rue", "Dehors")
    position = get_localisation(ctx.author.id)
    embed=discord.Embed(
        title="Stats",
        color=discord.Color.red()
    )


    adresse = Path()
    

    # Si à l'interieur
    if position[5]== False :
        adresse = Path(trouve_image_piece(position[1], position[4], position[2], position[3]))
        # Ville , Batiment, Piece
        for i in range(0, 4):
            embed.add_field(name=nom_localisation[i], value=position[i+1], inline=True)
    # si dehors    
    else :
        adresse = Path(trouve_image_rue(position[1], position[4]))
        embed.add_field(name=nom_localisation[0], value=position[1], inline=True)
        embed.add_field(name=nom_localisation[3], value=position[4], inline=True)

    
    file = discord.File(BASE_DIR / adresse , filename= adresse.name)
    # Image en haut
    embed.set_image(url=f"attachment://{adresse.name}")
    
    # retourne image + ligne
    await ctx.send(file=file, embed=embed)
    #await ctx.send(embed=embed)


@bot.command()
async def bouge(ctx: commands.Context):
    channel = bot.get_channel(CHANNEL_ID)
    view = discord.ui.View()
    #///////////////////////////////
    # Déplacement Piece vers Piece
    #///////////////////////////////
    async def deplacer_piece_vers_piece(interaction, id, v, r, bat, pie):
        
        modification_localisation_piece(str(id), v, bat, pie, r)
        # trouve l'image de la rue

        #print (Path(trouve_image_piece(v, r, bat, pie)))
        adresse = Path(trouve_image_piece(v, r, bat, pie))
        file = discord.File(BASE_DIR / adresse , filename= adresse.name)
        # envoie le message
        await interaction.response.send_message(
                "Vous allez à " + pie,
                file=file,
                ephemeral=True
        )
    #///////////////////////////////
    # Déplacement Piece vers Rue
    #///////////////////////////////
    async def deplacer_piece_vers_rue(interaction, user_id, ville, rue):
        print("deplacer piece vers rue")
        print(rue)
        modification_localisation_rue(str(user_id),ville, rue)
        # trouve l'image de la rue
        adresse = Path(trouve_image_rue(ville, rue))
        file = discord.File(BASE_DIR / adresse , filename= adresse.name)
        
                # envoie le message
        await interaction.response.send_message(
                "Vous allez à " + rue,
                file=file,
                ephemeral=True
        )
    #///////////////////////////////
    # Déplacement Rue vers Rue
    #///////////////////////////////
    async def deplacer_rue_vers_rue(interaction, user_id, ville, rue):

        # modifie la localisation
        modification_localisation_rue(str(user_id),ville, rue)

        # trouve l'image de la rue
        adresse = Path(trouve_image_rue(ville, rue))
        file = discord.File(BASE_DIR / adresse , filename= adresse.name)

        # envoie le message
        await interaction.response.send_message(
                "Vous allez à " + rue,
                file=file,
                ephemeral=True
        )
    #///////////////////////////////
    # Déplacement Rue vers Batiment
    #///////////////////////////////
    async def deplacer_rue_vers_batiment(interaction, vil, ru, bat):
        view = discord.ui.View()
        pieces = donne_list_pieces(vil, ru, bat)
        # creation bouton
        for y, pie in enumerate(pieces):
                bouton = discord.ui.Button(
                label=pie.nom,
                style=discord.ButtonStyle.primary
                )
          
                # lambda est pour se souvenir des valeur de nom
                #
                bouton.callback = lambda interaction, ville=vil, rue=ru, batiment=bat, nom=pie.nom: deplacer_rue_vers_piece(interaction, ctx.author.id, ville, rue, batiment, nom)
                
                # Ajouter les boutons
                view.add_item(bouton) 
        # Embed
        embed = discord.Embed(
                    title="Quel Pièce ?",
                    description="Choisis une pièce :",
                    color=discord.Color.red()
            )
        await ctx.send(embed=embed, view=view)
        
    #///////////////////////////////
    # Déplacement Rue vers Piece
    #///////////////////////////////
    async def deplacer_rue_vers_piece(interaction, id, v, r, bat, pie):
            
            modification_localisation_rue_vers_piece(str(id), v, bat, pie, r)
            # trouve l'image de la rue
    
            #print (Path(trouve_image_piece(v, r, bat, pie)))
            adresse = Path(trouve_image_piece(v, r, bat, pie))
            file = discord.File(BASE_DIR / adresse , filename= adresse.name)
            # envoie le message
            await interaction.response.send_message(
                    "Vous allez à " + pie,
                    file=file,
                    ephemeral=True
            )
        
    # Récupère la position
    position = get_localisation(ctx.author.id)

    #///////////////////////////////
    # Si à l'interieur (donc dans une piece)
    #///////////////////////////////
    if position[5] == False:
        # Autres pieces
        pieces = donne_list_pieces(position[1], position[4], position[2])
        
        # creation bouton
        for y, pie in enumerate(pieces):
            bouton = discord.ui.Button(
                    label=pie.nom,
                    style=discord.ButtonStyle.primary
            )
            # lambda est pour se souvenir des valeur de nom
            bouton.callback = lambda interaction, ville=position[1], rue=position[4], batiment=position[2], nom=pie.nom: deplacer_piece_vers_piece(interaction, ctx.author.id, ville, rue, batiment, nom)

             # Ajouter les boutons
            view.add_item(bouton) 
  


        rues_voisines = donne_list_rues_voisines(position[1], position[4])
        for ru in rues_voisines:
            bouton = discord.ui.Button(
                        label=ru,
                        style=discord.ButtonStyle.primary
                        )
            # lambda est pour se souvenir des valeur de nom
            bouton.callback = lambda interaction, ville=position[1], rue=ru: deplacer_piece_vers_rue(interaction, ctx.author.id, ville, rue)
            
            # Ajouter les boutons
            view.add_item(bouton) 
           
    #///////////////////////////////
    # Si dehors
    #///////////////////////////////
    else:
        # Les rues disponibles
        rues_voisines = donne_list_rues_voisines(position[1], position[4])
        for ru in rues_voisines:
                    bouton = discord.ui.Button(
                                label=ru,
                                style=discord.ButtonStyle.primary
                                )
                    # lambda est pour se souvenir des valeur de nom
                    bouton.callback = lambda interaction, nom=ru: deplacer_rue_vers_rue(interaction, ctx.author.id, position[1], nom)
                    
                    # Ajouter les boutons
                    view.add_item(bouton) 

        # Les batiments disponibles
        batiments = donne_list_batiment(position[1], position[4])
        for b in batiments : 
            
            bouton = discord.ui.Button(
                        label=b.nom,
                        style=discord.ButtonStyle.primary
            )
            # lambda est pour se souvenir des valeur de nom
            bouton.callback = lambda interaction, nom=b.nom: deplacer_rue_vers_batiment(interaction, position[1], position[4],nom)
                
            # Ajouter les boutons
            view.add_item(bouton) 



        
        


    # Embed
    embed = discord.Embed(
            title="Aide",
            description="Choisis une action :",
            color=discord.Color.red()
    )
    await ctx.send(embed=embed, view=view)

    
    
    




@bot.command()
async def aide(ctx):

    view = discord.ui.View()

    # Bouton 1
    bouton1 = discord.ui.Button(
        label="Informations",
        style=discord.ButtonStyle.primary
    )

    async def action1(interaction, nom):
        await interaction.response.send_message(
            "Bienvenue dans le jeu !" + nom,
            ephemeral=True
        )

    bouton1.callback = action1("test")
    bouton1.callback = lambda interaction: action1(interaction, "test")

    # Bouton 2
    bouton2 = discord.ui.Button(
        label="Localisation",
        style=discord.ButtonStyle.success
    )

    async def action2(interaction):

        position = get_localisation(interaction.user.id)

        await interaction.response.send_message(
            f"Ta position : {position}",
            ephemeral=True
        )

    bouton2.callback = action2

    # Ajouter les boutons
    view.add_item(bouton1)
    view.add_item(bouton2)

    # Embed
    embed = discord.Embed(
        title="Aide",
        description="Choisis une action :",
        color=discord.Color.red()
    )

    await ctx.send(embed=embed, view=view)
# ///////////////////////////////////////
# ////////////// LANCEMENT //////////////
# ///////////////////////////////////////

bot.run(TOKEN)