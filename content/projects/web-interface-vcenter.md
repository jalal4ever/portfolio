---
title: "Création de machines virtuelles"
h1: "Une interface web pour gérer la création des machines virtuelles"
description: "Conception d'une interface web pour créer, configurer et provisionner les machines virtuelles de l'entreprise, avec vCenter, Vagrant et Ansible."
date: 2024-01-01
dateString: "De janvier 2024 à avril 2024"
lastmod: 2026-12-22
draft: false
tags: ["PowerShell", "Batch", "PHP", "Ansible", "Vagrant", "VMware", "Vcenter", "JSON", "Python"]
# Quatre etiquettes affichees au maximum, dans cet ordre. Les tags restent
# le vocabulaire de la taxonomie.
etiquettes:
  - "VMware vCenter"
  - "PowerShell"
  - "Vagrant"
  - "Ansible"
keywords: ["interface de création de machines virtuelles", "vCenter", "Vagrant", "provisionnement de machines virtuelles"]
# Quatre etiquettes declarees au maximum, les memes que les etiquettes
# affichees. Le contexte de cette fiche n'est pas confirme : on garde
# les 4 technologies de la liste et rien d'autre.
about: ["VMware vCenter", "PowerShell", "Vagrant", "Ansible"]
showToc: false
weight: 203
ogImage: "/og/web-interface-vcenter.png"
cover:
    image: "cover-dark.webp"
    imageLight: "cover-light.webp"
    alt: "Couverture du projet de création de machines virtuelles"
---

J'ai conçu cette interface web, qui permet de créer et de configurer de façon centralisée les machines virtuelles de l'entreprise. Elle s'appuie sur vCenter pour gérer les environnements virtuels et dessert les différents ESX. Le projet s'est déroulé de janvier à avril 2024.

## Centraliser la création des machines virtuelles

L'interface centralise la création des machines virtuelles sur les différents ESX de l'entreprise. Elle fournit aux intervenants les fonctions de gestion nécessaires.

## PHP, vCenter, Vagrant, Ansible, PowerShell et Batch

J'ai mis en œuvre une combinaison de technologies : PHP pour le développement de l'interface, vCenter pour la gestion des environnements virtuels, Vagrant pour la configuration des environnements de développement, Ansible pour l'automatisation des tâches de configuration, ainsi que PowerShell et Batch pour l'automatisation des opérations système. Le résultat est un processus automatisé et cohérent pour la création et la configuration des machines virtuelles.

## Les opérations courantes

Les administrateurs provisionnent les machines virtuelles sur les ESX de l'entreprise depuis une interface unique. Ansible et Vagrant prennent en charge la configuration, et la navigation entre les machines reste simple pour les intervenants.

Le cadre de la mission est détaillé dans la fiche [Sully Group](/experience/sully/).

## Technologies

VMware vCenter, PHP, Vagrant, Ansible, PowerShell et Batch. Statut : terminé en avril 2024.
