from Src.Carte import est_case_valide, est_case_libre, placer_symbole
from Src.Ressources import peut_payer, payer, cout_amelioration


def trouver_batiment(base, ligne, colonne):
    for bat in base["batiments"]:
        if bat["ligne"] == ligne and bat["colonne"] == colonne:
            return bat
    return None


def niveau_batiment(base, id_bat):
    meilleur = 0
    for bat in base["batiments"]:
        if bat["id"] == id_bat and bat["niveau"] > meilleur:
            meilleur = bat["niveau"]
    return meilleur


def prerequis_ok(base, id_bat):
    prerequis = base["def_batiments"][id_bat]["prerequis"]
    for id_requis in prerequis:
        if niveau_batiment(base, id_requis) < prerequis[id_requis]:
            return False
    return True


def victoire_atteinte(base):
    for bat in base["batiments"]:
        definition = base["def_batiments"][bat["id"]]
        if "victoire" in definition and definition["victoire"]:
            return True
    return False


def construire(base, id_bat, ligne, colonne):
    symbole_herbe = "."
    if "config" in base and "symbole_herbe" in base["config"]:
        symbole_herbe = base["config"]["symbole_herbe"]

    if not est_case_valide(base["carte"], ligne, colonne):
        return (False, "Coordonnees hors de la carte")

    if not est_case_libre(base["carte"], ligne, colonne, symbole_herbe):
        return (False, "Case occupee")

    definition = base["def_batiments"][id_bat]

    if not prerequis_ok(base, id_bat):
        return (False, "Prerequis manquants")

    if not peut_payer(base["ressources"], definition["cout"]):
        return (False, "Pas assez de ressources")

    payer(base["ressources"], definition["cout"])
    placer_symbole(base["carte"], ligne, colonne, definition["symbole"])

    nouveau_bat = {
        "id": id_bat,
        "ligne": ligne,
        "colonne": colonne,
        "niveau": 1,
    }
    base["batiments"].append(nouveau_bat)
    return (True, definition["nom"] + " construit")


def ameliorer(base, ligne, colonne):
    bat = trouver_batiment(base, ligne, colonne)
    if bat is None:
        return (False, "Aucun batiment ici")

    definition = base["def_batiments"][bat["id"]]
    if bat["niveau"] >= definition["niveau_max"]:
        return (False, "Niveau maximum atteint")

    cout = cout_amelioration(definition["cout"], bat["niveau"] + 1)
    if not peut_payer(base["ressources"], cout):
        return (False, "Pas assez de ressources")

    payer(base["ressources"], cout)
    bat["niveau"] = bat["niveau"] + 1
    return (True, definition["nom"] + " ameliore")


def production_fin_de_tour(base):
    messages = []
    for bat in base["batiments"]:
        definition = base["def_batiments"][bat["id"]]
        conso = cout_amelioration(definition["consommation"], bat["niveau"])
        prod = cout_amelioration(definition["production"], bat["niveau"])

        if peut_payer(base["ressources"], conso):
            payer(base["ressources"], conso)
            for nom_ressource in prod:
                if nom_ressource not in base["ressources"]:
                    base["ressources"][nom_ressource] = 0
                base["ressources"][nom_ressource] = (
                    base["ressources"][nom_ressource] + prod[nom_ressource]
                )
            messages.append(definition["nom"] + " a produit")
        else:
            messages.append(definition["nom"] + " est a l'arret")
    return messages
