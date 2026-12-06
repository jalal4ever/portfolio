#!/usr/bin/env python3
"""Controle de coherence entre la CSP de netlify.toml et les scripts en ligne.

Usage :
    hugo --gc --minify            # ou : hugo --gc --minify --baseURL "$DEPLOY_PRIME_URL"
    python3 scripts/check-csp.py public netlify.toml

Sortie :
    0  la CSP couvre exactement les scripts et styles en ligne du build
    1  un script en ligne n'est pas autorise (le navigateur le bloquerait) ou
       un hachage de la CSP ne correspond plus a rien (derive)

Ce controle est execute par Netlify a chaque build : une modification d'un
script en ligne sans mise a jour de la CSP fait echouer le deploiement au lieu
de casser le site silencieusement.

Details :
* Les blocs <script type="application/ld+json"> sont des donnees, pas du code :
  ils ne sont pas soumis a script-src.
* Les blocs <style> places dans un <noscript> sont inertes quand JavaScript est
  actif : le navigateur ne les applique pas et ne signale aucune violation.
* Netlify injecte un attribut style="position:fixed" (widget d'identite) :
  il est autorise par 'unsafe-hashes' et par le hachage de la valeur.
"""
import base64
import hashlib
import re
import sys
from pathlib import Path

SCRIPT_RE = re.compile(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", re.S)
STYLE_RE = re.compile(r"<style[^>]*>(.*?)</style>", re.S)
NOSCRIPT_RE = re.compile(r"<noscript[^>]*>.*?</noscript>", re.S)
CSP_RE = re.compile(r'Content-Security-Policy\s*=\s*"([^"]*)"')
DIRECTIVE_RE = re.compile(r"([a-z-]+)\s+([^;]+)")
NETLIFY_STYLE_ATTRIBUTE = "position:fixed"


def digest(body: str) -> str:
    return base64.b64encode(hashlib.sha256(body.encode()).digest()).decode()


def inline_hashes(build_dir: Path, pattern: re.Pattern) -> set[str]:
    found: set[str] = set()
    for page in build_dir.rglob("*.html"):
        html = page.read_text(encoding="utf-8", errors="replace")
        # Les <noscript> sont neutralises : leur contenu n'est pas applique
        # quand JavaScript est actif, et n declenche aucune violation CSP.
        html = NOSCRIPT_RE.sub("", html)
        for match in pattern.finditer(html):
            tag = match.group(0).split(">", 1)[0]
            if "ld+json" in tag:
                continue
            found.add(digest(match.group(1)))
    return found


def csp_directives(csp: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for name, value in DIRECTIVE_RE.findall(csp):
        out[name.strip()] = value.strip()
    return out


def listed_hashes(value: str) -> set[str]:
    return set(re.findall(r"'sha256-([^']+)'", value))


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 1
    build_dir, toml_path = Path(sys.argv[1]), Path(sys.argv[2])
    if not build_dir.is_dir():
        print(f"Dossier de build introuvable : {build_dir}")
        return 1

    toml = toml_path.read_text(encoding="utf-8")
    match = CSP_RE.search(toml)
    if not match:
        print("Aucune directive Content-Security-Policy trouvee dans " + str(toml_path))
        return 1

    directives = csp_directives(match.group(1))
    script_allowed = listed_hashes(directives.get("script-src", ""))
    style_allowed = listed_hashes(directives.get("style-src", ""))
    style_src = directives.get("style-src", "")

    scripts = inline_hashes(build_dir, SCRIPT_RE)
    styles = inline_hashes(build_dir, STYLE_RE)

    missing_scripts = sorted(scripts - script_allowed)
    stale_scripts = sorted(script_allowed - scripts)
    missing_styles = sorted(styles - style_allowed)

    ok = True
    if missing_scripts:
        ok = False
        print("ECHEC - scripts en ligne non autorises par la CSP (ils seraient bloques) :")
        for h in missing_scripts:
            print("   a ajouter dans script-src : sha256-" + h)
    if stale_scripts:
        ok = False
        print("ECHEC - hachages de script-src qui ne correspondent plus a un script en ligne :")
        for h in stale_scripts:
            print("   a retirer de script-src : sha256-" + h)
    if missing_styles:
        ok = False
        print("ECHEC - blocs <style> en ligne non autorises par la CSP :")
        for h in missing_styles:
            print("   a ajouter dans style-src : sha256-" + h)

    # Attribut style injecte par Netlify (widget d'identite) : autorise par
    # 'unsafe-hashes' et par le hachage de la valeur de l'attribut.
    netlify_hash = digest(NETLIFY_STYLE_ATTRIBUTE)
    if "unsafe-hashes" not in style_src or netlify_hash not in style_allowed:
        ok = False
        print(
            "ECHEC - l'attribut style injecte par Netlify (position:fixed) n'est plus "
            "couvert : ajouter 'unsafe-hashes' et sha256-" + netlify_hash + " dans style-src"
        )

    if ok:
        print(
            "OK - CSP coherente : %d script(s) en ligne autorise(s), %d bloc(s) de style, "
            "%d hachage(s) de script liste(s)." % (len(scripts), len(styles), len(script_allowed))
        )
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
