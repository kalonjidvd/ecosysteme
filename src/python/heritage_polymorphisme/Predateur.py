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
class Predateur(Faune):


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


    def manger(self, laProie):
        '''
            Implementation de la methode abstraite manger() herite du type de
            base Faune qui met en interaction des predateurs avec des proies
            pour permettre aux predateurs de se ressourcer.

            @param laPlante
        '''
        # Le predateur ne peut pas prendre plus d'energie que la proie n'en a :
        # la boucle s'arrete quand il est rassasie (energie > 99) OU quand la
        # proie n'a plus d'energie. La proie, une fois mangee, a une energie de 0.
        while self.getEnergie() <= 99 and laProie.getEnergie() > 0:
            self.setEnergie(self.getEnergie() + 1)
            laProie.setEnergie(laProie.getEnergie() - 1)
        laProie.setEnergie(0)

