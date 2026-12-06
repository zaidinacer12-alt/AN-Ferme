import random


def appliquer_evenement_tour(tour, ressources):
    # N'agit qu'une fois tous les 3 tours (tour 3, 6, 9, ...)
    if tour <= 0 or tour % 3 != 0:
        return None

    evenements = [
        # Evenements positifs (aident le joueur)
        {
            "nom": "Pluie benefique",
            "message": "La pluie fait pousser le ble (+8 ble).",
            "delta": {"ble": 8}
        },
        {
            "nom": "Client riche",
            "message": "Un client riche achete beaucoup de produits (+40 pieces).",
            "delta": {"pieces": 40}
        },
        {
            "nom": "Foire locale",
            "message": "Une foire met la ferme en valeur (+3 reputation).",
            "delta": {"reputation": 3}
        },
        # Evenements negatifs (perturbent la chaine de production sans faire perdre de pieces)
        {
            "nom": "Secheresse",
            "message": "La secheresse reduit le stock de ble (-5 ble).",
            "delta": {"ble": -5}
        },
        {
            "nom": "Renard",
            "message": "Un renard a vole des oeufs (-3 oeufs).",
            "delta": {"oeufs": -3}
        },
        {
            "nom": "Maladie du betail",
            "message": "Une maladie perturbe la production de lait (-3 lait).",
            "delta": {"lait": -3}
        }
    ]

    evenement = random.choice(evenements)
    deltas = evenement["delta"]

    for cle in deltas:
        valeur_actuelle = ressources.get(cle, 0)
        nouvelle_valeur = valeur_actuelle + deltas[cle]
        if nouvelle_valeur < 0:
            nouvelle_valeur = 0
        ressources[cle] = nouvelle_valeur

    return evenement["message"]
