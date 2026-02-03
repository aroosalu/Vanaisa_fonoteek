# suht ilus on see, kui klass on lausa eraldi failis
# selle tõmbame impordiga põhiprogrammi juurde
class Laul:
    # laulu loomisel anname väärtused pealkirjale ja esitajale
    def __init__(self, pealkiri, esitaja, loendur):
        self.pealkiri = pealkiri
        self.esitaja = esitaja
        self.loendur = int(loendur)
    
    # meetod, mis näitab laulu andmed meile sobival kujul
    def näita(self):
        print(f' - {self.esitaja} "{self.pealkiri}" (kuulanud  {self.loendur} korda)')
    
    def sort(self):
        listike = []
        for rida in Laul:
            listike.append(rida)
        näita()
        # return listike


