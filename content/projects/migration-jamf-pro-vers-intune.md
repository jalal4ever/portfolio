---
title: "Migration Jamf vers Intune"
h1: "Migration des macOS de Jamf Pro vers Microsoft Intune"
description: "Migration des macOS de Jamf Pro vers Microsoft Intune : configuration d'Intune et d'Apple Business Manager, packages, stratégies et patch management macOS."
date: 2025-11-01
dateString: "De novembre 2025 à mars 2026"
lastmod: 2026-12-22
draft: false
tags: ["Microsoft Intune", "macOS", "Jamf", "Apple Business Manager", "Microsoft 365"]
keywords: ["migration Jamf vers Intune", "gestion des Mac avec Intune", "patch management macOS", "Apple Business Manager"]
about: ["Microsoft Intune", "Apple Business Manager", "macOS", "Jamf Pro"]
showToc: false
weight: 198
ogImage: "/og/migration-jamf-pro-vers-intune.png"
cover:
    image: "cover-dark.webp"
    imageLight: "cover-light.webp"
    alt: "Couverture du projet de migration des macOS de Jamf Pro vers Microsoft Intune"
---

La migration Jamf vers Intune a porté sur la flotte macOS du Groupe Entis, reprise progressivement par Microsoft Intune. J'ai pris l'initiative du projet et je l'ai piloté de la préparation de la plateforme à la mise en production, de novembre 2025 à mars 2026. 70 Mac ont été migrés et Jamf Pro est arrêté.

## Configurer Intune et Apple Business Manager pour les macOS

Le point de départ a été la configuration d'Intune et d'Apple Business Manager, pour que la flotte macOS soit pilotée dans les mêmes conditions que les autres terminaux : enrôlement des appareils, configuration, conformité, sécurité, applications et mises à jour. Le fonctionnement de la plateforme est décrit dans la [documentation Microsoft Intune](https://learn.microsoft.com/fr-fr/intune/fundamentals/what-is-intune).

## Préparer les packages et les stratégies de gestion

J'ai fait le packaging des applications macOS et défini les stratégies nécessaires à la gestion des Mac : règles de conformité, paramètres de sécurité, déploiement des applications et rythme des mises à jour. Le patch management des Mac a été mis en place dans Intune.

## Planifier la migration avec les services et le support

J'ai planifié la migration avec les services concernés et organisé l'équipe support pour qu'elle réalise l'enrôlement et le suivi des postes.

## Harmoniser les postes Windows, macOS et iOS

La migration des Mac a rapproché les postes Windows et macOS dans un outil unique, ce qui simplifie l'exploitation : la plateforme suit aujourd'hui environ 400 terminaux. J'exploite la plateforme au quotidien et je suis référent du poste de travail et des terminaux au [Groupe Entis](/experience/groupe-entis/).

L'[automatisation du cycle de vie des identités](/projects/interface-gestion-utilisateurs/) prépare les comptes des utilisateurs au fil de leur parcours.

## Technologies

Microsoft Intune, Apple Business Manager, macOS et Jamf Pro. Statut : terminé en mars 2026.
