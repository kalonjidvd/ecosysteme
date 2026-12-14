#!/usr/bin/python
#-*- coding: utf-8 -*-

"""
Created on Wed Aug 31 10:13:39 2016
Last modified on Mon Dec 14 10:13:03 2026

@author: david KALONJi
@email : kalonji@nyonga.systems
"""

# Importations des membres des types derives concrets
from Plante import Plante
from Eau import Eau
from Proie import Proie
from Predateur import Predateur

# Fonction principale
def main():
    '''
        Instanciation des objets des types concrets par l'appel des
        constructeurs.
    '''
    lePointDeau = Eau(68)
    laPlante = Plante(64, "Manguier")
    laProie = Proie("Singe", 29)
    lePredateur = Predateur("Lion", 37)

    '''
        Creation d'une liste lesRessources a l'aide des curly braces pour contenir
        les objets Ressource qui seront sujets au polymorphisme.
    '''
    lesRessources = {}
    lesRessources[0] = lePointDeau
    lesRessources[1] = laPlante

    print("\n\nECOSYSTEM SIMULATION...\n")

    print("\nlaPlante : type = %s, quantite = %d"
        % (laPlante.getEspece(), laPlante.getQuantite()) + "%\n")

    print("lePointDeau : quantite = %d"
        % (lePointDeau.getQuantite())+ "%\n")

    print("laProie : espece = %s, energie = %d"
        % (laProie.getEspece(), laProie.getEnergie()) + "%\n")

    print("lePredateur : espece = %s, energie = %d"
        % (lePredateur.getEspece(), lePredateur.getEnergie()) + "%\n")

    print("\nla proie boit de l'eau...\n")
    laProie.boire(lePointDeau)

    print("la quantité de l'eau est : %d"
        % (lePointDeau.getQuantite()) + "%")
    print("L'énergie de la proie est : %d"
        % (laProie.getEnergie()) + "%\n")

    print("le prédateur boit de l'eau...\n")
    lePredateur.boire(lePointDeau)

    print("la quantité de l'eau est : %d"
        % lePointDeau.getQuantite() + "%")
    print("L'énergie du prédateur est : %d"
        % lePredateur.getEnergie() + "%\n")

    print("la proie mange la plante...\n")
    laProie.manger(laPlante)

    print("la quantite de la plante est : %d"
        % laPlante.getQuantite() + "%")
    print("L'énergie de la proie est : %d"
        % laProie.getEnergie() + "%\n")

    print("le prédateur mange la proie...\n")
    lePredateur.manger(laProie)

    print("l'énergie de la proie est : %d"
        % laProie.getEnergie() + "%")
    print("l'énergie du prédateur est : %d"
        % lePredateur.getEnergie() + "%\n")

    print("Les ressources evoluent...\n")
    i = 0
    while i < len(lesRessources):
        lesRessources[i].evoluer()
        i += 1

    print("la quantité de l'eau est : %d"
        % lePointDeau.getQuantite() + "%")
    print("la quantite de la plante est : %d"
        % laPlante.getQuantite() + "%")


if __name__ == '__main__':
    main()
