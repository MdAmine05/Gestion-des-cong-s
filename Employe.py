class Employe:
    """
    Représente un employé de l'entreprise.
    Cette classe encapsule les données d'un employé et protège l'intégrité
    de son solde de congés.
    """
    
    def __init__(self, id_employe: int, matricule: str, nom: str, 
                 prenom: str, service: str, solde_conges: int):
        """Initialise un employé avec ses informations"""
        self._id = id_employe
        self._matricule = matricule
        self._nom = nom
        self._prenom = prenom
        self._service = service
        self._solde_conges = max(0, solde_conges)  # Le solde ne peut pas être négatif
    
    @property
    def id(self) -> int:
        """Retourne l'identifiant de l'employé"""
        return self._id
    
    @property
    def matricule(self) -> str:
        """Retourne le matricule de l'employé"""
        return self._matricule
    
    @property
    def nom(self) -> str:
        """Retourne le nom de l'employé"""
        return self._nom
    
    @property
    def prenom(self) -> str:
        """Retourne le prénom de l'employé"""
        return self._prenom
    
    @property
    def service(self) -> str:
        """Retourne le service de l'employé"""
        return self._service
    
    @property
    def solde_conges(self) -> int:
        """Retourne le solde de congés disponible"""
        return self._solde_conges
    
    def a_suffisamment_de_conges(self, nombre_jours: int) -> bool:
        """Vérifie si l'employé a assez de jours de congés disponibles"""
        return self._solde_conges >= nombre_jours
    
    def debiter_conges(self, nombre_jours: int) -> bool:
        """
        Débite le nombre de jours du solde de congés.
        Retourne True si l'opération réussit, False sinon.
        """
        if self.a_suffisamment_de_conges(nombre_jours):
            self._solde_conges -= nombre_jours
            return True
        return False
    
    def crediter_conges(self, nombre_jours: int):
        """Crédite le solde de congés (par exemple, en cas d'annulation)"""
        self._solde_conges += nombre_jours
    
    def __str__(self) -> str:
        """Représentation textuelle de l'employé"""
        return (f"{self._prenom} {self._nom} ({self._matricule}) - "
                f"{self._service} - Solde: {self._solde_conges} jours")
