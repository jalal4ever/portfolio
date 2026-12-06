#!/usr/bin/env python3
"""Garde-fou de build : aucun marqueur editorial dans le HTML publie.

Usage :
    python3 scripts/check-placeholders.py public

Le controle ne bloque que la production (CONTEXT=production). Sur un apercu de
deploiement Netlify (CONTEXT=deploy-preview ou deploy-branch), le script
n'echoue pas : l'apercu sert a la relecture visuelle, y compris des pages
encore en cours de redaction.

Sortie :
    0  aucun marqueur dans le site genere
    1  un marqueur est present (le build de production est bloque)

Marqueurs detectes :
    [À COMPLÉTER      (information manquante)
    [INTITULÉ RETENU   (intitulé de poste non confirmé)
    [NOM À CONFIRMER   (nom de certification non confirmé)

Le controle porte sur l'ensemble du site genere : pages HTML (y compris le
balisage <title> et og:title), flux RSS, sitemap et index de recherche.
Un marqueur dans un de ces fichiers reste visible du public, quel que soit
l'emplacement ou il se trouve : il est donc traite comme une erreur de build.

Exemple de sortie en cas d'echec :
    ECHEC - 2 marqueur(s) editorial(aux) dans le site genere :
       - /experience/sully/index.html : <title> : [INTITULE RETENU ...
"""
import os
import re
import sys
from pathlib import Path

MARKERS = ("[À COMPLÉTER", "[INTITULÉ RETENU", "[NOM À CONFIRMER")
PRODUCTION = "production"

TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)
OG_TITLE_RE = re.compile(r"<meta[^>]+property=[^>]*og:title[^>]*>", re.I)
LDJSON_RE = re.compile(
    r"<script[^>]*type=[^>]*application/ld\+json[^>]*>(.*?)</script>", re.S | re.I
)
TEXT_SUFFIXES = (".html", ".xml", ".json")


def locations(text: str) -> list:
    """Emplacements du marqueur dans une page : titre, og:title, JSON-LD, corps."""
    out = []
    for match in TITLE_RE.finditer(text):
        if any(m in match.group(1) for m in MARKERS):
            out.append("<title>")
    for match in OG_TITLE_RE.finditer(text):
        if any(m in match.group(0) for m in MARKERS):
            out.append("og:title")
    for match in LDJSON_RE.finditer(text):
        if any(m in match.group(1) for m in MARKERS):
            out.append("JSON-LD")
    if not out:
        out.append("corps de page")
    return out


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    build_dir = Path(sys.argv[1])
    if not build_dir.is_dir():
        print(f"Dossier de build introuvable : {build_dir}")
        return 1

    context = os.environ.get("CONTEXT", PRODUCTION)
    if context != PRODUCTION:
        print(
            f"OK - CONTEXT={context} : controle des marqueurs non bloquant "
            "(il ne bloque que la production)."
        )
        return 0

    findings = []
    for path in sorted(build_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for marker in MARKERS:
            if marker in text:
                rel = path.relative_to(build_dir).as_posix()
                places = locations(text) if path.suffix.lower() == ".html" else ["fichier"]
                findings.append((rel, marker, places))

    if findings:
        print("ECHEC - marqueur(s) editorial(aux) dans le site genere :")
        for rel, marker, places in findings:
            print(f"   - {rel} : {marker} ({', '.join(sorted(set(places)))})")
        print(
            "Corriger le contenu (ou repasser la page en brouillon) avant "
            "de deployer en production."
        )
        return 1

    print(
        "OK - aucun marqueur editorial dans le site genere "
        f"({len(MARKERS)} marqueur(s) surveille(s))."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
