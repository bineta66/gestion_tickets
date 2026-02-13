README – Système de suivi d'incidents (Helpdesk)
 Contexte

Dans un centre de formation comme Simplon ou à l’UNCHK, les demandes d’assistance sont nombreuses : problèmes matériels, accès aux plateformes, besoins en équipement, etc.
Ces demandes arrivent souvent par téléphone ou messages et ne sont pas correctement suivies.

Cette application propose une solution console centralisée permettant :

aux utilisateurs de créer et suivre leurs tickets

aux administrateurs de superviser toutes les demandes

de garantir la sécurité grâce au hachage des mots de passe avec bcrypt

Objectifs du projet

Mettre en place une authentification sécurisée

Créer une base de données relationnelle

Gérer les droits selon les rôles

Assurer la traçabilité des demandes

Développer des composants d’accès aux données propres

Technologies utilisées

Python

MySQL

bcrypt

Architecture modulaire

Fonctionnalités
Utilisateur

Inscription

Connexion sécurisée

Création de ticket

Voir uniquement ses tickets

Modifier ou supprimer ses tickets si non résolus

Déconnexion

Administrateur

Voir tous les tickets du système

Changer le statut d’un ticket :

En attente

En cours

Résolu

Déconnexion

Sécurité

Les mots de passe ne sont jamais stockés en clair.
Ils sont hachés avec bcrypt lors de l’inscription et vérifiés au moment du login.

Chaque ticket est obligatoirement lié à l’ID de son créateur.

Structure de la base de données
Table users

id

nom

email (unique)

password (hashé)

role (admin / user)

Table tickets

id

titre

description

urgence (faible, moyen, eleve)

statut (En attente, En cours, Résolu)

user_id (clé étrangère)

Organisation du projet
helpdesk
  main.py          
      -> menu principal
 authentification.py  
 -> inscription / login
 tickets.py           
 -> gestion des tickets
  db.py               
   -> connexion base de données
  saisie.py           
   -> contrôle des entrées

Lancer le projet

Créer la base de données MySQL

Installer les dépendances :

pip install bcrypt mysql-connector-python


Lancer :

python main.py

Améliorations possibles

Interface graphique

Envoi d’email automatique

Historique des modifications

Priorisation intelligente des urgences

Dashboard statistiques