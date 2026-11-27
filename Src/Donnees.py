import json


def charger_json(chemin):
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except FileNotFoundError:
        print(f"Erreur : le fichier '{chemin}' est introuvable.")
        return None
    except json.JSONDecodeError:
        print(f"Erreur : le fichier '{chemin}' contient un JSON invalide.")
        return None

if __name__ == "__main__":
    config = charger_json("data/config.json")
    if config is not None:
        print("Nom de la ferme :", config["nom_ferme"])
        print("Taille de la carte :", config["lignes"], "x", config["colonnes"])
        print("Tours max :", config["tours_max"])
