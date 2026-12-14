#!/usr/bin/python
#-*- coding: utf-8 -*-

"""
Created on Wed Aug 31 10:13:39 2016
Last modified on Mon Dec 14 10:13:03 2026

@author: david KALONJi
@email : kalonji@nyonga.systems
"""

'''
    Type de base (ou surtype, ou superclasse)
'''
class Ressource:

    '''
        L'attribut de la superclasse doit etre declare public pour etre
        accessible dans les sous-classes. Absence des deux underscore devant
        le nom des attributs.
    '''
    quantite = None


    def __init__(self, quantite):
        '''
            Constructeur de la classe Ressource. Type de base abstrait (ou classe
            abstraite) a cause de la methode abstraite evoluer().

            @param quantite
        '''
        self.quantite = quantite


    def getQuantite(self):
        '''
            Accesseur en lecture pour l'attribut publique quantite.
        '''
        return self.quantite


    def setQuantite(self, quantite):
        '''
            Accesseur en ecriture pour l'attribut publique quantite.
        '''
        self.quantite = quantite


    def diminuerDeQuantite(self, quantite):
        '''
            Permet la diminution de la quantite des ressources de la valeur
            passee comme argument.

            @param quantite
        '''
        self.quantite -= quantite


    def evoluer(self):
        '''
            Methode abstraite (sans Implementation, sans corps) a implementer
            dans les types derives (ou sous-classes, ou sous-types).
        '''
        return NotImplemented
