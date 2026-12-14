#!/usr/bin/python
#-*- coding: utf-8 -*-

"""
Created on Wed Aug 31 10:13:39 2016
Last modified on Mon Dec 14 10:13:03 2026

@author: david KALONJi
@email : kalonji@nyonga.systems
"""

class Plante:

    __espece = None # Doit etre initialisee lors de l appel du constructeur
    __taille = 64 # Initialisation de la taille dans la definition de la classe


    def __init__(self, espece):
        '''
            Constructeur de la classe Plante.

            @param espece
        '''
        self.__espece = espece


    def getTaille(self):
        '''
            Accesseur en lecture pour l'attribut prive taille.
        '''
        return self.__taille


    def setTaille(self, taille):
        '''
            Accesseur en ecriture pour l'attribut prive taille.

            @param taille
        '''
        self.__taille = taille


    def diminuer(self, decroit):
        '''
            Permet la diminution de la taille de la plante de la valeur passee
            comme argument.

            @param decroit
        '''
        self.__taille -= decroit


    def evoluer(self):
        '''
            Permet la croissance de la plante par l'augmentation de sa taille de
            20 a chaque appel.
        '''
        self.__taille += 4
