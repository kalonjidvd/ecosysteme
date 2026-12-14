#!/usr/bin/python
#-*- coding: utf-8 -*-

"""
Created on Wed Aug 31 10:13:39 2016
Last modified on Mon Dec 14 10:13:03 2026

@author: david KALONJi
@email : kalonji@nyonga.systems
"""

'''
    Cette declaration permet d'importer tout les membres publics du type de base
    Ressource
'''
from Ressource import Ressource

'''
    Type derive (ou sous-classes, ou sous-type) de Ressource. Declaration
    de l'heritage
'''
class Eau(Ressource):


    def __init__(self, quantite):
        '''
            Constructeur de la classe Eau.
            En Python, tout les membres declares dans les superclasses seront
            appeles comme des membres des sous-classes grace au self.
            A part le constructeur de la superclasse qui doit etre appele de
            maniere explicite.

            @param quantite
        '''
        # appel du constructeur de la superclasse
        Ressource.__init__(self, quantite)


    def evoluer(self):
        '''
            Implementation de la methode abstraite evoluer() herite du type de
            base Ressource pour permettre l'evolution de l'etat de l'eau par l'
            evaporation en diminuant sa quantite de 2 a chaque appel.
        '''
        self.diminuerDeQuantite(2)
