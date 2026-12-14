/*
 * File:   Nager.cpp
 * Author: David KALONJI
 * Email : kalonji@nyonga.systems
 *
 * Created on 26 aug 2016, 13:49
 * Last modified on Apr 20 16:42 2017
 */

 #include "Nager.h"

/**
 Implementation du type concret Nager de Mobilite.
 */
 
Nager::Nager(){} // Constructeur

void Nager::seMouvoir(Faune* laFaune)
{
    /**
     Pour afficher le type dynamique de l'animal.
     */
    const type_info& t = typeid(*laFaune);
    cout << t.name() << " : je nage..." << endl;
}

Nager::~Nager(){} // Destructeur
