#!/usr/bin/python

"""
Created on Wed Aug 31 10:13:39 2016
Last modified on Mon Dec 14 10:13:03 2026

@author: david KALONJi
@email : kalonji@nyonga.systems
"""

'''
    Type de base (ou surtype, ou superclasse)
'''
class Faune:
    '''
        Les attribut de la superclasse doivent etre declares public pour
        etre accessibles dans les sous-classes. Absence des deux underscore
        devant les noms des attributs.
    '''
    energie = None
    espece = None


    def __init__(self, espece, energie):
        '''
            Constructeur de la classe Faune. Type de base abstrait (ou classe
            abstraite) a cause de la methode abstraite manger().

            @param espece
            @param energie
        '''
        self.espece = espece
        self.energie = energie


    def getEnergie(self):
        '''
            Accesseur en lecture pour l'attribut publique energie.
        '''
        return self.energie


    def setEnergie(self, energie):
        '''
            Accesseur en ecriture pour l'attribut publique energie.

            @param energie
        '''
        self.energie = energie


    def getEspece(self):
        '''
            Accesseur en lecture pour l'attribut publique espece.
        '''
        return self.espece


    def augmenterDEnergie(self, energie):
        '''
            Permet l'augmentation de l'energie des objets Faune de la valeur
            passee comme argument.

            @param energie
        '''
        self.energie += energie


    def boire(self, lePointDeau):
        '''
            Permet aux faunes d'entrer en interaction avec un objet de type Eau
            qui lui est passe comme argument pour s'abreuver. Ce qui entraine une
            diminution de la quantite de l'eau et une augmentation de l'energie
            des objets Faune.

            @param lePointDeau
        '''
        # La boucle s'arrete des que l'une des deux conditions devient fausse :
        # la faune n'a plus soif (energie > 50) OU le point d'eau est trop bas
        # (quantite <= 19). Sans la seconde condition, la boucle tournerait
        # indefiniment quand l'eau vient a manquer.
        while self.energie <= 50 and lePointDeau.getQuantite() > 19:
            lePointDeau.diminuerDeQuantite(3)
            self.energie += 3


    def manger(self, objetConsommable):
        '''
            Methode abstraite (sans Implementation, sans corps) a implementer
            dans les types derives (ou sous-classes, ou sous-types).

            @param objetConsommable
        '''
        return NotImplemented
