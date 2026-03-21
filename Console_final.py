# %% [markdown]
# ## Interface Console Interactive Professionnelle
# 
# Cette interface utilise des couleurs, des tableaux et un design moderne
# pour une expérience utilisateur professionnelle.

# %%
from colorama import Fore, Back, Style, init
from tabulate import tabulate
import os
import sys
from DatabaseManager import DatabaseManager
from GestionConges import GestionConges

# Initialisation de colorama pour Windows
init(autoreset=True)

# Définition des couleurs du thème
class Theme:
    """Thème de couleurs pour l'interface"""
    PRIMARY =CYAN = Fore.CYAN
    SUCCESS = GREEN = Fore.GREEN
    WARNING  = YELLOW = Fore.YELLOW
    ERROR = RED = Fore.RED
    INFO = BLUE = Fore.BLUE
    HEADER = MAGENTA = Fore.MAGENTA
    RESET = Style.RESET_ALL
    BOLD = Style.BRIGHT
    DIM = Style.DIM


def clear_screen():
    """Efface l'écran de la console"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header(text, color=Theme.HEADER):
    """Affiche un en-tête stylisé"""
    width = 80
    print("\n" + color + "╔" + "═" * (width - 2) + "╗")
    print("║" + text.center(width - 2) + "║")
    print("╚" + "═" * (width - 2) + "╝" + Theme.RESET)


def print_subheader(text, color=Theme.PRIMARY):
    """Affiche un sous-titre stylisé"""
    print("\n" + color + Style.BRIGHT + "▶ " + text + Theme.RESET)
    print(color + "─" * 80 + Theme.RESET)


def print_success(text):
    """Affiche un message de succès"""
    print(Theme.SUCCESS + "✓ " + text + Theme.RESET)


def print_error(text):
    """Affiche un message d'erreur"""
    print(Theme.ERROR + "✗ " + text + Theme.RESET)


def print_info(text):
    """Affiche un message d'information"""
    print(Theme.INFO + "ℹ " + text + Theme.RESET)


def print_warning(text):
    """Affiche un avertissement"""
    print(Theme.WARNING + "⚠ " + text + Theme.RESET)


def print_menu_option(number, icon, text, color=Theme.PRIMARY):
    """Affiche une option de menu stylisée"""
    print(f"{color}{Style.BRIGHT}{number}.{Theme.RESET} {icon}  {text}")


def print_separator(char="─", color=Theme.DIM):
    """Affiche une ligne de séparation"""
    print(color + char * 80 + Theme.RESET)


def get_input(prompt, color=Theme.PRIMARY):
    """Récupère une entrée utilisateur avec style"""
    return input(f"{color}{Style.BRIGHT}➤ {prompt}{Theme.RESET} ")


def pause():
    """Attend que l'utilisateur appuie sur Entrée"""
    input(f"\n{Theme.DIM}Appuyez sur Entrée pour continuer...{Theme.RESET}")


def afficher_menu_principal():
    """Affiche le menu principal de l'application"""
    clear_screen()
    print_header("🏢 SYSTÈME DE GESTION DES CONGÉS", Theme.HEADER)
    
    print(f"\n{Theme.BOLD}{Theme.PRIMARY}╭{'─' * 78}╮{Theme.RESET}")
    print(f"{Theme.PRIMARY}│{Theme.RESET}  {Theme.BOLD}MENU PRINCIPAL{' ' * 64}{Theme.PRIMARY}│{Theme.RESET}")
    print(f"{Theme.PRIMARY}╰{'─' * 78}╯{Theme.RESET}\n")
    
    print_menu_option("1", "👥", "Gestion des employés", Theme.CYAN)
    print_menu_option("2", "📝", "Gestion des demandes de congés", Theme.GREEN)
    print_menu_option("3", "🔍", "Consultation et rapports", Theme.BLUE)
    print_menu_option("4", "⚙️ ", "Traitement des demandes (RH)", Theme.YELLOW)
    print_menu_option("5", "❌", "Quitter l'application", Theme.RED)
    
    print_separator()


def afficher_menu_employes():
    """Affiche le sous-menu de gestion des employés"""
    clear_screen()
    print_header("👥 GESTION DES EMPLOYÉS", Theme.CYAN)
    
    print(f"\n{Theme.BOLD}{Theme.CYAN}╭{'─' * 78}╮{Theme.RESET}")
    print(f"{Theme.CYAN}│{Theme.RESET}  {Theme.BOLD}OPTIONS DISPONIBLES{' ' * 60}{Theme.CYAN}│{Theme.RESET}")
    print(f"{Theme.CYAN}╰{'─' * 78}╯{Theme.RESET}\n")
    
    print_menu_option("1", "➕", "Ajouter un nouvel employé", Theme.GREEN)
    print_menu_option("2", "📋", "Afficher tous les employés", Theme.BLUE)
    print_menu_option("3", "🔍", "Rechercher un employé par matricule", Theme.YELLOW)
    print_menu_option("4", "🔙", "Retour au menu principal", Theme.DIM)
    
    print_separator()


def afficher_menu_demandes():
    """Affiche le sous-menu de gestion des demandes"""
    clear_screen()
    print_header("📝 GESTION DES DEMANDES DE CONGÉS", Theme.GREEN)
    
    print(f"\n{Theme.BOLD}{Theme.GREEN}╭{'─' * 78}╮{Theme.RESET}")
    print(f"{Theme.GREEN}│{Theme.RESET}  {Theme.BOLD}OPTIONS DISPONIBLES{' ' * 60}{Theme.GREEN}│{Theme.RESET}")
    print(f"{Theme.GREEN}╰{'─' * 78}╯{Theme.RESET}\n")
    
    print_menu_option("1", "➕", "Créer une nouvelle demande de congé", Theme.GREEN)
    print_menu_option("2", "📋", "Afficher les demandes d'un employé", Theme.BLUE)
    print_menu_option("3", "🔙", "Retour au menu principal", Theme.DIM)
    
    print_separator()


def afficher_menu_consultation():
    """Affiche le sous-menu de consultation"""
    clear_screen()
    print_header("🔍 CONSULTATION ET RAPPORTS", Theme.BLUE)
    
    print(f"\n{Theme.BOLD}{Theme.BLUE}╭{'─' * 78}╮{Theme.RESET}")
    print(f"{Theme.BLUE}│{Theme.RESET}  {Theme.BOLD}RAPPORTS DISPONIBLES{' ' * 58}{Theme.BLUE}│{Theme.RESET}")
    print(f"{Theme.BLUE}╰{'─' * 78}╯{Theme.RESET}\n")
    
    print_menu_option("1", "📊", "Liste complète des employés avec soldes", Theme.CYAN)
    print_menu_option("2", "⏳", "Demandes en attente de traitement", Theme.YELLOW)
    print_menu_option("3", "✅", "Demandes acceptées", Theme.GREEN)
    print_menu_option("4", "❌", "Demandes refusées", Theme.RED)
    print_menu_option("5", "📜", "Historique complet d'un employé", Theme.BLUE)
    print_menu_option("6", "🔙", "Retour au menu principal", Theme.DIM)
    
    print_separator()


def afficher_menu_rh():
    """Affiche le sous-menu RH"""
    clear_screen()
    print_header("⚙️  TRAITEMENT DES DEMANDES (RH)", Theme.YELLOW)
    
    print(f"\n{Theme.BOLD}{Theme.YELLOW}╭{'─' * 78}╮{Theme.RESET}")
    print(f"{Theme.YELLOW}│{Theme.RESET}  {Theme.BOLD}ACTIONS RESPONSABLE RH{' ' * 56}{Theme.YELLOW}│{Theme.RESET}")
    print(f"{Theme.YELLOW}╰{'─' * 78}╯{Theme.RESET}\n")
    
    print_menu_option("1", "📋", "Voir les demandes en attente", Theme.BLUE)
    print_menu_option("2", "✅", "Accepter une demande", Theme.GREEN)
    print_menu_option("3", "❌", "Refuser une demande", Theme.RED)
    print_menu_option("4", "🔙", "Retour au menu principal", Theme.DIM)
    
    print_separator()


def afficher_employes_tableau(employes_data):
    """Affiche les employés dans un tableau formaté"""
    if not employes_data:
        print_warning("Aucun employé enregistré dans le système")
        return
    
    print_subheader(f"📊 LISTE DES EMPLOYÉS ({len(employes_data)} employé(s))", Theme.CYAN)
    
    # Préparation des données pour le tableau
    table_data = []
    for e in employes_data:
        # Couleur du solde selon le nombre de jours
        if e['solde_conges'] >= 20:
            solde_color = Theme.SUCCESS
        elif e['solde_conges'] >= 10:
            solde_color = Theme.WARNING
        else:
            solde_color = Theme.ERROR
        
        table_data.append([
            f"{Theme.CYAN}{e['matricule']}{Theme.RESET}",
            f"{Theme.BOLD}{e['prenom']} {e['nom']}{Theme.RESET}",
            e['service'],
            f"{solde_color}{e['solde_conges']} jours{Theme.RESET}"
        ])
    
    headers = [
        f"{Theme.BOLD}Matricule{Theme.RESET}",
        f"{Theme.BOLD}Nom Complet{Theme.RESET}",
        f"{Theme.BOLD}Service{Theme.RESET}",
        f"{Theme.BOLD}Solde Congés{Theme.RESET}"
    ]
    
    print(tabulate(table_data, headers=headers, tablefmt="fancy_grid"))


def afficher_demandes_tableau(demandes_data, titre="DEMANDES"):
    """Affiche les demandes dans un tableau formaté"""
    if not demandes_data:
        print_warning(f"Aucune demande à afficher")
        return
    
    print_subheader(f"📋 {titre} ({len(demandes_data)} demande(s))", Theme.BLUE)
    
    # Préparation des données pour le tableau
    table_data = []
    for d in demandes_data:
        # Couleur du statut
        if d['statut'] == "Accepté":
            statut_color = Theme.SUCCESS
            statut_icon = "✅"
        elif d['statut'] == "Refusé":
            statut_color = Theme.ERROR
            statut_icon = "❌"
        else:
            statut_color = Theme.WARNING
            statut_icon = "⏳"
        
        # Couleur du type
        if d['type_conge'] == "Annuel":
            type_color = Theme.CYAN
        elif d['type_conge'] == "Exceptionnel":
            type_color = Theme.YELLOW
        else:
            type_color = Theme.INFO
        
        table_data.append([
            f"{Theme.BOLD}{d['id']}{Theme.RESET}",
            f"{d.get('prenom', '?')} {d.get('nom', '?')}",
            f"{type_color}{d['type_conge']}{Theme.RESET}",
            d['date_debut'],
            d['date_fin'],
            f"{statut_icon} {statut_color}{d['statut']}{Theme.RESET}",
            d.get('service', 'N/A')
        ])
    
    headers = [
        f"{Theme.BOLD}ID{Theme.RESET}",
        f"{Theme.BOLD}Employé{Theme.RESET}",
        f"{Theme.BOLD}Type{Theme.RESET}",
        f"{Theme.BOLD}Début{Theme.RESET}",
        f"{Theme.BOLD}Fin{Theme.RESET}",
        f"{Theme.BOLD}Statut{Theme.RESET}",
        f"{Theme.BOLD}Service{Theme.RESET}"
    ]
    
    print(tabulate(table_data, headers=headers, tablefmt="fancy_grid"))


def afficher_historique_employe(employe, demandes_data):
    """Affiche l'historique d'un employé avec style"""
    print_subheader(f"📜 HISTORIQUE DE {employe.prenom.upper()} {employe.nom.upper()}", Theme.BLUE)
    
    # Carte d'information de l'employé
    print(f"\n{Theme.CYAN}╭{'─' * 78}╮{Theme.RESET}")
    print(f"{Theme.CYAN}│{Theme.RESET}  {Theme.BOLD}INFORMATIONS EMPLOYÉ{' ' * 60}{Theme.CYAN}│{Theme.RESET}")
    print(f"{Theme.CYAN}├{'─' * 78}┤{Theme.RESET}")
    print(f"{Theme.CYAN}│{Theme.RESET}  Matricule: {Theme.BOLD}{employe.matricule}{Theme.RESET}{' ' * (66 - len(employe.matricule))}{Theme.CYAN}│{Theme.RESET}")
    print(f"{Theme.CYAN}│{Theme.RESET}  Service: {employe.service}{' ' * (68 - len(employe.service))}{Theme.CYAN}│{Theme.RESET}")
    
    # Couleur du solde
    if employe.solde_conges >= 20:
        solde_color = Theme.SUCCESS
    elif employe.solde_conges >= 10:
        solde_color = Theme.WARNING
    else:
        solde_color = Theme.ERROR
    
    solde_text = f"{employe.solde_conges} jours"
    print(f"{Theme.CYAN}│{Theme.RESET}  Solde actuel: {solde_color}{Theme.BOLD}{solde_text}{Theme.RESET}{' ' * (64 - len(solde_text))}{Theme.CYAN}│{Theme.RESET}")
    print(f"{Theme.CYAN}╰{'─' * 78}╯{Theme.RESET}\n")
    
    if not demandes_data:
        print_info("Aucune demande enregistrée pour cet employé")
        return
    
    # Tableau des demandes
    table_data = []
    for d in demandes_data:
        # Couleur du statut
        if d['statut'] == "Accepté":
            statut_color = Theme.SUCCESS
            statut_icon = "✅"
        elif d['statut'] == "Refusé":
            statut_color = Theme.ERROR
            statut_icon = "❌"
        else:
            statut_color = Theme.WARNING
            statut_icon = "⏳"
        
        # Couleur du type
        if d['type_conge'] == "Annuel":
            type_color = Theme.CYAN
        elif d['type_conge'] == "Exceptionnel":
            type_color = Theme.YELLOW
        else:
            type_color = Theme.INFO
        
        row = [
            f"{Theme.BOLD}{d['id']}{Theme.RESET}",
            f"{type_color}{d['type_conge']}{Theme.RESET}",
            d['date_debut'],
            d['date_fin'],
            f"{statut_icon} {statut_color}{d['statut']}{Theme.RESET}"
        ]
        
        if d['commentaire']:
            row.append(d['commentaire'][:30] + "..." if len(d['commentaire']) > 30 else d['commentaire'])
        else:
            row.append(f"{Theme.DIM}-{Theme.RESET}")
        
        table_data.append(row)
    
    headers = [
        f"{Theme.BOLD}ID{Theme.RESET}",
        f"{Theme.BOLD}Type{Theme.RESET}",
        f"{Theme.BOLD}Date Début{Theme.RESET}",
        f"{Theme.BOLD}Date Fin{Theme.RESET}",
        f"{Theme.BOLD}Statut{Theme.RESET}",
        f"{Theme.BOLD}Commentaire{Theme.RESET}"
    ]
    
    print(tabulate(table_data, headers=headers, tablefmt="fancy_grid"))


def menu_gestion_employes(gestion):
    """Gère le sous-menu des employés"""
    while True:
        afficher_menu_employes()
        choix = get_input("Votre choix", Theme.CYAN)
        
        if choix == "1":
            # Ajouter un employé
            clear_screen()
            print_header("➕ AJOUT D'UN NOUVEL EMPLOYÉ", Theme.GREEN)
            print_separator()
            
            matricule = get_input("Matricule (ex: E001)", Theme.CYAN)
            nom = get_input("Nom", Theme.CYAN)
            prenom = get_input("Prénom", Theme.CYAN)
            service = get_input("Service", Theme.CYAN)
            
            try:
                solde_input = get_input("Solde initial de congés [défaut: 22]", Theme.CYAN)
                solde = int(solde_input) if solde_input.strip() else 22
                
                resultat = gestion.ajouter_employe(matricule, nom, prenom, service, solde)
                if resultat:
                    print()
                    print_success(f"Employé {prenom} {nom} ajouté avec succès!")
            except ValueError:
                print()
                print_error("Le solde doit être un nombre entier")
        
        elif choix == "2":
            # Afficher tous les employés
            clear_screen()
            print_header("📊 LISTE DES EMPLOYÉS", Theme.CYAN)
            employes = gestion._db.obtenir_tous_employes()
            afficher_employes_tableau(employes)
        
        elif choix == "3":
            # Rechercher par matricule
            clear_screen()
            print_header("🔍 RECHERCHE D'UN EMPLOYÉ", Theme.YELLOW)
            print_separator()
            
            matricule = get_input("Matricule à rechercher", Theme.CYAN)
            employe = gestion.obtenir_employe_par_matricule(matricule)
            
            if employe:
                print()
                print_success("Employé trouvé!")
                print(f"\n{Theme.CYAN}╭{'─' * 78}╮{Theme.RESET}")
                print(f"{Theme.CYAN}│{Theme.RESET}  {Theme.BOLD}INFORMATIONS{' ' * 67}{Theme.CYAN}│{Theme.RESET}")
                print(f"{Theme.CYAN}├{'─' * 78}┤{Theme.RESET}")
                print(f"{Theme.CYAN}│{Theme.RESET}  Matricule: {Theme.BOLD}{employe.matricule}{Theme.RESET}{' ' * (66 - len(employe.matricule))}{Theme.CYAN}│{Theme.RESET}")
                print(f"{Theme.CYAN}│{Theme.RESET}  Nom: {employe.prenom} {employe.nom}{' ' * (71 - len(employe.prenom) - len(employe.nom))}{Theme.CYAN}│{Theme.RESET}")
                print(f"{Theme.CYAN}│{Theme.RESET}  Service: {employe.service}{' ' * (68 - len(employe.service))}{Theme.CYAN}│{Theme.RESET}")
                print(f"{Theme.CYAN}│{Theme.RESET}  Solde: {Theme.SUCCESS}{employe.solde_conges} jours{Theme.RESET}{' ' * (64 - len(str(employe.solde_conges)))}{Theme.CYAN}│{Theme.RESET}")
                print(f"{Theme.CYAN}╰{'─' * 78}╯{Theme.RESET}")
            else:
                print()
                print_error(f"Aucun employé avec le matricule '{matricule}'")
        
        elif choix == "4":
            break
        
        else:
            print()
            print_error("Choix invalide. Veuillez réessayer.")
        
        pause()


def menu_gestion_demandes(gestion):
    """Gère le sous-menu des demandes"""
    while True:
        afficher_menu_demandes()
        choix = get_input("Votre choix", Theme.GREEN)
        
        if choix == "1":
            # Créer une demande
            clear_screen()
            print_header("➕ CRÉATION D'UNE DEMANDE DE CONGÉ", Theme.GREEN)
            print_separator()
            
            matricule = get_input("Matricule de l'employé", Theme.CYAN)
            employe = gestion.obtenir_employe_par_matricule(matricule)
            
            if not employe:
                print()
                print_error(f"Aucun employé avec le matricule '{matricule}'")
                pause()
                continue
            
            print()
            print_info(f"Employé: {Theme.BOLD}{employe.prenom} {employe.nom}{Theme.RESET}")
            print_info(f"Solde actuel: {Theme.SUCCESS}{Theme.BOLD}{employe.solde_conges} jours{Theme.RESET}")
            print()
            
            date_debut = get_input("Date de début (AAAA-MM-JJ)", Theme.CYAN)
            date_fin = get_input("Date de fin (AAAA-MM-JJ)", Theme.CYAN)
            
            print(f"\n{Theme.BOLD}Types de congés disponibles:{Theme.RESET}")
            print(f"  {Theme.CYAN}1.{Theme.RESET} Annuel")
            print(f"  {Theme.YELLOW}2.{Theme.RESET} Exceptionnel")
            print(f"  {Theme.BLUE}3.{Theme.RESET} Maladie")
            print()
            
            type_choix = get_input("Type de congé (1-3)", Theme.CYAN)
            type_conge_map = {"1": "Annuel", "2": "Exceptionnel", "3": "Maladie"}
            type_conge = type_conge_map.get(type_choix)
            
            if not type_conge:
                print()
                print_error("Type de congé invalide")
                pause()
                continue
            
            commentaire = get_input("Commentaire [optionnel]", Theme.CYAN)
            
            print()
            resultat = gestion.creer_demande(employe.id, date_debut, date_fin, type_conge, commentaire)
            if resultat:
                print_success("Demande créée avec succès!")
        
        elif choix == "2":
            # Afficher les demandes d'un employé
            clear_screen()
            print_header("📋 DEMANDES D'UN EMPLOYÉ", Theme.BLUE)
            print_separator()
            
            matricule = get_input("Matricule de l'employé", Theme.CYAN)
            employe = gestion.obtenir_employe_par_matricule(matricule)
            
            if employe:
                demandes = gestion._db.obtenir_demandes_employe(employe.id)
                print()
                afficher_historique_employe(employe, demandes)
            else:
                print()
                print_error(f"Aucun employé avec le matricule '{matricule}'")
        
        elif choix == "3":
            break
        
        else:
            print()
            print_error("Choix invalide. Veuillez réessayer.")
        
        pause()


def menu_consultation(gestion):
    """Gère le sous-menu de consultation"""
    while True:
        afficher_menu_consultation()
        choix = get_input("Votre choix", Theme.BLUE)
        
        if choix == "1":
            # Liste des employés
            clear_screen()
            print_header("📊 LISTE COMPLÈTE DES EMPLOYÉS", Theme.CYAN)
            employes = gestion._db.obtenir_tous_employes()
            afficher_employes_tableau(employes)
        
        elif choix == "2":
            # Demandes en attente
            clear_screen()
            print_header("⏳ DEMANDES EN ATTENTE", Theme.YELLOW)
            demandes = gestion._db.obtenir_demandes_par_statut("En attente")
            afficher_demandes_tableau(demandes, "DEMANDES EN ATTENTE")
        
        elif choix == "3":
            # Demandes acceptées
            clear_screen()
            print_header("✅ DEMANDES ACCEPTÉES", Theme.GREEN)
            demandes = gestion._db.obtenir_demandes_par_statut("Accepté")
            afficher_demandes_tableau(demandes, "DEMANDES ACCEPTÉES")
        
        elif choix == "4":
            # Demandes refusées
            clear_screen()
            print_header("❌ DEMANDES REFUSÉES", Theme.RED)
            demandes = gestion._db.obtenir_demandes_par_statut("Refusé")
            afficher_demandes_tableau(demandes, "DEMANDES REFUSÉES")
        
        elif choix == "5":
            # Historique d'un employé
            clear_screen()
            print_header("📜 HISTORIQUE D'UN EMPLOYÉ", Theme.BLUE)
            print_separator()
            
            matricule = get_input("Matricule de l'employé", Theme.CYAN)
            employe = gestion.obtenir_employe_par_matricule(matricule)
            
            if employe:
                demandes = gestion._db.obtenir_demandes_employe(employe.id)
                print()
                afficher_historique_employe(employe, demandes)
            else:
                print()
                print_error(f"Aucun employé avec le matricule '{matricule}'")
        
        elif choix == "6":
            break
        
        else:
            print()
            print_error("Choix invalide. Veuillez réessayer.")
        
        pause()


def menu_traitement_rh(gestion):
    """Gère le sous-menu RH pour traiter les demandes"""
    while True:
        afficher_menu_rh()
        choix = get_input("Votre choix", Theme.YELLOW)
        
        if choix == "1":
            # Voir les demandes en attente
            clear_screen()
            print_header("📋 DEMANDES EN ATTENTE", Theme.YELLOW)
            demandes = gestion._db.obtenir_demandes_par_statut("En attente")
            afficher_demandes_tableau(demandes, "DEMANDES EN ATTENTE")
        
        elif choix == "2":
            # Accepter une demande
            clear_screen()
            print_header("✅ ACCEPTER UNE DEMANDE", Theme.GREEN)
            demandes = gestion._db.obtenir_demandes_par_statut("En attente")
            afficher_demandes_tableau(demandes, "DEMANDES EN ATTENTE")
            
            print()
            print_separator()
            
            try:
                demande_id = int(get_input("ID de la demande à accepter", Theme.GREEN))
                responsable = get_input("Votre nom (RH) [défaut: Responsable RH]", Theme.CYAN)
                responsable = responsable if responsable.strip() else "Responsable RH"
                
                print()
                gestion.traiter_demande(demande_id, accepter=True, responsable=responsable)
            except ValueError:
                print()
                print_error("L'ID doit être un nombre")
        
        elif choix == "3":
            # Refuser une demande
            clear_screen()
            print_header("❌ REFUSER UNE DEMANDE", Theme.RED)
            demandes = gestion._db.obtenir_demandes_par_statut("En attente")
            afficher_demandes_tableau(demandes, "DEMANDES EN ATTENTE")
            
            print()
            print_separator()
            
            try:
                demande_id = int(get_input("ID de la demande à refuser", Theme.RED))
                responsable = get_input("Votre nom (RH) [défaut: Responsable RH]", Theme.CYAN)
                responsable = responsable if responsable.strip() else "Responsable RH"
                
                print()
                gestion.traiter_demande(demande_id, accepter=False, responsable=responsable)
            except ValueError:
                print()
                print_error("L'ID doit être un nombre")
        
        elif choix == "4":
            break
        
        else:
            print()
            print_error("Choix invalide. Veuillez réessayer.")
        
        pause()


def console_interactive():
    """
    Point d'entrée principal de l'interface console interactive professionnelle.
    """
    clear_screen()
    
    # Écran de démarrage
    print(f"\n{Theme.HEADER}{Style.BRIGHT}")
    print("╔" + "═" * 78 + "╗")
    print("║" + " " * 78 + "║")
    print("║" + "🏢 SYSTÈME DE GESTION DES CONGÉS".center(78) + "║")
    print("║" + "Version 1.0 - Interface Professionnelle".center(78) + "║")
    print("║" + " " * 78 + "║")
    print("╚" + "═" * 78 + "╝")
    print(Theme.RESET)
    
    print(f"\n{Theme.INFO}🔧 Initialisation du système...{Theme.RESET}")
    
    try:
        # Initialisation du système
        db = DatabaseManager("conges.db")
        gestion = GestionConges(db)
        
        print_success("Système prêt à l'emploi!")
        pause()
        
        # Boucle principale
        while True:
            afficher_menu_principal()
            choix = get_input("Votre choix", Theme.PRIMARY)
            
            if choix == "1":
                menu_gestion_employes(gestion)
            elif choix == "2":
                menu_gestion_demandes(gestion)
            elif choix == "3":
                menu_consultation(gestion)
            elif choix == "4":
                menu_traitement_rh(gestion)
            elif choix == "5":
                # Confirmation simple avant sortie
                confirm = get_input("Quitter l'application ? (o/N)", Theme.RED).strip().lower()
                if confirm in ("o", "y"):
                    print()
                    print_success("Fermeture de l'application. Merci !")
                    break
                else:
                    print_info("Retour au menu principal.")
                    pause()
            else:
                print()
                print_error("Choix invalide. Veuillez sélectionner une option valide.")
                pause()
        
    except Exception as e:
        print()
        print_error(f"Erreur inattendue : {e}")
    finally:
        try:
            db.fermer()
        except Exception:
            pass
        print()
        print(Theme.DIM + "Session terminée." + Theme.RESET)


# Lancer l'interface si ce fichier est exécuté comme script
if __name__ == "__main__":
    console_interactive()
