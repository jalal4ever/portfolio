---
title: "Industrialisation du parcours utilisateurs : de PowerShell à Python"
description: "Conception d'une plateforme centralisée pour automatiser et fiabiliser la gestion du cycle de vie des utilisateurs au sein du système d'information."
date: 2025-01-01
dateString: "De 2025 à 2026"
draft: false
tags: ["Python", "PowerShell", "Microsoft 365", "Active Directory", "Microsoft Entra ID", "Git", "SharePoint", "Letsignit"]
showToc: false
weight: 202
ogImage: "/og/interface-gestion-utilisateurs.png"
cover:
    image: "cover-dark.webp"
    imageLight: "cover-light.webp"
---

## Une gestion centralisée du cycle de vie

La gestion du cycle de vie des utilisateurs constitue un processus critique au sein du système d'information. Chaque arrivée, mobilité ou départ implique de nombreuses opérations, qui exigent rigueur, cohérence et traçabilité.

Historiquement, ces opérations reposaient sur plusieurs scripts PowerShell indépendants permettant d'automatiser certaines tâches d'administration. Performants à leurs débuts, ces scripts ont ensuite souffert de la maintenance, de la gestion des dépendances et de l'hétérogénéité des versions utilisées par les administrateurs.

J'ai donc repensé la solution autour d'une plateforme centralisée, capable d'accompagner durablement l'évolution des besoins de l'entreprise.

## Une plateforme Python

Cette nouvelle génération d'outils repose sur une architecture Python modulaire, conçue pour améliorer la fiabilité, la maintenabilité et l'évolutivité des traitements.

L'écosystème s'appuie notamment sur Python pour l'automatisation et l'orchestration des processus, sur des environnements virtuels Python pour garantir l'isolation des dépendances, sur un dépôt Git centralisé qui assure la gestion des versions et la diffusion des évolutions, sur SharePoint comme référentiel centralisé de configuration, sur Active Directory et Microsoft Entra ID pour la gestion des identités, et sur Microsoft 365 et Letsignit pour les services utilisateurs.

Cette approche garantit à chaque administrateur de travailler avec les mêmes versions de composants et les mêmes paramètres de configuration.

## Une configuration versionnée

Un orchestrateur centralisé pilote l'ensemble des opérations métier. Plutôt que de maintenir localement plusieurs scripts indépendants, il récupère automatiquement les modules validés depuis le dépôt Git de l'équipe.

Cette architecture assure l'utilisation des dernières versions validées, simplifie la maintenance des développements, améliore la gouvernance des évolutions, réduit les écarts entre les environnements d'administration et facilite l'intégration de nouvelles fonctionnalités. Les fichiers de configuration sont centralisés sur SharePoint, ce qui garantit la cohérence des paramètres appliqués en production.

## Ce que la plateforme permet

Depuis une interface unique, les administrateurs peuvent créer les nouveaux collaborateurs, modifier les informations existantes, attribuer les licences Microsoft 365, déployer automatiquement les signatures Letsignit, affecter le matériel informatique, gérer les groupes et habilitations, contrôler les informations de référence, et préparer et suivre les départs des collaborateurs.

## Des données synchronisées

La fiabilité d'un système d'information repose avant tout sur la qualité de ses données. La plateforme intègre des mécanismes de synchronisation rapprochant les informations issues des référentiels RH de celles présentes dans les différents systèmes administrés.

Cette démarche permet de détecter rapidement les données incohérentes, de renforcer la cohérence des informations utilisateurs, de fiabiliser les référentiels, de limiter les erreurs administratives et de sécuriser les processus d'entrée et de sortie.

L'objectif est de disposer d'une vision fiable et actualisée de chaque collaborateur au long de son parcours dans l'entreprise.

## Les opérations quotidiennes

Toutes les actions liées au cycle de vie des utilisateurs sont accessibles depuis une interface unique, cohérente et standardisée. Les arrivées sont préparées en quelques clics, les licences attribuées automatiquement, les signatures déployées sans intervention manuelle, les équipements suivis, et les départs sécurisés et tracés.

La plateforme ne se limite pas à l'automatisation de tâches administratives. Elle constitue un levier d'industrialisation des processus IT, qui gagne en fiabilité, en traçabilité et en qualité de service, tout en préparant les évolutions du système d'information.
