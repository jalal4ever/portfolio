#!/usr/bin/env python3
"""Controle de coherence entre la CSP et les scripts en ligne.

Usage :
    hugo --gc --minify            # ou : hugo --gc --minify --baseURL "$DEPLOY_PRIME_URL"
    python3 scripts/check-csp.py public netlify-headers

Le controle est execute par Netlify a chaque build : une modification d'un
script en ligne sans mise a jour de la CSP fait echouer le deploiement au
lieu de casser le site silencieusement.

Les en-tetes sont scopes par contexte de deploiement (production, apercu) et
vivent dans netlify-headers/_headers-<contexte>. Chaque CSP de ces fichiers
est controlee : le build echoue si l'un des deux contextes n'est plus
coherent.

Details :
* Les blocs <script type="application/ld+json"> sont des donnees, pas du code :
  ils ne sont pas soumis a script-src.
* Les blocs <style> places dans un <noscript> sont inertes quand JavaScript
  est actif : le navigateur ne les applique pas et ne signale aucune violation.
* Netlify injecte un attribut style="position:fixed" (widget d'identite) sur les
  apercus de deploiement uniquement : il est autorise par 'unsafe-hashes' et par
  le hachage de la valeur. La production ne recoit pas ce widget et ne contient
  aucun attribut style : 'unsafe-hashes' y serait inutile et y ouvrirait une
  fenetre pour les styles en ligne. Les deux contextes sont donc controles
  separement.
"""
import base64
import hashlib
import re
import sys
from pathlib import Path

SCRIPT_RE = re.compile(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", re.S)
STYLE_RE = re.compile(r"<style[^>]*>(.*?)</style>", re.S)
NOSCRIPT_RE = re.compile(r"<noscript[^>]*>.*?</noscript>", re.S)
CSP_RE = re.compile(r'Content-Security-Policy:\s*(.+)')
DIRECTIVE_RE = re.compile(r"([a-z-]+)\s+([^;]+)")
STYLE_ATTR_RE = re.compile(r'\sstyle\s*=\s*"[^"]*"')
NETLIFY_STYLE_ATTRIBUTE = "position:fixed"


def digest(body: str) -> str:
    return base64.b64encode(hashlib.sha256(body.encode()).digest()).decode()


def inline_hashes(build_dir: Path, pattern: re.Pattern) -> set[str]:
    found: set[str] = set()
    for page in build_dir.rglob("*.html"):
        html = page.read_text(encoding="utf-8", errors="replace")
        # Les <noscript> sont neutralises : leur contenu n'est pas applique
        # quand JavaScript est actif, et ne declenche aucune violation CSP.
        html = NOSCRIPT_RE.sub("", html)
        for match in pattern.finditer(html):
            tag = match.group(0).split(">", 1)[0]
            if "ld+json" in tag:
                continue
            found.add(digest(match.group(1)))
    return found


def inline_style_attributes(build_dir: Path) -> set[str]:
    """Attributs style en ligne du HTML genere (hors noscript)."""
    found: set[str] = set()
    for page in build_dir.rglob("*.html"):
        html = page.read_text(encoding="utf-8", errors="replace")
        html = NOSCRIPT_RE.sub("", html)
        for match in STYLE_ATTR_RE.finditer(html):
            found.add(match.group(0))
    return found


def csp_directives(csp: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for name, value in DIRECTIVE_RE.findall(csp):
        out[name.strip()] = value.strip()
    return out


def listed_hashes(value: str) -> set[str]:
    return set(re.findall(r"'sha256-([^']+)'", value))


def csp_of(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        match = CSP_RE.match(line.strip())
        if match:
            return match.group(1).strip()
    return ""


def controler(contexte: str, csp: str, scripts: set[str], styles: set[str],
               styles_inline: set[str]) -> bool:
    directives = csp_directives(csp)
    script_allowed = listed_hashes(directives.get("script-src", ""))
    style_allowed = listed_hashes(directives.get("style-src", ""))
    style_src = directives.get("style-src", "")

    missing_scripts = sorted(scripts - script_allowed)
    stale_scripts = sorted(script_allowed - scripts)
    missing_styles = sorted(styles - style_allowed)

    ok = True
    if missing_scripts:
        ok = False
        print("ECHEC [%s] - scripts en ligne non autorises par la CSP :" % contexte)
        for h in missing_scripts:
            print("   a ajouter dans script-src : sha256-" + h)
    if stale_scripts:
        ok = False
        print("ECHEC [%s] - hachages de script-src qui ne correspondent plus :" % contexte)
        for h in stale_scripts:
            print("   a retirer de script-src : sha256-" + h)
    if missing_styles:
        ok = False
        print("ECHEC [%s] - blocs <style> en ligne non autorises par la CSP :" % contexte)
        for h in missing_styles:
            print("   a ajouter dans style-src : sha256-" + h)

    netlify_hash = digest(NETLIFY_STYLE_ATTRIBUTE)
    if contexte == "apercu":
        # Apercu : le widget d identite de Netlify injecte un attribut style,
        # il doit rester autorise explicitement, sinon chaque page signale une
        # violation CSP en console.
        if "unsafe-hashes" not in style_src or netlify_hash not in style_allowed:
            ok = False
            print(
                "ECHEC [%s] - l'attribut style injecte par Netlify (position:fixed) n'est "
                "plus couvert : ajouter 'unsafe-hashes' et sha256-%s dans style-src"
                % (contexte, netlify_hash)
            )
    else:
        # Production : pas de widget Netlify et aucun attribut style dans le HTML.
        # 'unsafe-hashes' y ouvrirait une fenetre inutile pour les styles en ligne.
        if "unsafe-hashes" in style_src:
            ok = False
            print(
                "ECHEC [%s] - 'unsafe-hashes' est autorise dans style-src alors que la "
                "production ne contient aucun attribut style : le retirer, sauf si le "
                "widget d identite de Netlify est active sur ce site." % contexte
            )
        if netlify_hash in style_allowed:
            ok = False
            print(
                "ECHEC [%s] - le hachage sha256-%s ne correspond a aucun style inline "
                "en production : le retirer de style-src." % (contexte, netlify_hash)
            )
        if styles_inline:
            ok = False
            print(
                "ECHEC [%s] - %d attribut(s) style en ligne dans le HTML genere : "
                "ils seraient bloques par style-src sans 'unsafe-hashes'."
                % (contexte, len(styles_inline))
            )

    if ok:
        print(
            "OK [%s] - CSP coherente : %d script(s) en ligne autorise(s), %d bloc(s) "
            "de style, %d hachage(s) de script liste(s)."
            % (contexte, len(scripts), len(styles), len(script_allowed))
        )
    return ok


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 1
    build_dir, headers_dir = Path(sys.argv[1]), Path(sys.argv[2])
    if not build_dir.is_dir():
        print("Dossier de build introuvable : %s" % build_dir)
        return 1
    if not headers_dir.is_dir():
        print("Dossier d'en-tetes introuvable : %s" % headers_dir)
        return 1

    fichiers = sorted(headers_dir.glob("_headers-*"))
    if not fichiers:
        print("Aucun fichier _headers-* dans %s" % headers_dir)
        return 1

    scripts = inline_hashes(build_dir, SCRIPT_RE)
    styles = inline_hashes(build_dir, STYLE_RE)
    styles_inline = inline_style_attributes(build_dir)

    ok = True
    for path in fichiers:
        csp = csp_of(path)
        if not csp:
            print("ECHEC [%s] - aucune directive Content-Security-Policy trouvee." % path.name)
            ok = False
            continue
        ok = controler(path.name.replace("_headers-", ""), csp, scripts, styles,
                       styles_inline) and ok
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
