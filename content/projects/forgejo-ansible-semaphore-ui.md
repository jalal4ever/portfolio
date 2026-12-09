---
title: "Industrialiser l'exploitation avec Forgejo, Ansible et Semaphore UI"
description: "Un dépôt commun pour les runbooks, playbooks et scripts validés par la DSI, et Semaphore UI pour exécuter les playbooks Ansible et gérer les correctifs des serveurs."
# La date reelle de mise en production n est pas renseignee par le
# responsable : elle reste a confirmer. Aucune date n est supposee ici,
# le champ date est donc absent et la mention affichee reste generique.
dateString: "En production"
draft: false
tags: ["Forgejo", "Git", "Ansible", "Semaphore UI", "Ubuntu", "Windows Server"]
showToc: false
weight: 201
ogImage: "/og/forgejo-ansible-semaphore-ui.png"
cover:
    image: "cover-dark.webp"
    imageLight: "cover-light.webp"
---

## Un seul dépôt pour l'équipe

J'ai voulu que l'équipe dispose d'un seul endroit pour ses runbooks, ses playbooks Ansible et ses scripts, avec une règle simple : tout ce qui s'y trouve a été validé par la DSI. J'ai mis en place Forgejo comme dépôt commun. Chaque modification y est tracée et relue avant d'être retenue.

## Lancer les playbooks depuis une interface commune

Semaphore UI s'appuie sur ce dépôt. Les playbooks Ansible y sont centralisés et se lancent depuis une interface partagée par l'équipe. Les playbooks de durcissement Ubuntu tournent déjà en production.

## Les correctifs des serveurs

La gestion des correctifs des serveurs Windows et Linux passe progressivement par Semaphore UI. L'intégration des serveurs se poursuit et n'est pas encore terminée.

## Aujourd'hui

J'ai conçu et mis en production cette chaîne. J'en assure la maintenance au quotidien : je suis référent de la gestion des correctifs des serveurs.
