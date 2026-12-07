---
title: "Bastion d'accès distant pour les administrateurs et les partenaires"
description: "Choix, conception et mise en production d'un bastion Apache Guacamole utilisé par 40 administrateurs et prestataires et 20 utilisateurs RemoteApp."
# Date technique : date de publication de la fiche. La date de debut reste
# a confirmer : le marqueur est visible dans la page et bloque la production.
date: 2026-12-06
dateString: "[À COMPLÉTER : mois et année de début], en production"
draft: false
tags: ["Apache Guacamole", "Linux", "Sécurité", "Identité"]
showToc: false
weight: 199
cover:
    image: "projects/bastion-acces-distant/Cover.webp"
---

## Un accès contrôlé aux serveurs

Les administrateurs internes et les prestataires partenaires doivent accéder aux serveurs du groupe de façon contrôlée, sur plusieurs environnements.

## Choisir et déployer la solution

J'ai rédigé le cahier des charges. J'ai comparé trois solutions du marché selon des critères techniques et économiques, puis recommandé et retenu Apache Guacamole. J'ai conçu la solution et l'ai mise en production sur trois environnements. J'ai ensuite rédigé les procédures d'administration et d'exploitation.

## Un domaine d'exploitation

La solution est en production pour 40 administrateurs et prestataires et 20 utilisateurs RemoteApp. Le projet est devenu un domaine d'exploitation dont je suis référent, avec la gestion des comptes et des droits des partenaires, l'accès aux serveurs, le maintien en conditions opérationnelles, le durcissement, les évolutions et le diagnostic des incidents. Je l'exploite et la maintiens en l'état.
