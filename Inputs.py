from parcours import Parcours

class Inputs_:
    def __init__(self):
        self.parcours = Parcours()


    def inputs(self):
        distance = input("Distance de la course (km) : ")

        environement = input("Dans quel environement voulez vous courir (city/mountain) : ")

        denivele = input("Quel dénivelé voulez vous courir (low/average/high) : ")

        self.parcours.distance = distance
        self.parcours.environement = environement
        self.parcours.denivele = denivele
        
        return self.parcours
    

    

        

    def result(self):
        
        if self.parcours.verification():

            return f"Vous voulez courir {self.parcours.distance} km, en {self.parcours.environement}, avec un dénivelé {self.parcours.denivele} ."
        
        else :
            return f"Les informations donnés sont incorrecte"
        
if __name__ == "__main__":
    Inputs_