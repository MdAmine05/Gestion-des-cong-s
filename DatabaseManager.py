import sqlite3
from typing import List, Dict, Optional
class DatabaseManager:
    """
    Gestionnaire de base de données responsable de toutes les interactions avec SQLite.
    Cette classe encapsule la logique d'accès aux données et protège le reste de l'application
    des détails d'implémentation de la persistance.
    """
    
    def __init__(self, db_name: str = "conges.db"):
        """Initialise la connexion à la base de données"""
        self._db_name = db_name
        self._conn = None
        self._connecter()
        self._creer_tables()
    
    def _connecter(self):
        """Établit la connexion à la base de données SQLite"""
        try:
            self._conn = sqlite3.connect(self._db_name)
            self._conn.row_factory = sqlite3.Row
            print(f"✓ Connexion à la base de données '{self._db_name}' établie avec succès")
        except sqlite3.Error as e:
            print(f"✗ Erreur lors de la connexion à la base de données : {e}")
            raise
    
    def _creer_tables(self):
        """Crée les tables nécessaires si elles n'existent pas encore"""
        cursor = self._conn.cursor()
        
        try:
            # Table des employés
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS employes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    matricule TEXT UNIQUE NOT NULL,
                    nom TEXT NOT NULL,
                    prenom TEXT NOT NULL,
                    service TEXT,
                    solde_conges INTEGER NOT NULL
                )
            """)
            
            # Table des demandes de congé
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS demandes_conge (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    employe_id INTEGER NOT NULL,
                    date_debut TEXT NOT NULL,
                    date_fin TEXT NOT NULL,
                    type_conge TEXT NOT NULL,
                    statut TEXT NOT NULL,
                    commentaire TEXT,
                    FOREIGN KEY (employe_id) REFERENCES employes(id)
                )
            """)
            
            self._conn.commit()
            print("✓ Tables créées ou déjà existantes")
        except sqlite3.Error as e:
            print(f"✗ Erreur lors de la création des tables : {e}")
            raise
    
    def inserer_employe(self, matricule: str, nom: str, prenom: str, 
                        service: str, solde_conges: int) -> Optional[int]:
        """Insère un nouvel employé dans la base de données"""
        cursor = self._conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO employes (matricule, nom, prenom, service, solde_conges)
                VALUES (?, ?, ?, ?, ?)
            """, (matricule, nom, prenom, service, solde_conges))
            self._conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            print(f"✗ Un employé avec le matricule '{matricule}' existe déjà")
            return None
        except sqlite3.Error as e:
            print(f"✗ Erreur lors de l'insertion de l'employé : {e}")
            return None
    
    def obtenir_employe(self, employe_id: int) -> Optional[Dict]:
        """Récupère les informations d'un employé par son ID"""
        cursor = self._conn.cursor()
        try:
            cursor.execute("SELECT * FROM employes WHERE id = ?", (employe_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
        except sqlite3.Error as e:
            print(f"✗ Erreur lors de la récupération de l'employé : {e}")
            return None
    
    def obtenir_employe_par_matricule(self, matricule: str) -> Optional[Dict]:
        """Récupère les informations d'un employé par son matricule"""
        cursor = self._conn.cursor()
        try:
            cursor.execute("SELECT * FROM employes WHERE matricule = ?", (matricule,))
            row = cursor.fetchone()
            return dict(row) if row else None
        except sqlite3.Error as e:
            print(f"✗ Erreur lors de la récupération de l'employé : {e}")
            return None
    
    def obtenir_tous_employes(self) -> List[Dict]:
        """Récupère la liste de tous les employés"""
        cursor = self._conn.cursor()
        try:
            cursor.execute("SELECT * FROM employes ORDER BY nom, prenom")
            return [dict(row) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            print(f"✗ Erreur lors de la récupération des employés : {e}")
            return []
    
    def mettre_a_jour_solde(self, employe_id: int, nouveau_solde: int) -> bool:
        """Met à jour le solde de congés d'un employé"""
        cursor = self._conn.cursor()
        try:
            cursor.execute("""
                UPDATE employes SET solde_conges = ? WHERE id = ?
            """, (nouveau_solde, employe_id))
            self._conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"✗ Erreur lors de la mise à jour du solde : {e}")
            return False
    
    def inserer_demande(self, employe_id: int, date_debut: str, date_fin: str,
                        type_conge: str, statut: str, commentaire: str = "") -> Optional[int]:
        """Insère une nouvelle demande de congé dans la base de données"""
        cursor = self._conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO demandes_conge 
                (employe_id, date_debut, date_fin, type_conge, statut, commentaire)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (employe_id, date_debut, date_fin, type_conge, statut, commentaire))
            self._conn.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"✗ Erreur lors de l'insertion de la demande : {e}")
            return None
    
    def obtenir_demandes_employe(self, employe_id: int) -> List[Dict]:
        """Récupère toutes les demandes d'un employé spécifique"""
        cursor = self._conn.cursor()
        try:
            cursor.execute("""
                SELECT * FROM demandes_conge 
                WHERE employe_id = ? 
                ORDER BY date_debut DESC
            """, (employe_id,))
            return [dict(row) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            print(f"✗ Erreur lors de la récupération des demandes : {e}")
            return []
    
    def obtenir_demandes_par_statut(self, statut: str) -> List[Dict]:
        """Récupère toutes les demandes ayant un statut donné"""
        cursor = self._conn.cursor()
        try:
            cursor.execute("""
                SELECT d.*, e.matricule, e.nom, e.prenom, e.service
                FROM demandes_conge d
                JOIN employes e ON d.employe_id = e.id
                WHERE d.statut = ?
                ORDER BY d.date_debut
            """, (statut,))
            return [dict(row) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            print(f"✗ Erreur lors de la récupération des demandes : {e}")
            return []
    
    def mettre_a_jour_statut_demande(self, demande_id: int, nouveau_statut: str) -> bool:
        """Met à jour le statut d'une demande de congé"""
        cursor = self._conn.cursor()
        try:
            cursor.execute("""
                UPDATE demandes_conge SET statut = ? WHERE id = ?
            """, (nouveau_statut, demande_id))
            self._conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"✗ Erreur lors de la mise à jour du statut : {e}")
            return False
    
    def obtenir_demande(self, demande_id: int) -> Optional[Dict]:
        """Récupère une demande spécifique par son ID"""
        cursor = self._conn.cursor()
        try:
            cursor.execute("SELECT * FROM demandes_conge WHERE id = ?", (demande_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
        except sqlite3.Error as e:
            print(f"✗ Erreur lors de la récupération de la demande : {e}")
            return None
    
    def fermer(self):
        """Ferme la connexion à la base de données"""
        if self._conn:
            self._conn.close()
            print("✓ Connexion à la base de données fermée")