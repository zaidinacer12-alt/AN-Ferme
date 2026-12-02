from Src.Donnees import charger_json
from Src.Carte import (
    creer_carte,
    afficher_carte,
    est_case_valide,
    est_case_libre,
    placer_symbole,
)
from Src.Interface import (
    afficher_banniere,
    afficher_barre_ressources,
    afficher_menu,
    demander_entier,
)


def deblayer_arbre(carte, ressources, config):
    lignes = config["lignes"]
    colonnes = config["colonnes"]
    cout = config["cout_deblayage_arbre"]
    gain_bois = config["gain_bois_arbre"]
    symbole_arbre = config["symbole_arbre"]
    symbole_herbe = config["symbole_herbe"]

    if ressources["pieces"] < cout:
        print(f"Pas assez de pieces ({cout} requises).")
        return

    ligne = demander_entier(f"Ligne de l'arbre (0 a {lignes - 1}) : ", 0, lignes - 1)
    colonne = demander_entier(
        f"Colonne de l'arbre (0 a {colonnes - 1}) : ", 0, colonnes - 1
    )

    if not est_case_valide(carte, ligne, colonne):
        print("Coordonnees invalides.")
        return

    if carte[ligne][colonne] != symbole_arbre:
        print("Il n'y a pas d'arbre sur cette case.")
        return

    ressources["pieces"] = ressources["pieces"] - cout
    ressources["bois"] = ressources["bois"] + gain_bois
    placer_symbole(carte, ligne, colonne, symbole_herbe)
    print(f"Arbre deblaye ! -{cout} pieces, +{gain_bois} bois.")


def planter_ble_test(carte, ressources, config):
    lignes = config["lignes"]
    colonnes = config["colonnes"]
    symbole_herbe = config["symbole_herbe"]
    symbole_ble = config["symbole_ble"]

    if ressources["pieces"] < 15:
        print("Pas assez de pieces (15 requises).")
        return

    ligne = demander_entier(f"Ligne (0 a {lignes - 1}) : ", 0, lignes - 1)
    colonne = demander_entier(f"Colonne (0 a {colonnes - 1}) : ", 0, colonnes - 1)

    if not est_case_libre(carte, ligne, colonne, symbole_herbe):
        print("Cette case n'est pas libre.")
        return

    ressources["pieces"] = ressources["pieces"] - 15
    placer_symbole(carte, ligne, colonne, symbole_ble)
    print("Champ de ble (B) installe !")


def lancer_jeu():
    config = charger_json("Data/Config.json")
    if config is None:
        return

    nom_ferme = config["nom_ferme"]
    lignes = config["lignes"]
    colonnes = config["colonnes"]
    tours_max = config["tours_max"]
    nb_arbres = config["nb_arbres_initiaux"]
    symbole_herbe = config["symbole_herbe"]
    symbole_arbre = config["symbole_arbre"]

    ressources = {}
    for cle in config["ressources_depart"]:
        ressources[cle] = config["ressources_depart"][cle]

    carte = creer_carte(lignes, colonnes, nb_arbres, symbole_herbe, symbole_arbre)

    tour = 1
    en_cours = True

    while tour <= tours_max and en_cours:
        afficher_banniere(nom_ferme, tour, tours_max)
        afficher_barre_ressources(ressources)
        afficher_carte(carte)
        afficher_menu()

        choix = demander_entier("Votre choix (1 a 5) : ", 1, 5)

        if choix == 1:
            planter_ble_test(carte, ressources, config)
        elif choix == 2:
            deblayer_arbre(carte, ressources, config)
        elif choix == 3:
            print("Module marche a connecter.")
        elif choix == 4:
            print("Passage au tour suivant...")
            tour = tour + 1
        elif choix == 5:
            print("Fin de la partie.")
            en_cours = False

    if tour > tours_max:
        print("Nombre maximum de tours atteint ! Fin de la simulation.")


lancer_jeu()
