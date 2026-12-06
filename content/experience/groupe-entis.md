---
title: "Responsable Support & Infrastructure IT"
description: "Groupe Entis (Annecy) — Responsable Support & Infrastructure IT depuis janvier 2026 ; administrateur systèmes et réseaux de février 2025 à décembre 2025."
# Entree de journal : la periode de la colonne de dates est la date de
# debut de l'experience (fevrier 2025), les deux lignes de poste portent
# leurs propres periodes.
date: 2025-02-01
dateString: "février 2025"
ongoing: true
roles:
  - "Responsable Support & Infrastructure IT, depuis janvier 2026"
  - "Administrateur systèmes et réseaux, de février à décembre 2025"
ctx: "Groupe Entis (Annecy)"
draft: false
tags: ["Microsoft 365", "Microsoft Entra ID", "Active Directory", "Python", "PowerShell", "Intune", "macOS", "Grafana", "Uptime Kuma", "Zabbix", "Automatisation", "Support IT", "Exchange Online", "Windows", "Linux", "Ansible", "Git", "Forgejo", "Semaphore UI", "Apache Guacamole"]
showToc: false
weight: 300
---

<p class="article__org"><a href="https://groupe-entis.fr">Groupe Entis</a></p>

## Description

### Février 2025 – décembre 2025 — Administrateur systèmes et réseaux

Rejoignant Entis Mutuelles en février 2025, j'ai administré les environnements Microsoft 365, Active Directory et Microsoft Entra ID, avec une attention particulière portée à la gouvernance des identités, à la gestion des accès et à l'automatisation des opérations récurrentes. J'ai ensuite déployé et administré les postes Windows et macOS via Microsoft Intune, dans une logique d'unification de la gestion des terminaux : la migration depuis Jamf vers Microsoft Intune a porté sur 95 Mac, avec le recours à Apple Business Manager.

### Janvier 2026 – aujourd'hui — Responsable Support & Infrastructure IT

Ce poste, obtenu par promotion interne, m'amène à piloter le support et à accompagner les projets d'évolution du système d'information. J'assure le management de proximité d'une équipe support de trois personnes, avec un pilotage par les indicateurs et des bilans trimestriels. Je siège également au comité d'architecture technique.

Je suis référent désigné de plusieurs domaines :

* **Identités et accès** : Active Directory, Microsoft Entra ID, MFA, accès conditionnel, cycle de vie des comptes.
* **Poste de travail et terminaux** : Microsoft Intune, packaging Windows et macOS, téléphonie mobile.
* **Gouvernance des systèmes Windows et Linux** : politique des versions, gestion de l'obsolescence, images de référence.
* **Services d'infrastructure** : DNS, DHCP, contrôleurs de domaine, NTP, administration de la PKI.
* **Bastion d'accès distant** (dont Nginx Proxy Manager), supervision et gestion des correctifs serveurs.

### Industrialisation du parcours utilisateurs

Historiquement portée par plusieurs scripts PowerShell indépendants, la gestion du cycle de vie des utilisateurs a été repensée autour d'une architecture Python centralisée : orchestrateur, environnements virtuels dédiés, gestion centralisée des configurations et synchronisation avec les données RH. Cette plateforme, utilisée par l'équipe, couvre la création, la modification et la désactivation des comptes, l'attribution des licences Microsoft 365, le déploiement des signatures Letsignit et le suivi du matériel informatique.

### Chaîne d'industrialisation

J'ai conçu et mis en production une chaîne de déploiement continue fondée sur Forgejo, Semaphore UI et Ansible, notamment pour les playbooks de durcissement Ubuntu. La gestion des correctifs serveurs s'appuie sur des playbooks de déploiement progressif.

### Supervision

La refonte de la supervision (Zabbix, Grafana, Uptime Kuma) est en cours : la plateforme cible est validée et la migration des éléments existants est engagée.

### Périmètre et contributions

Sur les sujets qui ne relèvent pas de mon périmètre de référent — réseau et pare-feu, sécurité opérationnelle, sauvegardes, virtualisation, pilotage contractuel des prestataires, conformité réglementaire et revues des accès — j'interviens comme contributeur.
