#!/usr/bin/python

"""
Created on Wed Aug 31 10:13:39 2016
Last modified on Mon Dec 14 10:13:03 2026

@author: david KALONJi
@email : kalonji@nyonga.systems
"""

class Proie:

    __espece = None # Doit etre initialisee lors de l appel du constructeur
    __energie = 29 # Initialisation de l'energie dans la definition de la classe


    def __init__(self, espece):
        '''
            Constructeur de la classe Proie.

            @param espece
        '''
        self.__espece = espece


    def getEspece(self, ):
        '''
            Accesseur en lecture pour l attribut prive espece.
        '''
        return self.__espece


    def getEnergie(self):
        '''
            Accesseur en lecture pour l attribut prive energie.
        '''
        return self.__energie


    def setEnergie(self, energie):
        '''
            Accesseur en ecriture pour l attribut prive energie.

            @param energie
        '''
        self.__energie = energie


    def augmenterDEnergie(self, energie):
        '''
            Permet l augmentation de l energie de la proie de la valeur passee
            comme argument.

            @param energie
        '''
        self.__energie += energie

    # L'energie de la proie ne peut pas depasser 100
    def boire(self, lePointDeau):
        '''
            Permet a une proie d entrer en interaction avec un objet de type Eau
            qui lui est passe comme argument pour s abreuver. Ce qui entraine une
            diminution de la quantite de l eau et une augmentation de l energie
            de la proie.

            @param lePointDeau
        '''
        # La proie boit tant qu'elle a soif (energie <= 50) ET que le point
        # d'eau est suffisant (quantite > 19). Sans la seconde condition, la
        # boucle tournerait indefiniment quand l'eau vient a manquer.
        while self.__energie <= 50 and lePointDeau.getQuantite() > 19:
            lePointDeau.diminuer(5)
            self.augmenterDEnergie(5)


    # L energie de la proie ne peut pas depasser 100
    def manger(self, laPlante):
        '''
            Permet a une proie d'entrer en interaction avec un objet de type Plante
            qui lui est passe comme argument pour se nourrir. Ce qui entraine une
            diminution de la taille de la plante et une augmentation de l'energie
            de la proie.

            @param laPlante
        '''
        # La proie mange tant qu'elle a faim (energie <= 71) ET que la plante
        # est assez grande (taille > 29).
        while self.__energie <= 71 and laPlante.getTaille() > 29:
            laPlante.diminuer(1)
            self.augmenterDEnergie(1)
