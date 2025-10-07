class Voiture:
    def __init__(self, marqu , couleu, vitess):
        self.__marque = marqu
        self.__couleur = couleu
        self.__vitesse = vitess
        

    def get_couleur(self):
        return self.__couleur

    def get_vitesse(self):
        return self.__vitesse
    
    def get_marque(self):
        return self.__marque

    def set_couleur(self, coul):
        self.__couleur = coul

    def set_vitesse(self, vites):
        self.__vitesse = vites
        
    def set_marque(self, marq):
        self.__marque = marq

    def accelerer(self,increment):
        self.__vitesse = self.__vitesse + increment
        
