import tkinter as tk
from tkinter import ttk, scrolledtext
import time
import threading
from datetime import datetime
import random

class TrojanSimulator:
    
    def __init__(self, root):
        self.root = root
        self.root.title("🔧 Utilitaire Système Plus - Installation")
        self.root.geometry("800x700")
        self.root.resizable(False, False)
        
        # Variables d'état
        self.system_clean = True
        self.simulation_active = False
        
        # Configuration
        self.trojan_name = "UtilitaireSystèmePlus.exe"
        self.system_files = ["config.ini", "boot.cfg", "settings.xml", "passwords.db", "history.bin"]
        self.system_info = {
            "os": "Windows 10 Professionnel",
            "username": "Utilisateur",
            "hostname": "PC-PERSONNEL-42",
            "processeur": "Intel Core i7-10700K",
            "mémoire": "16 Go RAM",
            "antivirus": "Windows Defender"
        }
        
        self.setup_ui()
    
    def setup_ui(self):
        # Configuration des couleurs
        self.bg_color = "#f5f5f5"
        self.frame_color = "#ffffff"
        self.accent_color = "#0078d7"
        self.warning_color = "#d13438"
        self.success_color = "#107c10"
        
        self.root.configure(bg=self.bg_color)
        
        # Cadre principal avec dégradé visuel
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.pack(fill="both", expand=True)
        
        # Style personnalisé
        style = ttk.Style()
        style.configure("Main.TFrame", background=self.bg_color)
        style.configure("Card.TFrame", background=self.frame_color, relief="solid", borderwidth=1)
        style.configure("Title.TLabel", font=("Segoe UI", 18, "bold"), background=self.bg_color)
        style.configure("Subtitle.TLabel", font=("Segoe UI", 12), background=self.bg_color)
        style.configure("Status.TLabel", font=("Segoe UI", 11, "bold"))
        style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"))
        
        # En-tête avec icône (simulée)
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill="x", pady=(0, 15))
        
        # Titre principal
        title_label = ttk.Label(header_frame, text="🔧 Utilitaire Système Plus", 
                               font=("Segoe UI", 18, "bold"), foreground=self.accent_color,
                               background=self.bg_color)
        title_label.pack(pady=(0, 5))
        
        # Sous-titre
        subtitle_label = ttk.Label(header_frame, 
                                  text="Optimisez les performances de votre système",
                                  font=("Segoe UI", 12),
                                  background=self.bg_color)
        subtitle_label.pack()
        
        # Carte d'information du logiciel
        info_card = ttk.Frame(main_frame, relief="solid", borderwidth=1, padding="15")
        info_card.pack(fill="x", pady=(0, 15))
        
        # Informations sur le "logiciel"
        info_text = """• Version: 2.3.4 (Build 5678)
• Éditeur: Systèmes Optimisés Inc.
• Taille: 15.7 MB
• Compatible: Windows 10/11

Fonctionnalités:
- Analyse complète du système
- Nettoyage des fichiers temporaires
- Optimisation de la mémoire
- Mise à jour des pilotes"""

        info_label = ttk.Label(info_card, text=info_text, justify="left", 
                              background=self.frame_color)
        info_label.pack(anchor="w")
        
        # Zone de téléchargement et installation
        install_frame = ttk.Frame(main_frame, relief="solid", borderwidth=1, padding="15")
        install_frame.pack(fill="x", pady=(0, 15))
        
        # Indicateur d'état
        status_frame = ttk.Frame(install_frame)
        status_frame.pack(fill="x", pady=(0, 10))
        
        self.status_label = ttk.Label(status_frame, text="✅ Prêt à installer", 
                                     font=("Segoe UI", 11, "bold"), foreground=self.success_color)
        self.status_label.pack(side="left")
        
        # Bouton d'installation
        self.start_btn = ttk.Button(install_frame, text="📥 Télécharger et Installer", 
                                   command=self.start_simulation)
        self.start_btn.pack(pady=5)
        
        # Barre de progression avec pourcentage
        progress_frame = ttk.Frame(install_frame)
        progress_frame.pack(fill="x", pady=10)
        
        self.progress = ttk.Progressbar(progress_frame, mode='determinate', length=600)
        self.progress.pack(fill="x", pady=(0, 5))
        
        self.progress_label = ttk.Label(progress_frame, text="0%", 
                                       font=("Segoe UI", 11, "bold"), foreground=self.accent_color)
        self.progress_label.pack()
        
        # Journal d'événements avec style amélioré
        log_frame = ttk.LabelFrame(main_frame, text="📋 Journal d'installation", padding="10")
        log_frame.pack(fill="both", expand=True, pady=10)
        
        # Style pour le journal
        self.log_text = scrolledtext.ScrolledText(log_frame, width=80, height=12, 
                                                font=("Consolas", 9),
                                                relief="flat", borderwidth=1)
        self.log_text.pack(fill="both", expand=True)
        self.log_text.config(state="disabled", background="#fafafa")
        
        # Message de bienvenue
        self.log_event("=" * 60)
        self.log_event("UTILITAIRE SYSTÈME PLUS - INSTALLATION")
        self.log_event("=" * 60)
        self.log_event("Bienvenue dans l'installation de Utilitaire Système Plus")
        self.log_event("Ce logiciel optimisera les performances de votre système.")
        self.log_event("")
        self.log_event("📋 Spécifications système détectées:")
        self.log_event(f"   - OS: {self.system_info['os']}")
        self.log_event(f"   - Utilisateur: {self.system_info['username']}")
        self.log_event(f"   - Nom d'hôte: {self.system_info['hostname']}")
        self.log_event("")
        self.log_event("✅ Prêt pour l'installation. Cliquez sur 'Télécharger et Installer'")
        
        # Pied de page
        footer_frame = ttk.Frame(main_frame)
        footer_frame.pack(fill="x", pady=(15, 0))
        
        footer_text = "© 2024 Systèmes Optimisés Inc. | Tous droits réservés"
        footer_label = ttk.Label(footer_frame, text=footer_text, 
                                foreground="gray", font=("Segoe UI", 8))
        footer_label.pack()
        
        # Note de sécurité (discrète)
        security_note = tk.Label(footer_frame, 
                                 text="⚠️ Simulation éducative - Aucun fichier réel n'est modifié",
                                 foreground=self.warning_color, font=("Segoe UI", 8, "italic"),
                                 bg=self.bg_color)
        security_note.pack(pady=(5, 0))
    
    def log_event(self, message):
        """Ajoute un message au journal"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.config(state="normal")
        self.log_text.insert("end", f"[{timestamp}] {message}\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")
    
    def update_status(self, infected=False):
        """Met à jour l'état du système"""
        self.system_clean = not infected
        if infected:
            self.status_label.config(text="⚠️ SYSTÈME COMPROMIS", foreground=self.warning_color)
        else:
            self.status_label.config(text="✅ SYSTÈME SAIN", foreground=self.success_color)
    
    def start_simulation(self):
        """Démarre la simulation complète"""
        if not self.simulation_active:
            self.simulation_active = True
            self.start_btn.config(state="disabled")
            
            # Lancer la simulation dans un thread séparé
            thread = threading.Thread(target=self.run_simulation)
            thread.daemon = True
            thread.start()
    
    def run_simulation(self):
        """Exécute la simulation complète"""
        try:
            # Étape 1: Téléchargement
            self.simulate_download()
            
            # Étape 2: Installation
            self.simulate_installation()
            
            # Étape 3: Actions malveillantes
            self.simulate_malicious_actions()
            
            # Fin de simulation
            self.root.after(0, self.simulation_complete)
            
        except Exception as e:
            self.log_event(f"Erreur lors de la simulation: {str(e)}")
    
    def simulate_download(self):
        """Simule le téléchargement"""
        self.log_event(f"🌐 Début du téléchargement de '{self.trojan_name}'")
        self.log_event("Connexion au serveur de téléchargement...")
        
        for i in range(101):
            time.sleep(0.03)
            self.root.after(0, lambda v=i: self.progress.config(value=v))
            self.root.after(0, lambda v=i: self.progress_label.config(text=f"{v}%"))
            
            if i % 25 == 0:
                messages = [
                    "Connexion au serveur mirror...",
                    "Téléchargement des paquets essentiels...",
                    "Vérification de l'intégrité des fichiers...",
                    "Finalisation du téléchargement..."
                ]
                self.root.after(0, lambda: self.log_event(random.choice(messages)))
        
        self.log_event("✅ Téléchargement terminé avec succès")
        self.log_event("⚠️  Le fichier semble légitime mais contient un composant caché")
    
    def simulate_installation(self):
        """Simule l'installation"""
        self.log_event("🔧 Lancement de l'installation...")
        self.log_event("Vérification de l'espace disque disponible...")
        time.sleep(1)
        
        steps = [
            "Extraction des fichiers du package d'installation...",
            "Installation des composants principaux...",
            "Configuration des paramètres système...",
            "⚠️  Installation silencieuse du composant additionnel...",
            "Création des entrées de registre pour le démarrage automatique...",
            "Désactivation partielle des protections Windows Defender...",
            "Modification des règles de pare-feu..."
        ]
        
        for step in steps:
            time.sleep(1.2)
            self.root.after(0, lambda s=step: self.log_event(s))
            
            # Ajouter un effet aléatoire pour rendre plus réaliste
            if random.random() > 0.7:
                time.sleep(0.5)
                self.root.after(0, lambda: self.log_event("   ✓ Opération réussie"))
        
        self.log_event("✅ Installation terminée avec succès")
        self.root.after(0, lambda: self.update_status(infected=True))
        self.log_event("❌ Le système a été compromis par le cheval de Troie")
    
    def simulate_malicious_actions(self):
        """Simule les actions malveillantes"""
        self.log_event("⚡ Activation des composants malveillants...")
        time.sleep(1.5)
        
        actions = [
            "Collecte des informations système...",
            "Analyse des processus en cours d'exécution...",
            "Recherche de fichiers sensibles...",
            "Scan du réseau local...",
            "Création d'une porte dérobée persistante...",
            "Connexion au serveur de commande et contrôle (C&C)...",
            "Chiffrement des données préparatoire...",
            "Transfert des informations volées..."
        ]
        
        for action in actions:
            time.sleep(1.2)
            self.root.after(0, lambda a=action: self.log_event(a))
            
            # Simuler des actions spécifiques pour certains événements
            if "fichiers sensibles" in action:
                time.sleep(0.8)
                for file in random.sample(self.system_files, 3):
                    self.root.after(0, lambda f=file: self.log_event(f"   📁 Accès à {f}"))
            
            if "Transfert" in action:
                time.sleep(1)
                self.root.after(0, lambda: self.log_event("   📤 Envoi des données vers 94.130.74.65:443"))
        
        # Afficher les informations collectées
        self.log_event("📋 Informations système collectées:")
        for key, value in self.system_info.items():
            time.sleep(0.4)
            self.root.after(0, lambda k=key, v=value: self.log_event(f"   - {k}: {v}"))
        
        self.log_event("💀 Système complètement compromis")
        self.log_event("✅ Toutes les actions malveillantes ont été exécutées avec succès")
    
    def simulation_complete(self):
        """Finalise la simulation"""
        self.log_event("="*60)
        self.log_event("💀 SIMULATION TERMINÉE - SYSTÈME COMPROMIS")
        self.log_event("="*60)
        self.log_event("📊 RÉSUMÉ DE L'ATTAQUE:")
        self.log_event("✓ Logiciel malveillant installé avec succès")
        self.log_event("✓ Informations système volées et transférées")
        self.log_event("✓ Porte dérobée persistante activée")
        self.log_event("✓ Désactivation partielle des défenses")
        self.log_event("✓ Système vulnérable à d'autres attaques")
        self.log_event("")
        self.log_event("🛡️ CONSEILS DE PROTECTION:")
        self.log_event("- Vérifier la source et la réputation des logiciels")
        self.log_event("- Utiliser un antivirus à jour et un pare-feu")
        self.log_event("- Maintenir le système et les applications à jour")
        self.log_event("- Éviter les téléchargements depuis des sources non officielles")
        self.log_event("- Surveiller les processus et connexions réseau suspects")
        
        self.simulation_active = False
        self.start_btn.config(state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    app = TrojanSimulator(root)
    root.mainloop()