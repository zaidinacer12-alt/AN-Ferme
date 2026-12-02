import random

VERT = "\033[92m"
OR = "\033[93m"
REINIT = "\033[0m"


def colorer_symbole(symbole):
    if symbole == "A":
        return f"{VERT}{symbole}{REINIT}"
    if symbole == "B":
        return f"{OR}{symbole}{REINIT}"
    return symbole


def creer_carte(lignes, colonnes, nb_arbres, symbole_herbe, symbole_arbre):
    carte = []
    for r in range(lignes):
        ligne_actuelle = []
        for c in range(colonnes):
            ligne_actuelle.append(symbole_herbe)
        carte.append(ligne_actuelle)

    cases_disponibles = []
    for r in range(lignes):
        for c in range(colonnes):
            cases_disponibles.append((r, c))

    nb_a_placer = min(nb_arbres, len(cases_disponibles))
    cases_arbres = random.sample(cases_disponibles, nb_a_placer)

    for r, c in cases_arbres:
        carte[r][c] = symbole_arbre

    return carte


def afficher_carte(carte):
    nb_lignes = len(carte)
    nb_colonnes = 0
    if nb_lignes > 0:
        nb_colonnes = len(carte[0])

    entete_cols = "    "
    for c in range(nb_colonnes):
        entete_cols = entete_cols + f"{c:2d} "
    print(entete_cols)

    for r in range(nb_lignes):
        contenu_ligne = ""
        for c in range(nb_colonnes):
            symbole_colore = colorer_symbole(carte[r][c])
            contenu_ligne = contenu_ligne + f" {symbole_colore} "
        print(f"{r:2d} |{contenu_ligne}|")

    print(
        f"\nLegende : . = herbe libre | {colorer_symbole('A')} = arbre | {colorer_symbole('B')} = ble"
    )


def est_case_valide(carte, ligne, colonne):
    if not carte or not carte[0]:
        return False
    return 0 <= ligne < len(carte) and 0 <= colonne < len(carte[0])


def est_case_libre(carte, ligne, colonne, symbole_herbe):
    if not est_case_valide(carte, ligne, colonne):
        return False
    return carte[ligne][colonne] == symbole_herbe


def placer_symbole(carte, ligne, colonne, symbole):
    if not est_case_valide(carte, ligne, colonne):
        return False
    carte[ligne][colonne] = symbole
    return True
