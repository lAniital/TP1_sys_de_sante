class Compte:
    
    def __init__(self, numero: str, solde: float = 0.0, proprietaire = None):
        self.__numero = numero
        self.__solde = solde
        self.__proprietaire = proprietaire

    def deposer(self,montant: float)-> None:
        self.__solde += montant
    
    def retirer(self,montant: float)-> None:
        if montant <= self.__solde:
            self.__solde -= montant
        else:
            print("Solde insuffisant")
    
    def afficher_solde(self)-> None:
        print(f"Compte {self.__numero} - Solde : {self.__solde}€")
    
    def get_numero(self)-> str:
        return self.__numero
    
    def get_solde(self)-> float:
        return self.__solde