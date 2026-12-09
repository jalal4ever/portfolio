---
title: "Responsable Support & Infrastructure IT"
description: "Groupe Entis (Annecy). Responsable Support & Infrastructure IT depuis janvier 2026, promotion interne, après un poste d'administrateur systèmes et réseaux de février à décembre 2025."
# Entree de journal : la periode de la colonne de dates est la date de
# debut de l'experience (fevrier 2025), les deux lignes de poste portent
# leurs propres periodes.
date: 2025-02-01
dateString: "Depuis février 2025"
ongoing: true
roles:
  - "Responsable Support & Infrastructure IT"
  - "Administrateur systèmes et réseaux, de février à décembre 2025"
roleNote: "depuis janvier 2026, promotion interne"
ctx: "Groupe Entis (Annecy)"
draft: false
tags: ["Microsoft 365", "Microsoft Entra ID", "Active Directory", "Python", "PowerShell", "Intune", "macOS", "Grafana", "Uptime Kuma", "Zabbix", "Automatisation", "Support IT", "Exchange Online", "Windows", "Linux", "Ansible", "Git", "Forgejo", "Semaphore UI", "Apache Guacamole"]
etiquettes:
  - "Microsoft Intune"
  - "Microsoft Entra ID"
  - "Active Directory"
  - "Python"
  - "Ansible"
  - "Zabbix"
  - "Apache Guacamole"
  - "Management d'équipe"
  - "MFA"
  - "Accès conditionnel"
  - "Apple Business Manager"
  - "macOS"
  - "Packaging"
  - "Semaphore UI"
  - "Forgejo"
  - "Grafana"
  - "Uptime Kuma"
  - "PKI"
  - "DNS"
  - "DHCP"
  - "Windows Server"
  - "Linux"
  - "Comité d'architecture"
  - "Pilotage par indicateurs"
friseEtiquettes:
  - "Microsoft Intune"
  - "Microsoft Entra ID"
  - "Python"
  - "Management d'équipe"
showToc: false
weight: 300
# Employeur : le logo et le nom sont rendus par le gabarit, a partir de ces
# trois champs. Le logotype est la declinaison monochrome officielle du
# groupe ; il est decoratif, le nom de l'employeur est ecrit a cote.
employer: "Groupe Entis"
employerURL: "https://groupe-entis.fr"
employerLogo: "entis"
---

## Responsable Support & Infrastructure IT
<p class="article__sub">depuis janvier 2026, promotion interne</p>

Ce poste, obtenu par promotion interne, m'amène à piloter le support et à accompagner les projets d'évolution du système d'information. J'assure le management de proximité d'une équipe support de trois personnes, avec un pilotage par les indicateurs et des bilans trimestriels. Je siège également au comité d'architecture technique.

Je suis référent désigné de plusieurs domaines.

Identités et accès. Active Directory, Microsoft Entra ID, MFA, accès conditionnel, cycle de vie des comptes.

Poste de travail et terminaux. Microsoft Intune, packaging Windows et macOS, téléphonie mobile.

Gouvernance des systèmes Windows et Linux. Politique des versions, gestion de l'obsolescence, images de référence.

Services d'infrastructure. DNS, DHCP, contrôleurs de domaine, NTP, administration de la PKI.

Bastion d'accès distant, dont Nginx Proxy Manager, supervision et gestion des correctifs serveurs.

## Administrateur systèmes et réseaux
<p class="article__sub">de février à décembre 2025</p>

Je rejoins Entis Mutuelles en février 2025 et j'administre les environnements Microsoft 365, Active Directory et Microsoft Entra ID, avec une attention particulière portée à la gouvernance des identités, la gestion des accès et l'automatisation des opérations récurrentes. Je déploie ensuite et administre les postes Windows et macOS via Microsoft Intune, dans une logique d'unification de la gestion des terminaux. La migration depuis Jamf vers Microsoft Intune a porté sur 95 Mac, avec le recours à Apple Business Manager.

## Industrialisation du parcours utilisateurs

J'ai repensé la gestion du cycle de vie des utilisateurs, jusqu'alors portée par plusieurs scripts PowerShell indépendants, autour d'une architecture Python centralisée. Elle repose sur un orchestrateur, des environnements virtuels dédiés, une gestion centralisée des configurations et une synchronisation avec les données RH. Cette plateforme, utilisée par l'équipe, couvre la création, la modification et la désactivation des comptes, l'attribution des licences Microsoft 365, le déploiement des signatures Letsignit et le suivi du matériel informatique.

## Déploiement continu

J'ai conçu et mis en production une chaîne de déploiement continue fondée sur Forgejo, Semaphore UI et Ansible, notamment pour les playbooks de durcissement Ubuntu. La gestion des correctifs serveurs s'appuie sur des playbooks de déploiement progressif.

## Supervision

La refonte de la supervision (Zabbix, Grafana, Uptime Kuma) est en cours. La plateforme cible est validée et la migration des éléments existants est engagée.

## Périmètre et contributions

J'interviens comme contributeur sur les sujets qui ne relèvent pas de mon périmètre de référent (réseau et pare-feu, sécurité opérationnelle, sauvegardes, virtualisation, pilotage contractuel des prestataires, conformité réglementaire et revues des accès).
