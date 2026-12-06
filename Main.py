from Src.Donnees import charger_json
from Src.Carte import (
    creer_carte,
    afficher_carte,
    est_case_valide,
    placer_symbole,
)
from Src.Interface import (
    afficher_banniere,
    afficher_barre_ressources,
    demander_entier,
)
from Src.Batiments import (
    construire,
    ameliorer,
    production_fin_de_tour,
    victoire_atteinte,
)
from Src.Evenements import appliquer_evenement_tour


def afficher_menu_jeu():
    print("\nActions disponibles :")
    print("  1. Construire un batiment")
    print("  2. Ameliorer un batiment")
    print("  3. Deblayer un arbre")
    print("  4. Passer au tour suivant (production)")
    print("  5. Quitter la partie")


def choisir_et_construire(base):
    cles_batiments = []
    for cle in base["def_batiments"]:
        cles_batiments.append(cle)

    print("\nBatiments disponibles :")
    index = 0
    while index < len(cles_batiments):
        cle = cles_batiments[index]
        definition = base["def_batiments"][cle]
        print(f"  {index + 1}. {definition['nom']} ({definition['symbole']}) - Cout : {definition['cout']}")
        index = index + 1

    choix_bat = demander_entier(
        f"Choisir un batiment (1 a {len(cles_batiments)}) : ",
        1,
        len(cles_batiments),
    )
    id_bat = cles_batiments[choix_bat - 1]

    lignes = len(base["carte"])
    colonnes = 0
    if lignes > 0:
        colonnes = len(base["carte"][0])

    ligne = demander_entier(f"Ligne (0 a {lignes - 1}) : ", 0, lignes - 1)
    colonne = demander_entier(f"Colonne (0 a {colonnes - 1}) : ", 0, colonnes - 1)

    ok, message = construire(base, id_bat, ligne, colonne)
    print(message)


def choisir_et_ameliorer(base):
    lignes = len(base["carte"])
    colonnes = 0
    if lignes > 0:
        colonnes = len(base["carte"][0])

    ligne = demander_entier(f"Ligne du batiment (0 a {lignes - 1}) : ", 0, lignes - 1)
    colonne = demander_entier(f"Colonne du batiment (0 a {colonnes - 1}) : ", 0, colonnes - 1)

    ok, message = ameliorer(base, ligne, colonne)
    print(message)


def deblayer_arbre(base):
    config = base["config"]
    lignes = config["lignes"]
    colonnes = config["colonnes"]
    cout = config["cout_deblayage_arbre"]
    gain_bois = config["gain_bois_arbre"]
    symbole_arbre = config["symbole_arbre"]
    symbole_herbe = config["symbole_herbe"]

    if base["ressources"]["pieces"] < cout:
        print(f"Pas assez de pieces ({cout} requises).")
        return

    ligne = demander_entier(f"Ligne de l'arbre (0 a {lignes - 1}) : ", 0, lignes - 1)
    colonne = demander_entier(
        f"Colonne de l'arbre (0 a {colonnes - 1}) : ", 0, colonnes - 1
    )

    if not est_case_valide(base["carte"], ligne, colonne):
        print("Coordonnees invalides.")
        return

    if base["carte"][ligne][colonne] != symbole_arbre:
        print("Il n'y a pas d'arbre sur cette case.")
        return

    base["ressources"]["pieces"] = base["ressources"]["pieces"] - cout
    base["ressources"]["bois"] = base["ressources"]["bois"] + gain_bois
    placer_symbole(base["carte"], ligne, colonne, symbole_herbe)
    print(f"Arbre deblaye ! -{cout} pieces, +{gain_bois} bois.")


def lancer_jeu():
    config = charger_json("Data/Config.json")
    if config is None:
        return

    def_batiments = charger_json("Data/Batiments.json")
    if def_batiments is None:
        return

    ressources = {}
    for cle in config["ressources_depart"]:
        ressources[cle] = config["ressources_depart"][cle]

    carte = creer_carte(
        config["lignes"],
        config["colonnes"],
        config["nb_arbres_initiaux"],
        config["symbole_herbe"],
        config["symbole_arbre"],
    )

    base = {
        "config": config,
        "carte": carte,
        "ressources": ressources,
        "batiments": [],
        "def_batiments": def_batiments,
    }

    tour = 1
    tours_max = config["tours_max"]
    en_cours = True
    victoire = False

    while tour <= tours_max and en_cours and not victoire:
        afficher_banniere(config["nom_ferme"], tour, tours_max)
        afficher_barre_ressources(base["ressources"])
        afficher_carte(base["carte"])
        afficher_menu_jeu()

        choix = demander_entier("Votre choix (1 a 5) : ", 1, 5)

        if choix == 1:
            choisir_et_construire(base)
        elif choix == 2:
            choisir_et_ameliorer(base)
        elif choix == 3:
            deblayer_arbre(base)
        elif choix == 4:
            messages = production_fin_de_tour(base)
            for msg in messages:
                print("  ->", msg)

            message_evenement = appliquer_evenement_tour(tour, base["ressources"])
            if message_evenement is not None:
                print("  [Evenement] ->", message_evenement)

            if victoire_atteinte(base):
                print("Victoire ! Le Grand Marche est construit !")
                victoire = True
            else:
                tour = tour + 1
        elif choix == 5:
            print("Fin de la partie.")
            en_cours = False

    if not victoire and tour > tours_max:
        print("Nombre maximum de tours atteint ! Fin de la partie.")


lancer_jeu()
