#!/usr/bin/python
# -*- coding: utf-8 -*-

"""
Created on Wed Aug 31 10:13:39 2016
Last modified on Mon Dec 14 10:13:03 2026

@author: david KALONJi
@email : kalonji@nyonga.systems
"""

lePointDeau = {'type': 'Eau', 'quantite': 68}
laPlante = {'type': 'Plante', 'espece': 'Manguier', 'taille': 64}
laProie = {'type': 'Proie', 'espece': 'Singe', 'energie': 29}
lePredateur = {'type': 'Predateur', 'espece': 'Lion', 'energie': 37}


def diminuer(laRessource, decroit):
    """Diminue la ressource et retourne True si la diminution a eu lieu."""
    if laRessource['type'] == 'Eau':
        if laRessource['quantite'] > decroit:
            laRessource['quantite'] -= decroit
            return True
    elif laRessource['type'] == 'Plante':
        if laRessource['taille'] > decroit:
            laRessource['taille'] -= decroit
            return True
    return False


def boire(laFaune, lEau):
    if laFaune['type'] == 'Proie':
        gain = 5
    elif laFaune['type'] == 'Predateur':
        gain = 3
    else:
        return

    while laFaune['energie'] <= 50:
        if lEau['quantite'] > 19 and diminuer(lEau, gain):
            laFaune['energie'] += gain
        else:
            break


def manger(laFaune, laRessource):
    if laFaune['type'] == 'Proie' and laRessource['type'] == 'Plante':
        while laFaune['energie'] <= 70:
            if laRessource['taille'] > 29 and diminuer(laRessource, 1):
                laFaune['energie'] += 1
            else:
                break
    elif laFaune['type'] == 'Predateur' and laRessource['type'] == 'Proie':
        while laFaune['energie'] < 99 and laRessource['energie'] > 0:
            laFaune['energie'] += 1
            laRessource['energie'] -= 1
        laRessource['energie'] = 0


def evoluer(lEau, laPlante):
    lEau['quantite'] = max(0, lEau['quantite'] - 4)
    laPlante['taille'] += 4


def afficher(libelle, valeur):
    print("%s : %d%%" % (libelle, valeur))


def main():
    print("\nVALEUR DE DEPART DES VARIABLES DE L'APPLICATION\n")
    print("la proie : espece = %s, energie = %d%%" % (laProie['espece'], laProie['energie']))
    print("le predateur : espece = %s, energie = %d%%" % (lePredateur['espece'], lePredateur['energie']))
    afficher("le point d'eau : quantite", lePointDeau['quantite'])
    afficher("la plante : taille", laPlante['taille'])

    print("\nDEMARRAGE DE L'APPLICATION...")

    print("\nla proie boit de l'eau...\n")
    boire(laProie, lePointDeau)
    afficher("L'energie de la proie est maintenant a", laProie['energie'])
    afficher("La quantite de l'eau est maintenant a", lePointDeau['quantite'])

    print("\nle predateur boit de l'eau...\n")
    boire(lePredateur, lePointDeau)
    afficher("L'energie du predateur est maintenant a", lePredateur['energie'])
    afficher("La quantite de l'eau a diminue a", lePointDeau['quantite'])

    print("\nla proie mange la plante...\n")
    manger(laProie, laPlante)
    afficher("L'energie de la proie a augmente a", laProie['energie'])
    afficher("Et la taille de la plante a diminue a", laPlante['taille'])

    print("\nle predateur mange la proie...\n")
    manger(lePredateur, laProie)
    afficher("L'energie du predateur est a", lePredateur['energie'])
    afficher("La proie est morte, son energie est a", laProie['energie'])

    print("\nLes ressources evoluent...\n")
    evoluer(lePointDeau, laPlante)
    afficher("L'eau s est evapore, sa quantite est maintenant a", lePointDeau['quantite'])
    afficher("La plante a pousse, sa taille est maintenant a", laPlante['taille'])


if __name__ == '__main__':
    main()
