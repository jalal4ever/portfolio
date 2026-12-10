---
title: "Automatisation des identités"
h1: "Automatisation du cycle de vie des identités"
description: "Les scripts PowerShell de gestion des comptes ont été réécrits en Python dans un orchestrateur commun : création, modification, désactivation, suppression."
date: 2025-01-01
dateString: "De 2025 à 2026"
draft: false
tags: ["Python", "PowerShell", "Microsoft 365", "Active Directory", "Microsoft Entra ID", "Git", "SharePoint", "Letsignit"]
keywords: ["automatisation du cycle de vie des identités", "script Python Active Directory", "Entra ID", "provisionning des comptes utilisateurs"]
about: ["Python", "PowerShell", "Active Directory", "Microsoft Entra ID"]
showToc: false
weight: 202
ogImage: "/og/interface-gestion-utilisateurs.png"
cover:
    image: "cover-dark.webp"
    imageLight: "cover-light.webp"
    alt: "Couverture du projet d'automatisation du cycle de vie des identités"
---

L'automatisation du cycle de vie des identités repose aujourd'hui sur un orchestrateur Python commun, utilisé par l'équipe. Les scripts PowerShell qui le précédaient ont été réécrits en Python entre 2025 et 2026. L'orchestrateur automatise la création, la modification, la désactivation et la suppression des comptes, dans Active Directory et Microsoft Entra ID.

## Des scripts PowerShell indépendants à un orchestrateur Python

Les opérations reposaient sur plusieurs scripts PowerShell indépendants, difficiles à maintenir au fil des versions. J'ai réécrit ces traitements en Python dans un orchestrateur commun, dont l'équipe se sert au quotidien. Chaque administrateur travaille ainsi avec les mêmes composants et les mêmes paramètres d'exécution.

## Un point d'entrée unique pour les opérations

Depuis l'orchestrateur, les opérations du cycle de vie des comptes sont accessibles depuis une interface unique, cohérente et standardisée. Créer, modifier, désactiver ou supprimer un compte se fait de la même manière, dans Active Directory comme dans Microsoft Entra ID.

## Active Directory et Microsoft Entra ID dans le même traitement

L'orchestrateur intervient dans les deux référentiels. Les comptes d'Active Directory et de Microsoft Entra ID sont gérés par le même traitement Python.

## Une configuration centralisée sur SharePoint

Les fichiers de configuration sont centralisés sur SharePoint, ce qui assure la cohérence des paramètres appliqués en production. L'orchestrateur récupère les modules validés depuis le dépôt Git de l'équipe, ce qui simplifie la maintenance et la gouvernance des évolutions. Letsignit est également utilisé par la plateforme pour le déploiement des signatures.

## Référent de la gestion des identités

Je suis référent de la gestion des identités chez le [Groupe Entis](/experience/groupe-entis/).

La [migration Jamf vers Intune](/projects/migration-jamf-pro-vers-intune/) unifie la gestion des postes Windows et macOS.

## Technologies

Python, PowerShell, Active Directory, Microsoft Entra ID et SharePoint ont été utilisés sur ce projet. Statut : en production.
