#!/usr/bin/python

"""
Created on Wed Aug 31 10:13:39 2016
Last modified on Mon Dec 14 10:13:03 2026

@author: david KALONJi
@email : kalonji@nyonga.systems
"""

class Predateur:

    __espece = None # Doit etre initialisee lors de l appel du constructeur
    __energie = 37  # initialisation de l'energie dans la definition de la classe



    def __init__(self, espece):
        '''
            Constructeur de la classe Predateur.

            @param espece
        '''
        self.__espece = espece


    def getEspece(self, ):
        '''
            Accesseur en lecture pour l'attribut prive espece.
        '''
        return self.__espece


    def getEnergie(self, ):
        '''
            Accesseur en lecture pour l'attribut prive energie.
        '''
        return self.__energie


    def setEnergie(self, energie):
        '''
            Accesseur en ecriture pour l'attribut prive energie.

            @param energie
        '''
        self.__energie = energie


    def augmenterDEnergie(self, energie):
        '''
            Permet l'augmentation de l'energie du predateur de la valeur passee
            comme argument.

            @param energie
        '''
        self.__energie += energie


    # L'énergie du prédateur ne peut pas dépasser 100 par sa méthode boire
    def boire(self, lePointDeau):
        '''
            Permet a un predateur d'entrer en interaction avec un objet de type
            Eau qui lui est passe comme argument pour s'abreuver. Ce qui entraine
            une diminution de la quantite de l'eau et une augmentation de
            l'energie du predateur.

            @param lePointDeau
        '''
        # Le predateur boit tant qu'il a soif (energie <= 50) ET que le point
        # d'eau est suffisant (quantite > 19).
        while self.__energie <= 50 and lePointDeau.getQuantite() > 19:
            lePointDeau.diminuer(3)
            self.augmenterDEnergie(3)


    def manger(self, laProie):
        '''
            Permet a un predateur d'entrer en interaction avec un objet de type
            Proie qui lui est passe comme arguement pour se nourrir. Ce qui entraine
            une diminution de l'energie de la proie et une augmentation de
            l'energie du predateur.

            @param laProie
        '''
        # Le predateur ne peut pas prendre plus d'energie que la proie n'en a :
        # il s'arrete quand il est rassasie (energie > 99) OU quand la proie
        # n'a plus d'energie. La proie, une fois mangee, a une energie de 0.
        while self.getEnergie() <= 99 and laProie.getEnergie() > 0:
            self.setEnergie(self.getEnergie() + 1)
            laProie.setEnergie(laProie.getEnergie() - 1)
        laProie.setEnergie(0)
