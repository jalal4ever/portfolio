---
title: "Bastion Apache Guacamole"
h1: "Bastion d'accès distant avec Apache Guacamole"
description: "Bastion d'accès distant conçu et mis en production avec Apache Guacamole, pour les administrateurs, les prestataires et les utilisateurs RemoteApp."
date: 2026-07-01
dateString: "De juillet 2026 à octobre 2026"
lastmod: 2026-12-22
draft: false
tags: ["Apache Guacamole", "Linux"]
keywords: ["bastion Apache Guacamole", "bastion d'accès distant", "accès des prestataires aux serveurs", "RemoteApp"]
about: ["Apache Guacamole", "RemoteApp"]
showToc: false
weight: 199
ogImage: "/og/bastion-acces-distant.png"
cover:
    image: "cover-dark.webp"
    imageLight: "cover-light.webp"
    alt: "Couverture du projet de bastion d'accès distant avec Apache Guacamole"
---

J'ai conçu et mis en production le bastion Apache Guacamole du Groupe Entis. Il donne aux administrateurs, aux prestataires et aux utilisateurs RemoteApp un accès aux serveurs. Le projet s'est déroulé de juillet à octobre 2026, et la solution est en production depuis. Environ 40 administrateurs et prestataires, et 20 utilisateurs RemoteApp l'utilisent.

Apache Guacamole est un client web : la connexion à un serveur se fait depuis un navigateur, sans client à installer. Le fonctionnement du client est décrit dans la [documentation Apache Guacamole](https://guacamole.apache.org/doc/gug/).

## Un accès encadré aux serveurs, sur 3 environnements

Les administrateurs internes et les prestataires partenaires devaient accéder aux serveurs du groupe de façon contrôlée, sur plusieurs environnements. Le bastion d'accès distant répond à ce besoin : chaque utilisateur passe par le service, qui centralise les comptes et les droits.

## Écrire le cahier des charges et comparer 3 solutions

J'ai rédigé le cahier des charges du bastion d'accès distant, puis comparé 3 solutions du marché sur des critères techniques et économiques. J'ai recommandé et retenu Apache Guacamole. La comparaison a porté sur 2 volets : ce que la solution apporte au projet et ce qu'elle coûte.

## Concevoir la solution et la mettre en production

La mise en production a porté sur 3 environnements. La solution retenue s'appuie sur un client web, ce qui évite le déploiement d'un client sur chaque poste.

## Les procédures d'administration et d'exploitation

Les procédures décrivent les accès aux serveurs et les gestes d'exploitation du service.

## Un domaine d'exploitation dont je suis référent

Depuis la mise en production, je gère les comptes et les droits des partenaires (création, modification, révocation), l'accès aux serveurs, le maintien en conditions opérationnelles, le durcissement, les évolutions et le diagnostic des incidents. Ce projet s'inscrit dans mon poste de référent chez le [Groupe Entis](/experience/groupe-entis/).

## Technologies

Apache Guacamole. Statut : en production depuis octobre 2026.
