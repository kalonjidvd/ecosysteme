#!/usr/bin/python
#-*- coding: utf-8 -*-

"""
Created on Wed Aug 31 10:13:39 2016
Last modified on Mon Dec 14 10:13:03 2026

@author: david KALONJi
@email : kalonji@nyonga.systems
"""

# Importation de tous les membres des classes de la simulation
from Eau import Eau
from Plante import Plante
from Proie import Proie
from Predateur import Predateur

# Fonction principale, c'est le point d'entree de l'application
def main():
    '''
        Instanciation des objets de la simulation. La propriete __quantite de la
        classe Eau recoit une valeur par defaut lors de la definition meme de la
        dite classe. Memement pour la propriete privee __taille de la classe
        Plante, et aussi la propriete privee __energie des classes Proie et Predateur.
    '''
    lePointDeau = Eau()
    laPlante = Plante("Manguier")
    laProie = Proie("Singe")
    lePredateur = Predateur("Lion")

    print("\n\nECOSYSTEM SIMULATION...\n")

    print("\nla proie boit de l'eau...\n")
    laProie.boire(lePointDeau)

    print("la quantite de l'eau est : %d" % lePointDeau.getQuantite() + "%")
    print("L'energie de la proie est : %d" % laProie.getEnergie() + "%\n")

    print("le predateur boit de l'eau...\n")
    lePredateur.boire(lePointDeau)

    print("la quantite de l'eau est : %d" % lePointDeau.getQuantite() + "%")
    print("L'energie du predateur est : %d" % lePredateur.getEnergie() + "%\n")

    print("la proie mange la plante...\n")
    laProie.manger(laPlante)

    print("la taille de la plante est : %d" % laPlante.getTaille() + "%")
    print("L'energie de la proie est : %d" % laProie.getEnergie() + "%\n")

    print("le predateur mange la proie...\n")
    lePredateur.manger(laProie)

    print("l'energie de la proie est : %d" % laProie.getEnergie() + "%")
    print("l'energie du predateur est : %d" % lePredateur.getEnergie() + "%\n")

    print("L'eau s'evapore...")
    lePointDeau.evoluer()
    print("La plante croit...\n")
    laPlante.evoluer()

    print("la quantite de l'eau est : %d" % lePointDeau.getQuantite() + "%")
    print("la taille de la plante est : %d" % laPlante.getTaille() + "%")



if __name__ == '__main__':
    main()
