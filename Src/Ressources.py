def peut_payer(ressources, cout):
    for nom in cout:
        disponible = 0
        if nom in ressources:
            disponible = ressources[nom]
        if disponible < cout[nom]:
            return False
    return True


def payer(ressources, cout):
    if not peut_payer(ressources, cout):
        return False
    for nom in cout:
        ressources[nom] = ressources[nom] - cout[nom]
        if ressources[nom] < 0:
            ressources[nom] = 0
    return True


def cout_amelioration(cout_base, niveau):
    resultat = {}
    for nom in cout_base:
        resultat[nom] = cout_base[nom] * niveau
    return resultat
