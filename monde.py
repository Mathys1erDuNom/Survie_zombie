# ///////////////////////////////////////////////////
# /////////////////// ARCHITECTURE //////////////////
# ///////////////////////////////////////////////////

# temps en seconde
class Action: 
    def __init__(self, nom, cout_energie, temps):
        self.nom = nom
        self.cout_energie = cout_energie
        self.temps=temps

class Event:
    def __init__(self, nom, image):
        self.nom = nom
        self.image = image
        
class Piece:
    def __init__(self, nom, image, actions = list[Action], evenements = list[Event]):
        self.nom = nom
        self.image= image
        self.actions = actions
        self.evenements = evenements
        
    

class Batiment:
    def __init__(self, nom, pieces:list[Piece]):
        self.nom = nom
        self.pieces = pieces

class Rue:
    def __init__(self, nom, image, rues_voisines=list[str], actions = list[Action], evenements = list[Event], batiments=list[Batiment]):
        self.nom = nom
        self.image = image
        self.rues_voisines=rues_voisines
        self.actions=actions
        self.evenements=evenements
        self.batiments=batiments
        
class Ville:
    def __init__(self, nom, rues:list[Rue], difficulte):
        self.nom = nom
        self.rues = rues
        self.difficulte = difficulte

# /////////////////////////////////////////////////////
# /////////////////// Création Monde //////////////////
# /////////////////////////////////////////////////////


listes_actions = [Action("Fouiller ", 20, 600), Action("Se reposer",0,  1200)]
listes_evenements = [Event("Apparition Zombie", "k"), Event("Attaque d'un brigand", "k")]

# Rue A
liste_piece_armurerie_raccoun = [Piece("Accueil","images/raccoun/RueA/Armurerie/Accueil/accueil_armurerie.png", listes_actions, listes_evenements ), Piece("Reserve", "images/raccoun/RueA/Armurerie/Reserve/reserve_armurerie.png", listes_actions, listes_evenements )]
liste_piece_maire_raccoun = [Piece("Hall", "images/raccoun/RueA/Mairie/Hall/hall_mairie.png", listes_actions, listes_evenements ), Piece("Bureau","images/raccoun/RueA/Mairie/Bureau/bureau_mairie.png", listes_actions, listes_evenements )]
batiments_raccoun_rueA = [Batiment("Armurerie", liste_piece_armurerie_raccoun), Batiment("Mairie", liste_piece_maire_raccoun)]
rues_voisines_rueA= ["RueB"]


# Rue B
liste_piece_ecole_raccoun = [Piece("Salle de classe","images/raccoun/RueB/Ecole/Classe/classe_ecole.png", listes_actions, listes_evenements ), Piece("Bureau", "images/raccoun/RueB/Ecole/Bureau/bureau_ecole.png", listes_actions, listes_evenements )]
liste_piece_supermarche_raccoun = [Piece("Rayon", "images/raccoun/RueB/Supermarche/Rayon/rayon_supermarche.png", listes_actions, listes_evenements ), Piece("Bureau","images/raccoun/RueB/Supermarche/Bureau/bureau_supermarche.png", listes_actions, listes_evenements )]
batiments_raccoun_rueB = [Batiment("Ecole",liste_piece_ecole_raccoun), Batiment("Supermarche", liste_piece_supermarche_raccoun)]
rues_voisines_rueB= ["RueA"]


rues_raccoun = [Rue("RueA", "images/raccoun/RueA/rueA.png", rues_voisines_rueA, listes_actions, listes_evenements, batiments_raccoun_rueA), Rue("RueB", "images/raccoun/RueB/rueB.png", rues_voisines_rueB, listes_actions, listes_evenements, batiments_raccoun_rueB)]
ville_raccoun = Ville("Raccoun", rues_raccoun, 1)


villes = []
villes.append(ville_raccoun)



