class Client:
    def __init__(self, nom: str, prenom: str, email: str):
        self.__nom = nom
        self.__prenom = prenom
        self.__email = email
        self._comptes = []
        
        
    def ajouter_compte(self, compte)-> None:
        self._comptes.append(compte) 
        
    
    def afficher_comptes(self)-> None:
        print(f"Comptes de {self.__prenom} {self.__nom} :")
        for compte in self._comptes:
            compte.afficher_solde()
            
            
            