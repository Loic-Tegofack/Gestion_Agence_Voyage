# 🧳 Gestion Agence de Voyages

Application desktop de gestion complète pour une agence de voyages, développée en Python dans le cadre d'un projet académique.  
Elle couvre l'ensemble du cycle de vie d'une agence : gestion des offres, des destinations, des transports, des réservations et des clients — avec un système de rôles et une interface graphique intuitive.

---

## 🎯 Objectifs du projet

- Concevoir une application métier complète en suivant une architecture **MVC stricte**
- Implémenter un **système de rôles** (visiteur, client, personnel) avec accès différenciés
- Manipuler une **base de données relationnelle** SQLite via des modèles dédiés
- Construire une **interface graphique desktop** avec FreeSimpleGUI

---

## 🏗️ Architecture

Le projet suit une architecture **MVC (Modèle - Vue - Contrôleur)** avec séparation stricte des responsabilités :

```
Gestion_Agence_Voyage/
│
├── modele/                  # Couche données — accès direct à la BDD
│   ├── destination_model.py
│   ├── transport_model.py
│   ├── offre_model.py
│   ├── reservation_model.py
│   └── utilisateur_model.py
│
├── Controleur/              # Couche logique métier — validation et orchestration
│   ├── destination_controleur.py
│   ├── transport_controleur.py
│   ├── offre_controleur.py
│   ├── reservation_controleur.py
│   └── utilisateur_controleur.py
│
├── Vue/                     # Couche présentation — interfaces FreeSimpleGUI
│   ├── client_vue.py
│   ├── personnel.py
│   ├── offre_vue.py
│   ├── destination_vue.py
│   ├── transport.py
│   ├── reservation_vue.py
│   └── connexion_vue.py
│
├── Databases/               # Base de données et schéma SQL
│   ├── db.py                # Connexion partagée (singleton)
│   └── shema_sql.py         # Initialisation des tables
│
└── main.py                  # Point d'entrée de l'application
```

---

## ✨ Fonctionnalités

### 👤 Espace Client
- Consultation du catalogue des offres de voyage
- Réservation et annulation d'une offre
- Suivi des réservations en cours
- Historique des voyages passés
- Gestion du compte personnel

### 🛠️ Espace Personnel
- Gestion complète des offres (CRUD)
- Gestion des destinations et des transports
- Suivi et gestion des réservations clients (confirmation, annulation, **suppression multiple**)
- Gestion des comptes clients
- Tableau de bord centralisé avec navigation par onglets

### 🔐 Système de rôles
| Rôle | Accès |
|------|-------|
| Visiteur | Consultation du catalogue uniquement |
| Client | Réservations + espace personnel |
| Personnel | Gestion complète de l'agence |

---

## 🗄️ Modèle de données

```
Utilisateur ──< Reservation >── Offre ──> Destination
                                  │
                                  └──> Transport
```

**Tables principales :**
- `Utilisateur` — clients et personnel avec rôles
- `Destination` — villes et pays disponibles
- `Transport` — véhicules avec capacité, prix et matricule
- `Offre` — voyages combinant destination + transport + dates
- `Reservation` — lien client/offre avec statut (en attente / confirmé / annulé)

---

## 🧰 Stack Technique

| Composant | Technologie |
|-----------|-------------|
| Langage | Python 3.x |
| Interface graphique | FreeSimpleGUI |
| Base de données | SQLite |
| Hashage des mots de passe | hashlib (SHA-256) |
| Architecture | MVC |

---

## 🚀 Installation et lancement

### Prérequis
```bash
pip install FreeSimpleGUI
```

### Lancer l'application
```bash
git clone https://github.com/Loic-Tegofack/Gestion_Agence_Voyage.git
cd Gestion_Agence_Voyage
python main.py
```

> **Note :** La base de données SQLite est créée automatiquement au premier lancement.  
> Pour créer le premier compte personnel (bootstrap), un script d'initialisation manuel est nécessaire car l'interface requiert un compte existant pour en créer un nouveau.

---

## 💡 Choix techniques notables

- **Connexion SQLite partagée** via un singleton (`db.py`) pour éviter les conflits de lecture/écriture entre modèles
- **Contrôleurs comme seule porte d'entrée** — les vues n'accèdent jamais directement aux modèles
- **`ValueError` comme signal métier** — levée par les contrôleurs, capturée par les vues pour afficher des messages utilisateur
- **`sg.Table`** pour les interfaces personnel (efficacité), **`sg.Frame`** pour les interfaces client (esthétique)
- **Suppression multiple** de réservations via `TABLE_SELECT_MODE_EXTENDED` + sélection Ctrl+Clic

---

## 📌 Axes d'amélioration identifiés

- Passage à PostgreSQL pour la robustesse en production
- Migration vers une architecture web (FastAPI + React) — en cours de conception
- Ajout d'un rôle Administrateur
- Génération de PDF de confirmation de réservation
- Gestion du nombre de places disponibles par offre

---

## 👨‍💻 Auteur

**Loic Tegofack**  
Étudiant ingénieur — ESIGELEC  
[GitHub](https://github.com/Loic-Tegofack)
