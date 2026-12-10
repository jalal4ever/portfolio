---
title: "Ivanti Endpoint Manager"
h1: "Refonte de la chaîne de déploiement Ivanti Endpoint Manager"
description: "J'ai refondu seul la chaîne de déploiement Ivanti Endpoint Manager chez NTN Europe : serveur réinstallé, nouvel agent, images Windows 10 et 11."
date: 2019-11-01
dateString: "De novembre 2019 à janvier 2025"
draft: false
# Les tags restent le vocabulaire de la taxonomie (URL stables) ; les
# etiquettes affichees sur la fiche et sur les cartes sont listees a part.
tags: ["Ivanti Endpoint Manager", "PowerShell", "PHP", "Python", "HTML", "CSS"]
etiquettes:
  - "Ivanti Endpoint Manager"
  - "Déploiement Windows"
  - "Gestion des correctifs"
  - "PowerShell"
keywords: ["Ivanti Endpoint Manager", "déploiement Windows sans intervention", "images Windows 10 et 11", "gestion des correctifs du poste de travail"]
about: ["Ivanti Endpoint Manager", "MBSDK", "PowerShell", "PHP"]
showToc: false
# L'ancienne fiche est fusionnee dans celle-ci : l'URL precedente reste
# accessible et redirige (301 Netlify, alias Hugo en local).
aliases:
  - /projects/web-interface-ivanti/
weight: 202
ogImage: "/og/refonte-chaine-deploiement-ivanti-epm.png"
cover:
    image: "cover-dark.webp"
    imageLight: "cover-light.webp"
    alt: "Couverture du projet de refonte de la chaîne de déploiement Ivanti Endpoint Manager"
---

La refonte de la chaîne de déploiement Ivanti Endpoint Manager que j'ai menée seul chez NTN Europe s'est déroulée de novembre 2019 à janvier 2025. Le déploiement sans intervention est atteint pour les postes standard et pour les applications métier homologuées. La solution a été validée par le responsable de l'équipe STPI.

## Reprendre la chaîne de déploiement à NTN Europe

J'ai repris seul la chaîne de déploiement Ivanti Endpoint Manager au sein de l'équipe STPI de NTN Europe, à Annecy. J'étais garant des stratégies de déploiement et de gestion des correctifs du poste de travail, et membre du comité poste de travail. Le cadre de la mission est détaillé dans la fiche [Sully Group](/experience/sully/).

## Un serveur réinstallé et un nouvel agent

Le travail a commencé par la réinstallation du serveur, en version 2019, et par le remplacement de l'agent. La refonte a porté sur l'ensemble de la chaîne, du serveur jusqu'au poste de travail.

## Des images Windows 10 et 11 multilingues

J'ai construit des images Windows 10 et 11 multilingues. J'ai également créé une interface de sélection des paramètres de déploiement, qui permet de retenir la configuration à appliquer.

## Une interface pour les opérations courantes

L'interface exploite les capacités du kit de développement logiciel (MBSDK) d'Ivanti Management and Control Service, associé au duo PowerShell et PHP, qui automatisent les processus. Elle permet de provisionner le système d'exploitation, de distribuer les logiciels et de publier des applications.

## Le déploiement sans intervention

Le déploiement sans intervention est atteint pour les postes standard et pour les applications métier homologuées. La solution a été validée par le responsable de l'équipe STPI. J'ai obtenu la certification Ivanti Certified Administrator en 2024.

## Technologies

Ivanti Endpoint Manager, MBSDK, PowerShell et PHP ont été utilisés sur ce projet. Statut : terminé en janvier 2025.
