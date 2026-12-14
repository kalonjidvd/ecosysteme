#!/usr/bin/python

"""
Created on Wed Aug 31 10:13:39 2016
Last modified on Mon Dec 14 10:13:03 2026

@author: david KALONJi
@email : kalonji@nyonga.systems
"""

'''
    Cette declaration permet d'importer tout les membres publics du type de
    base Faune
'''
from .Faune import Faune

'''
    Type derive (ou sous-classes, ou sous-type) de Faune. Declaration
    de l'heritage
'''
class Proie(Faune):


    def __init__(self, espece, energie):
        '''
            Constructeur de la classe Proie.
            En Python, tout les membres declares dans les types de base seront
            appeles comme des membres des types derives grace au self.
            A part le constructeur du type de base qui doit etre appele de
            maniere explicite.

            @param espece
            @param energie
        '''
        # appel du constructeur du type de base
        Faune.__init__(self, espece, energie)


    def manger(self, laPlante):
        '''
            Implementation de la methode abstraite manger() herite du type de
            base Faune qui met en interaction des proies avec des plantes pour
            permettre aux proies de se ressourcer.

            @param laPlante
        '''
        # La proie mange tant qu'elle a faim (energie <= 71) ET que la plante
        # est assez grande (quantite > 29). Si la plante est trop petite, la
        # proie arrete de manger au lieu d'attendre indefiniment.
        while self.energie <= 71 and laPlante.getQuantite() > 29:
            laPlante.diminuerDeQuantite(1)
            self.augmenterDEnergie(1)

