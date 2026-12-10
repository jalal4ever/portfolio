---
title: "Semaphore UI Ansible"
h1: "Forgejo, Ansible et Semaphore UI"
description: "J'ai conçu une chaîne Forgejo, Ansible et Semaphore UI : dépôt commun pour les runbooks et les playbooks, correctifs des serveurs depuis Semaphore UI."
# La date reelle de mise en production n est pas renseignee par le
# responsable : elle reste a confirmer. Aucune date n est supposee ici,
# le champ date est donc absent et la mention affichee reste generique.
dateString: "En production"
draft: false
tags: ["Forgejo", "Git", "Ansible", "Semaphore UI", "Ubuntu", "Windows Server"]
keywords: ["Semaphore UI Ansible", "patch management des serveurs", "centralisation des playbooks Ansible", "dépôt Forgejo pour runbooks"]
about: ["Forgejo", "Ansible", "Semaphore UI", "Ubuntu"]
showToc: false
weight: 201
ogImage: "/og/forgejo-ansible-semaphore-ui.png"
cover:
    image: "cover-dark.webp"
    imageLight: "cover-light.webp"
    alt: "Couverture du projet Forgejo, Ansible et Semaphore UI"
---

La chaîne Semaphore UI Ansible que j'ai conçue et mise en production fait tourner les playbooks de l'équipe depuis une interface partagée, adossée à un dépôt Forgejo commun. J'ai voulu que l'équipe dispose d'un seul endroit pour ses runbooks, ses playbooks Ansible et ses scripts. La chaîne est en production et je suis référent de la gestion des correctifs des serveurs : l'intégration des serveurs Windows et Linux se poursuit.

## Un dépôt commun pour les runbooks, les playbooks et les scripts

J'ai mis en place un dépôt Forgejo commun à l'équipe pour les runbooks, les playbooks Ansible et les scripts. Ce dépôt est la source des playbooks que Semaphore UI exécute : il rassemble dans un seul endroit la documentation d'exploitation et les automatisations qui l'appliquent.

## Une règle simple : la validation par la DSI

La règle du dépôt tient en une phrase : tout ce qui s'y trouve est validé par la DSI. Chaque modification est tracée dans le dépôt, ce qui garde l'historique des actions de l'équipe.

## Lancer les playbooks Ansible depuis Semaphore UI

Semaphore UI s'appuie sur ce dépôt : les playbooks Ansible y sont centralisés et se lancent depuis une interface partagée par l'équipe. 

## Les playbooks de durcissement Ubuntu en production

Les playbooks de durcissement Ubuntu sont en production. Ils appliquent les règles de durcissement du système d'exploitation sur les serveurs concernés.

## La gestion des correctifs des serveurs

La gestion des correctifs des serveurs Windows et Linux passe progressivement par Semaphore UI. L'intégration n'est pas terminée.

## Référent de la gestion des correctifs

J'ai conçu et mis en production cette chaîne, j'en assure la maintenance et je suis référent de la gestion des correctifs des serveurs chez le [Groupe Entis](/experience/groupe-entis/).

Le [bastion d'accès distant](/projects/bastion-acces-distant/) fait partie des projets que j'ai conduits dans ce même périmètre.

La [refonte de la supervision](/projects/refonte-supervision/) en fait partie également.

## Technologies

Forgejo, Ansible, Semaphore UI et Ubuntu ont été utilisés sur ce projet. Statut : en production.
