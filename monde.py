# ///////////////////////////////////////////////////
# /////////////////// ARCHITECTURE //////////////////
# ///////////////////////////////////////////////////

class Action: 
    def __init__(self, nom, cout_energie):
        self.nom = nom
        self.cout_energie = cout_energie

class Event:
    def __init__(self, nom, image):
        self.nom = nom
        self.image = image
        
class Piece:
    def __init__(self, nom, actions = list[Action], evenements = list[Event]):
        self.nom = nom
        self.actions = actions
        self.evenements = evenements

class Batiment:
    def __init__(self, nom, pieces:list[Piece]):
        self.nom = nom
        self.pieces = pieces


class Ville:
    def __init__(self, nom, batiments:list[Batiment], difficulte):
        self.nom = nom
        self.batiments = batiments
        self.difficulte = difficulte

# /////////////////////////////////////////////////////
# /////////////////// Création Monde //////////////////
# /////////////////////////////////////////////////////


se_battre = Action("Se battre", 30)
action_chambre = []
action_chambre.append(se_battre)

appararition_zombie = Event("zombie apparition", "/")
event_chambre = []
event_chambre.append(appararition_zombie)

chambre = Piece("chambre", action_chambre, event_chambre)