
from abc import ABC, abstractmethod
from datetime import datetime, timedelta
from typing import Optional
from Employe import *
class DemandeConge(ABC):
    """
    Classe abstraite de base pour toutes les demandes de congé.
    Elle définit le comportement commun et les méthodes que chaque type
    de congé doit implémenter.
    """
    
    STATUT_EN_ATTENTE = "En attente"
    STATUT_ACCEPTE = "Accepté"
    STATUT_REFUSE = "Refusé"
    
    def __init__(self, id_demande: Optional[int], employe: Employe, 
                 date_debut: str, date_fin: str, commentaire: str = ""):
        """Initialise une demande de congé"""
        self._id = id_demande
        self._employe = employe
        self._date_debut = datetime.strptime(date_debut, "%Y-%m-%d")
        self._date_fin = datetime.strptime(date_fin, "%Y-%m-%d")
        self._statut = self.STATUT_EN_ATTENTE
        self._commentaire = commentaire
        
        # Validation des dates
        if self._date_fin < self._date_debut:
            raise ValueError("La date de fin doit être postérieure à la date de début")
    
    @property
    def id(self) -> Optional[int]:
        """Retourne l'identifiant de la demande"""
        return self._id
    
    @id.setter
    def id(self, value: int):
        """Définit l'identifiant de la demande (utilisé après insertion en base)"""
        self._id = value
    
    @property
    def employe(self) -> Employe:
        """Retourne l'employé concerné par la demande"""
        return self._employe
    
    @property
    def date_debut(self) -> datetime:
        """Retourne la date de début"""
        return self._date_debut
    
    @property
    def date_fin(self) -> datetime:
        """Retourne la date de fin"""
        return self._date_fin
    
    @property
    def statut(self) -> str:
        """Retourne le statut actuel de la demande"""
        return self._statut
    
    @property
    def commentaire(self) -> str:
        """Retourne le commentaire associé à la demande"""
        return self._commentaire
    
    def calculer_nombre_jours(self) -> int:
        """
        Calcule le nombre de jours de la demande (jours ouvrables).
        Méthode de base qui compte tous les jours sauf les week-ends.
        """
        jours = 0
        date_courante = self._date_debut
        
        while date_courante <= self._date_fin:
            # On ne compte que les jours de semaine (lundi=0 à vendredi=4)
            if date_courante.weekday() < 5:
                jours += 1
            date_courante += timedelta(days=1)
        
        return jours
    
    @abstractmethod
    def get_type_conge(self) -> str:
        """Retourne le type de congé (à implémenter dans les sous-classes)"""
        pass
    
    @abstractmethod
    def calculer_jours_a_debiter(self) -> int:
        """
        Calcule le nombre de jours à débiter du solde.
        Certains types de congés peuvent avoir des règles différentes.
        """
        pass
    
    def est_valide(self) -> bool:
        """
        Vérifie si la demande est valide.
        Par défaut, vérifie si l'employé a suffisamment de jours.
        """
        jours_necessaires = self.calculer_jours_a_debiter()
        return self._employe.a_suffisamment_de_conges(jours_necessaires)
    
    def accepter(self) -> bool:
        """Accepte la demande si elle est valide"""
        if not self.est_valide():
            self._statut = self.STATUT_REFUSE
            return False
        
        jours_a_debiter = self.calculer_jours_a_debiter()
        if self._employe.debiter_conges(jours_a_debiter):
            self._statut = self.STATUT_ACCEPTE
            return True
        
        self._statut = self.STATUT_REFUSE
        return False
    
    def refuser(self):
        """Refuse la demande"""
        self._statut = self.STATUT_REFUSE
    
    def __str__(self) -> str:
        """Représentation textuelle de la demande"""
        return (f"[{self.get_type_conge()}] {self._employe.prenom} {self._employe.nom} - "
                f"Du {self._date_debut.strftime('%d/%m/%Y')} "
                f"au {self._date_fin.strftime('%d/%m/%Y')} "
                f"({self.calculer_nombre_jours()} jours) - Statut: {self._statut}")
    

class CongeAnnuel(DemandeConge):
    """
    Représente un congé annuel payé classique.
    Les jours sont décomptés normalement du solde.
    """
    
    def get_type_conge(self) -> str:
        return "Annuel"
    
    def calculer_jours_a_debiter(self) -> int:
        """Pour les congés annuels, on débite tous les jours ouvrables"""
        return self.calculer_nombre_jours()


class CongeExceptionnel(DemandeConge):
    """
    Représente un congé exceptionnel (mariage, naissance, décès, etc.).
    Ces congés sont généralement courts et ne débitent pas le solde normal.
    """
    
    def get_type_conge(self) -> str:
        return "Exceptionnel"
    
    def calculer_jours_a_debiter(self) -> int:
        """
        Les congés exceptionnels ne débitent pas le solde de congés annuels.
        Ils sont accordés en plus.
        """
        return 0
    
    def est_valide(self) -> bool:
        """
        Les congés exceptionnels sont toujours valides en termes de solde,
        mais limités à 5 jours maximum.
        """
        return self.calculer_nombre_jours() <= 5

class CongeMaladie(DemandeConge):
    """
    Représente un arrêt maladie.
    Ces congés ne débitent pas le solde et peuvent nécessiter un justificatif.
    """
    
    def get_type_conge(self) -> str:
        return "Maladie"
    
    def calculer_jours_a_debiter(self) -> int:
        """Les congés maladie ne débitent pas le solde de congés"""
        return 0
    
    def est_valide(self) -> bool:
        """
        Les congés maladie sont toujours valides.
        Dans un système réel, on vérifierait la présence d'un certificat médical.
        """
        return True