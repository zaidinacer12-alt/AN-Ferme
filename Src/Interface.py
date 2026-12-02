def afficher_banniere(nom_ferme, tour, tours_max):
    ligne_bord = ""
    for i in range(68):
        ligne_bord = ligne_bord + "="

    print(ligne_bord)
    print(f"  {nom_ferme.upper()}  |  Tour : {tour} / {tours_max}")
    print(ligne_bord)


def afficher_barre_ressources(ressources):
    pieces = ressources.get("pieces", 0)
    ble = ressources.get("ble", 0)
    oeufs = ressources.get("oeufs", 0)
    lait = ressources.get("lait", 0)
    bois = ressources.get("bois", 0)
    reputation = ressources.get("reputation", 0)

    barre = (
        f"Pieces : {pieces} | "
        f"Ble : {ble} | "
        f"Oeufs : {oeufs} | "
        f"Lait : {lait} | "
        f"Bois : {bois} | "
        f"Reputation : {reputation}"
    )

    separateur = ""
    for i in range(len(barre)):
        separateur = separateur + "-"

    print(separateur)
    print(barre)
    print(separateur)


def afficher_menu():
    print("\nActions disponibles :")
    print("  1. Construire un batiment")
    print("  2. Deblayer un arbre")
    print("  3. Voir le marche / vendre des ressources")
    print("  4. Passer au tour suivant")
    print("  5. Sauvegarder et quitter")


def demander_entier(message, minimum, maximum):
    while True:
        saisie = input(message).strip()
        if saisie.isdigit():
            valeur = int(saisie)
            if minimum <= valeur <= maximum:
                return valeur
        print(f"Entree invalide. Veuillez entrer un nombre entre {minimum} et {maximum}.")
