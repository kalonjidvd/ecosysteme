#!/usr/bin/python
#-*- coding: utf-8 -*-

"""
Created on Wed Aug 31 10:13:39 2016
Last modified on Mon Dec 14 10:13:03 2026

@author: david KALONJi
@email : kalonji@nyonga.systems
"""

class Eau:

    __quantite = 68 

    def __init__(self):
        '''
            Constructeur de la classe Eau.
        '''  
        pass


    def getQuantite(self):
        '''
            Accesseur en lecture pour l attribut prive quantite.
        '''   
        return self.__quantite


    def setQuantite(self, quantite):
        '''
            Accesseur en ecriture pour l attribut prive quantite.

            @param quantite
        '''
        self.__quantite = quantite


    def diminuer(self, decroit):
        '''
            Permet la diminution de la quantite de l eau de la valeur passee
            comme argument.

            @param decroit
        '''
        self.__quantite -= decroit


    def evoluer(self):
        '''
            Permet l evaporation de l eau par la diminution de sa quantite de 20
            a chaque appel.
        '''
        self.__quantite -= 4
