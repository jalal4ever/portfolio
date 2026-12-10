#!/usr/bin/env python3
"""Controle des technologies affichees sur le site.

Regle en vigueur :
* une technologie peut figurer sur une page d'experience ou de projet si elle a
  reellement ete utilisee dans ce poste ou ce projet, tel que decrit dans le
  contenu existant du site ;
* la liste d'interdits s'applique en permanence, partout ;
* aucun nouveau nom de technologie, de produit ou de chiffre ne peut etre
  introduit : tout nom absent du contenu d'origine et de la liste des
  autorisations est signale.

Le controle ne signale PAS les tags d'origine : seuls les tags absents du
contenu d'origine sont signales.

Fichiers de reference (a la racine du depot, hors themes) :
  scripts/technologies-origine.txt     vocabulaire present dans le contenu publie
  scripts/technologies-autorisees.txt  noms explicitement autorises par le brief
  scripts/technologies-interdites.txt  noms jamais affichables

Usage :
    python3 scripts/check-technologies.py [content layouts config.yaml public]

Sortie : 0 si tout est conforme, 1 sinon.
"""
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- reference
def read_list(name):
    path = BASE / "scripts" / name
    if not path.exists():
        return set()
    return {
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    }


ORIGINE = read_list("technologies-origine.txt")
AUTORISEES = read_list("technologies-autorisees.txt")
INTERDITS = read_list("technologies-interdites.txt")

# Dictionnaire des noms de technologies connus : sert a reperer un nom nouveau
# dans le texte, y compris en dehors des tags.
DICTIONNAIRE = [
    "Active Directory", "Ansible", "Apache Guacamole", "Apple Business Manager", "Arcserve",
    "Automatisation", "Azure Entra ID", "Batch", "ChromeOS", "Chromebook", "Cloud", "CSS",
    "Debian", "Docker", "Drupal", "Entra ID", "Exchange", "Exchange Online", "Forgejo",
    "Git", "GLPI", "Google Workspace", "GPO", "Grafana", "HTML", "Help desk", "Hébergement",
    "IAM", "IIS", "Identité", "Intune", "Iperius Backup", "Ivanti", "Ivanti Endpoint Manager",
    "Jamf", "JSON", "Letsignit", "Linux", "LogMeIn", "Mac", "macOS", "MBSDK", "MDT",
    "Master", "Matériel", "Microsoft 365", "Microsoft Azure", "Microsoft Entra ID", "MFA",
    "Nginx Proxy Manager", "NTP", "Packer", "PAM", "Passbolt", "PFSense", "PHP", "PKI",
    "PowerShell", "Powershell", "Purview", "Python", "RDS", "RGPD", "SCCM", "Semaphore UI",
    "ShareGate", "SharePoint", "SIEM", "Support IT", "Teams", "Telelogos",
    "Terraform", "Uptime Kuma", "VAE", "Vagrant", "Vcenter", "Veeam", "VMware", "VMWare",
    "WALLIX", "Windows", "Windows Server", "WordPress", "Zabbix", "Kubernetes", "Loki",
    "accès conditionnel", "ESX",
]

TAG_RE = re.compile(r'^tags:\s*\[(.*?)\]', re.M)
TAG_ITEM_RE = re.compile(r'"([^"]+)"')


def iter_targets(args):
    if args:
        for a in args:
            p = Path(a)
            if p.is_dir():
                for f in sorted(p.rglob("*")):
                    if f.is_file() and f.suffix in (".md", ".html", ".yaml", ".yml", ".txt", ".json"):
                        yield f
            elif p.is_file():
                yield p
    else:
        for pat in ("content/**/*.md", "layouts/**/*.html", "config.yaml"):
            yield from sorted(BASE.glob(pat))


def main() -> int:
    args = sys.argv[1:]
    origine = ORIGINE | AUTORISEES
    # comparaison insensible a la casse (macOS / macos, System / Systeme)
    origine_cf = {n.lower() for n in origine}
    erreurs = 0
    interdits_vus = set()
    nouveaux = set()
    nouveaux_tags = set()

    for path in iter_targets(args):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        try:
            rel = path.relative_to(BASE)
        except ValueError:
            rel = path

        for name in INTERDITS:
            for m in re.finditer(r"(?<![A-Za-z0-9])" + re.escape(name) + r"(?![A-Za-z0-9])", text, re.I):
                interdits_vus.add((str(rel), name))

        for name in DICTIONNAIRE:
            if name.lower() in origine_cf:
                continue
            if re.search(r"(?<![A-Za-z0-9])" + re.escape(name) + r"(?![A-Za-z0-9])", text, re.I):
                nouveaux.add((str(rel), name))

        for line in text.splitlines():
            m = TAG_RE.match(line)
            if not m:
                continue
            for tag in TAG_ITEM_RE.findall(m.group(1)):
                if tag.lower() not in origine_cf:
                    nouveaux_tags.add((str(rel), tag))

    for rel, name in sorted(interdits_vus):
        print("ECHEC - technologie interdite affichee : %s (%s)" % (name, rel))
        erreurs += 1
    for rel, name in sorted(nouveaux):
        print("ECHEC - nom absent du contenu d'origine et non autorise : %s (%s)" % (name, rel))
        erreurs += 1
    for rel, tag in sorted(nouveaux_tags):
        print("ECHEC - nouveau tag absent du contenu d'origine : %s (%s)" % (tag, rel))
        erreurs += 1

    if erreurs:
        print("%d anomalie(s)." % erreurs)
        return 1
    print("OK - technologies conformes (%d interdits surveilles, %d noms de reference)." % (len(INTERDITS), len(origine)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
