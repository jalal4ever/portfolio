---
title: "Bastion d'accès distant pour les administrateurs et les partenaires"
description: "Choix, conception et mise en production d'un bastion Apache Guacamole, de juillet 2026 à octobre 2026, utilisé par 40 administrateurs et prestataires et 20 utilisateurs RemoteApp."
# Periode confirmee : le projet a demarre en juillet 2026 et s est termine en
# octobre 2026. La date du front matter est le debut du projet.
date: 2026-07-01
dateString: "De juillet 2026 à octobre 2026"
draft: false
tags: ["Apache Guacamole", "Linux"]
showToc: false
weight: 199
ogImage: "/og/bastion-acces-distant.png"
cover:
    image: "cover-dark.webp"
    imageLight: "cover-light.webp"
---

## Un accès contrôlé aux serveurs

Les administrateurs internes et les prestataires partenaires doivent accéder aux serveurs du groupe de façon contrôlée, sur plusieurs environnements.

## Choisir et déployer la solution

J'ai rédigé le cahier des charges. J'ai comparé trois solutions du marché selon des critères techniques et économiques, puis recommandé et retenu Apache Guacamole. J'ai conçu la solution et l'ai mise en production sur trois environnements. J'ai ensuite rédigé les procédures d'administration et d'exploitation.

## Un domaine d'exploitation

La solution est en production pour 40 administrateurs et prestataires et 20 utilisateurs RemoteApp. Le projet est devenu un domaine d'exploitation dont je suis référent, avec la gestion des comptes et des droits des partenaires, l'accès aux serveurs, le maintien en conditions opérationnelles, le durcissement, les évolutions et le diagnostic des incidents. Je l'exploite et la maintiens en l'état. Le projet s'est terminé en octobre 2026 ; la solution est en production depuis.
