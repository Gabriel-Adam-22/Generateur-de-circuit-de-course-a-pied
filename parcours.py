class Parcours:


    def __init__(self):
        self.distance = ""
        self.environement = ""
        self.denivele = ""
        self.localisation = "Grenoble"


    def verification(self):

        if not self.distance.isdigit() or not float(self.distance):
            self.distance = ""

        if not self.environement in ["ville", "montagne"]:
            self.environement = ""

        if not self.denivele in ["faible", "moyen", "fort"]:
                self.denivele = ""

        if self.distance != "" and self.denivele!= "" and self.localisation != "":
            return True
        else : 
            return False

        

