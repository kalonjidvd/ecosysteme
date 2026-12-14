#!/usr/bin/python
#-*- coding: utf-8 -*-

"""
Created on Wed Aug 31 10:13:39 2016
Last modified on Mon Dec 14 10:13:03 2026

@author: david KALONJi
@email : kalonji@nyonga.systems
"""

'''
    Cette declaration permet d'importer tout les membres publics du type de
    base Ressource
'''
from Ressource import Ressource

'''
    Type derive (ou sous-classes, ou sous-type) de Ressource. Declaration
    de l'heritage
'''
class Plante(Ressource):

    __espece = None


    def __init__(self, quantite, espece):
        '''
            Constructeur de la classe Plante.
            En Python, tout les membres declares dans les superclasses seront
            appeles comme des membres des sous-classes grace au self.
            A part le constructeur de la superclasse qui doit etre appele de
            maniere explicite.

            @param quantite
            @param espece
        '''
        # appel du constructeur de la superclasse
        Ressource.__init__(self, quantite)
        # initialisation de l'attribut prive espece
        self.__espece = espece


    def getEspece(self):
        '''
            Accesseur en lecture pour l'attribut prive espece.
        '''
        return self.__espece


    def croitre(self, quantite):
        '''
            Permet la croissance de la plante par l'augmentation de sa taille de
            20 a chaque appel.
        '''
        self.quantite += quantite


    def evoluer(self):
        '''
            Implementation de la methode abstraite evoluer() herite du type de
            base Ressource pour permettre l'evaporation de l'eau par la
            diminution de sa quantite de 1 a chaque appel.
        '''
        self.croitre(1)
