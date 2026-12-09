#!/usr/bin/env python3
"""Regenere la directive Content-Security-Policy (mode hash) des en-tetes.

Usage :
    hugo --gc --minify -d public
    python3 scripts/generate-csp.py public netlify-headers

Le controle automatique scripts/check-csp.py est execute par Netlify a chaque
build : si la CSP et les scripts en ligne divergent, le deploiement echoue.

Les en-tetes sont scopes par contexte de deploiement : chaque fichier
netlify-headers/_headers-<contexte> porte sa propre CSP. Le generateur met a
jour la liste des hachages dans chaque fichier sans toucher aux autres
directives : une directive propre a un contexte (par exemple frame-src, utile
sur les apercus de deploiement) est conservee telle quelle.

Details :
* Les scripts inline utilises par le theme PaperMod (bascule de theme, menu,
  retour en haut, copie de code) sont constants d'une page a l'autre : leurs
  hachages restent valides tant que le contenu ne change pas. Les blocs
  JSON-LD dependent du contenu : ils ne sont pas concernes par script-src
  (les navigateurs n'appliquent pas la CSP aux blocs de donnees non
  executables).
* Les blocs <style> situes dans un <noscript> sont inertes quand JavaScript
  est actif : ils ne sont pas hashes.
* Netlify injecte un attribut style="position:fixed" (widget d'identite) : il
  est autorise par 'unsafe-hashes' et par le hachage de la valeur.
"""
import base64
import hashlib
import re
import sys
from pathlib import Path

SCRIPT_RE = re.compile(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", re.S)
STYLE_RE = re.compile(r"<style[^>]*>(.*?)</style>", re.S)
NOSCRIPT_RE = re.compile(r"<noscript[^>]*>.*?</noscript>", re.S)
NETLIFY_STYLE_ATTRIBUTE = "position:fixed"


def digest(body: str) -> str:
    return base64.b64encode(hashlib.sha256(body.encode()).digest()).decode()


def hashes(build_dir: Path, pattern: re.Pattern) -> list[str]:
    """Hachages SHA-256 encodes en base64, seul format accepte par la CSP."""
    found: set[str] = set()
    for page in build_dir.rglob("*.html"):
        html = page.read_text(encoding="utf-8", errors="replace")
        html = NOSCRIPT_RE.sub("", html)
        for match in pattern.finditer(html):
            tag = match.group(0).split(">", 1)[0]
            if "ld+json" in tag:
                continue
            found.add(digest(match.group(1)))
    return sorted(found)


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 1
    build_dir, headers_dir = Path(sys.argv[1]), Path(sys.argv[2])
    if not build_dir.is_dir():
        print("Dossier de build introuvable : %s" % build_dir)
        return 1

    scripts = hashes(build_dir, SCRIPT_RE)
    styles = hashes(build_dir, STYLE_RE)
    netlify_style = digest(NETLIFY_STYLE_ATTRIBUTE)

    script_src = " ".join("'sha256-%s'" % h for h in scripts)
    # 'unsafe-hashes' autorise l'attribut style injecte par Netlify, dont la
    # valeur est couverte par le hachage ajoute en fin de liste.
    style_parts = ["'unsafe-hashes'"]
    style_parts += ["'sha256-%s'" % h for h in styles]
    style_parts.append("'sha256-%s'" % netlify_style)
    style_src = " ".join(style_parts)

    for path in sorted(headers_dir.glob("_headers-*")):
        lignes = path.read_text(encoding="utf-8").splitlines()
        nouvelle = []
        for ligne in lignes:
            if ligne.strip().startswith("Content-Security-Policy:"):
                # Les directives propres au contexte sont conservees : seule
                # la liste des hachages est regeneree.
                csp = ligne.split("Content-Security-Policy:", 1)[1].strip()
                # L'ordre des directives et les directives sans valeur
                # (upgrade-insecure-requests) sont conserves tels quels.
                directives = []
                for partie in csp.split(";"):
                    partie = partie.strip()
                    if not partie:
                        continue
                    nom = partie.split()[0]
                    if nom == "script-src":
                        partie = "script-src 'self' %s" % script_src
                    elif nom == "style-src":
                        partie = "style-src 'self' %s" % style_src
                    directives.append(partie)
                indent = "  "
                nouvelle.append(indent + "Content-Security-Policy: " + "; ".join(directives))
            else:
                nouvelle.append(ligne)
        path.write_text("\n".join(nouvelle) + "\n", encoding="utf-8")
        print("CSP regeneree : %s" % path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
