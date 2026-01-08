
from typing import Optional
from DatabaseManager import DatabaseManager
from Employe import *
from DemandeConge import *

class GestionConges:
    """
    Classe principale de gestion des congés.
    Elle coordonne les opérations métier et fait le lien entre les objets
    et la base de données.
    """
    
    def __init__(self, db_manager: DatabaseManager):
        """Initialise le système de gestion avec un gestionnaire de base de données"""
        self._db = db_manager
        self._employes_cache = {}  # Cache pour éviter les requêtes répétées
    
    def ajouter_employe(self, matricule: str, nom: str, prenom: str,
                        service: str, solde_conges: int = 22) -> Optional[Employe]:
        """
        Crée un nouvel employé dans le système.
        Retourne l'objet Employe créé ou None en cas d'échec.
        """
        employe_id = self._db.inserer_employe(matricule, nom, prenom, service, solde_conges)
        
        if employe_id:
            employe = Employe(employe_id, matricule, nom, prenom, service, solde_conges)
            self._employes_cache[employe_id] = employe
            print(f"✓ Employé {prenom} {nom} ajouté avec succès (ID: {employe_id})")
            return employe
        
        return None
    
    def obtenir_employe(self, employe_id: int) -> Optional[Employe]:
        """Récupère un employé par son ID (utilise le cache si possible)"""
        if employe_id in self._employes_cache:
            return self._employes_cache[employe_id]
        
        data = self._db.obtenir_employe(employe_id)
        if data:
            employe = Employe(
                data['id'], data['matricule'], data['nom'],
                data['prenom'], data['service'], data['solde_conges']
            )
            self._employes_cache[employe_id] = employe
            return employe
        
        return None
    
    def obtenir_employe_par_matricule(self, matricule: str) -> Optional[Employe]:
        """Récupère un employé par son matricule"""
        data = self._db.obtenir_employe_par_matricule(matricule)
        if data:
            return self.obtenir_employe(data['id'])
        return None
    
    def creer_demande(self, employe_id: int, date_debut: str, date_fin: str,
                      type_conge: str, commentaire: str = "") -> Optional[DemandeConge]:
        """
        Crée une nouvelle demande de congé.
        Le type de congé détermine quelle sous-classe sera instanciée.
        """
        employe = self.obtenir_employe(employe_id)
        if not employe:
            print(f"✗ Employé avec l'ID {employe_id} introuvable")
            return None
        
        try:
            # Création de l'objet demande selon le type
            demande = None
            if type_conge == "Annuel":
                demande = CongeAnnuel(None, employe, date_debut, date_fin, commentaire)
            elif type_conge == "Exceptionnel":
                demande = CongeExceptionnel(None, employe, date_debut, date_fin, commentaire)
            elif type_conge == "Maladie":
                demande = CongeMaladie(None, employe, date_debut, date_fin, commentaire)
            else:
                print(f"✗ Type de congé '{type_conge}' non reconnu")
                return None
            
            # Vérification de validité avant insertion
            if not demande.est_valide():
                print(f"✗ Demande invalide : solde insuffisant ou contrainte non respectée")
                return None
            
            # Insertion dans la base de données
            demande_id = self._db.inserer_demande(
                employe_id, date_debut, date_fin,
                type_conge, DemandeConge.STATUT_EN_ATTENTE, commentaire
            )
            
            if demande_id:
                demande.id = demande_id
                print(f"✓ Demande de congé créée avec succès (ID: {demande_id})")
                return demande
            
        except ValueError as e:
            print(f"✗ Erreur de validation : {e}")
        except Exception as e:
            print(f"✗ Erreur lors de la création de la demande : {e}")
        
        return None
    
    def traiter_demande(self, demande_id: int, accepter: bool, 
                        responsable: str = "RH") -> bool:
        """
        Traite une demande de congé (acceptation ou refus).
        Si acceptée, le solde de l'employé est mis à jour.
        """
        data_demande = self._db.obtenir_demande(demande_id)
        if not data_demande:
            print(f"✗ Demande {demande_id} introuvable")
            return False
        
        employe = self.obtenir_employe(data_demande['employe_id'])
        if not employe:
            print(f"✗ Employé introuvable pour la demande {demande_id}")
            return False
        
        # Reconstruction de l'objet demande
        type_conge = data_demande['type_conge']
        demande = None
        
        try:
            if type_conge == "Annuel":
                demande = CongeAnnuel(
                    demande_id, employe, data_demande['date_debut'],
                    data_demande['date_fin'], data_demande['commentaire']
                )
            elif type_conge == "Exceptionnel":
                demande = CongeExceptionnel(
                    demande_id, employe, data_demande['date_debut'],
                    data_demande['date_fin'], data_demande['commentaire']
                )
            elif type_conge == "Maladie":
                demande = CongeMaladie(
                    demande_id, employe, data_demande['date_debut'],
                    data_demande['date_fin'], data_demande['commentaire']
                )
        except Exception as e:
            print(f"✗ Erreur lors de la reconstruction de la demande : {e}")
            return False
        
        # Traitement de la demande
        if accepter:
            if demande.accepter():
                # Mise à jour du solde en base
                self._db.mettre_a_jour_solde(employe.id, employe.solde_conges)
                self._db.mettre_a_jour_statut_demande(demande_id, DemandeConge.STATUT_ACCEPTE)
                print(f"✓ Demande {demande_id} acceptée par {responsable}")
                print(f"  Nouveau solde de {employe.prenom} {employe.nom}: {employe.solde_conges} jours")
                return True
            else:
                self._db.mettre_a_jour_statut_demande(demande_id, DemandeConge.STATUT_REFUSE)
                print(f"✗ Demande {demande_id} refusée : conditions non remplies")
                return False
        else:
            demande.refuser()
            self._db.mettre_a_jour_statut_demande(demande_id, DemandeConge.STATUT_REFUSE)
            print(f"✓ Demande {demande_id} refusée par {responsable}")
            return True
    
    def lister_demandes_en_attente(self):
        """Affiche toutes les demandes en attente de traitement"""
        demandes = self._db.obtenir_demandes_par_statut(DemandeConge.STATUT_EN_ATTENTE)
        
        if not demandes:
            print("\n📋 Aucune demande en attente")
            return
        
        print(f"\n📋 Demandes en attente ({len(demandes)}):")
        print("=" * 80)
        for d in demandes:
            print(f"ID {d['id']:3d} | {d['prenom']} {d['nom']:15s} | "
                  f"{d['type_conge']:12s} | {d['date_debut']} → {d['date_fin']} | "
                  f"{d['service']}")
    
    def lister_demandes_employe(self, employe_id: int):
        """Affiche l'historique des demandes d'un employé"""
        employe = self.obtenir_employe(employe_id)
        if not employe:
            print(f"✗ Employé {employe_id} introuvable")
            return
        
        demandes = self._db.obtenir_demandes_employe(employe_id)
        
        print(f"\n📋 Historique des demandes de {employe.prenom} {employe.nom}")
        print(f"   Solde actuel: {employe.solde_conges} jours")
        print("=" * 80)
        
        if not demandes:
            print("   Aucune demande enregistrée")
            return
        
        for d in demandes:
            print(f"ID {d['id']:3d} | {d['type_conge']:12s} | "
                  f"{d['date_debut']} → {d['date_fin']} | {d['statut']:12s}")
            if d['commentaire']:
                print(f"       Commentaire: {d['commentaire']}")
    
    def afficher_tous_employes(self):
        """Affiche la liste de tous les employés avec leur solde"""
        employes = self._db.obtenir_tous_employes()
        
        print(f"\n👥 Liste des employés ({len(employes)}):")
        print("=" * 80)
        for e in employes:
            print(f"{e['matricule']:6s} | {e['prenom']} {e['nom']:15s} | "
                  f"{e['service']:15s} | Solde: {e['solde_conges']:2d} jours")