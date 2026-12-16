#!/usr/bin/env python3
"""Controle responsive systematique du site genere.

Outil de developpement : il n'est PAS execute par le build Netlify et ne
modifie rien. Il sert a verifier, page par page, que la mise en page tient
sur toutes les largeurs et dans les deux themes.

Pour chaque page publiee, l'outil controle :
* les largeurs 320, 360, 390, 414, 768, 1024, 1280, 1440 et 1920 px, plus le
  mode paysage mobile (844 x 390), en theme clair et en theme sombre ;
* un zoom a 200 % a 1280 px (equivalent a 640 px de largeur utile) ;
* l'absence de debordement horizontal ;
* l'absence de texte coupe ou masque ;
* l'absence de chevauchement entre elements visibles ;
* des cibles tactiles d'au moins 44 px en pointeur grossier ;
* un corps de texte d'au moins 16 px ;
* des images non deformees (ratio affiche = ratio reel) ;
* un menu mobile qui s'ouvre et se ferme sans chevauchement ;
* la **continuité du rail** de la frise : le filet relie chaque point au suivant ;
* l'absence de **filet dans les points** de la frise (marge de 4 px) ;
* la **colonne de lecture** des fiches : chaque bloc de texte a les memes
  bords gauche et droit que la couverture, ou que la colonne elle-meme sur
  les fiches d'experience, qui n'ont pas de couverture ;
* l'etat de la **console d'accueil** : commande, deux lignes, separateurs,
  absence de lien, absence de doublon avec le reste de la page, alignement
  des libelles sur la premiere ligne de leur valeur et retrait suspendu.

Sortie : un rapport Markdown (une section par page), un rapport JSON et une
planche de captures par page (toutes les largeurs cote a cote).

Usage :
    python3 scripts/check-responsive.py [RACINE_BUILD] [options]

Options :
    --port PORT      port du serveur local (defaut : 8996)
    --out DOSSIER    dossier du rapport (defaut : rapport-responsive)
    --prefix PREFIX  n'analyser que les pages dont le chemin commence par PREFIX
    --limit N        limiter le nombre de pages analysees (0 = toutes)
    --no-shots       ne pas produire les planches de captures
    --quick          largeurs reduites (320, 390, 768, 1280), pour un passage rapide
    --largeur W      n analyser que la largeur W (option repetable)
"""
from __future__ import annotations

import argparse
import functools
import http.server
import json
import os
import socketserver
import sys
import threading
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:  # pragma: no cover
    print("Playwright est requis : pip install playwright && playwright install chromium")
    sys.exit(2)

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    Image = None

BASE = Path(__file__).resolve().parent.parent

LARGEURS = [320, 360, 390, 414, 768, 1024, 1280, 1440, 1920]
LARGEURS_QUICK = [320, 390, 768, 1280]
PAYSAGE = (844, 390)
THEMES = ("light", "dark")
CHROME = "/usr/local/bin/google-chrome"

# --- Detection des anomalies dans la page -----------------------------------
JS_CONTROLES = r"""
() => {
  const anomalies = [];
  const chemin = el => {
    let s = el.tagName.toLowerCase();
    if (el.id) return s + '#' + el.id;
    if (el.className && typeof el.className === 'string') {
      s += '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.');
    }
    return s;
  };
  const visible = el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || cs.opacity === '0') return false;
    // Un contenu cache par un ancetre n'est pas visible : details ferme,
    // content-visibility, attribut hidden.
    let p = el.parentElement;
    while (p && p !== document.documentElement) {
      const pcs = getComputedStyle(p);
      if (pcs.display === 'none' || pcs.visibility === 'hidden') return false;
      if (pcs.contentVisibility && pcs.contentVisibility === 'hidden') return false;
      if (p.tagName === 'DETAILS' && !p.open) return false;
      if (p.hasAttribute('hidden')) return false;
      p = p.parentElement;
    }
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  };
  const rect = el => el.getBoundingClientRect();
  const texte = el => (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60);

  // 1. Debordement horizontal
  // La largeur de reference est celle de la zone de mise en page, pas
  // celle de la fenetre. Sous emulation mobile (largeurs inferieures a
  // 415 px), window.innerWidth vaut la largeur de la fenetre simulee
  // (375 px) alors que la zone de mise en page fait 320 px : comparer a
  // innerWidth masquait un debordement reel de 55 px a 320 px.
  const largeurRef = Math.min(document.documentElement.clientWidth, window.innerWidth);
  const debordement = document.documentElement.scrollWidth - largeurRef;
  if (debordement > 1) {
    let pire = null;
    document.querySelectorAll('body *').forEach(el => {
      if (!visible(el)) return;
      const r = rect(el);
      if (r.right > largeurRef + 1 || r.left < -1) {
        const deb = r.right - largeurRef;
        if (!pire || deb > pire.deb) pire = {deb: deb, el: el};
      }
    });
    anomalies.push({
      type: 'debordement-horizontal',
      detail: 'la page deborde de ' + Math.round(debordement) + ' px',
      element: pire ? chemin(pire.el) : null,
      texte: pire ? texte(pire.el) : null
    });
  }

  // 2. Texte coupe ou masque
  document.querySelectorAll('body *').forEach(el => {
    if (!visible(el)) return;
    const cs = getComputedStyle(el);
    const coupe = ['hidden', 'clip'].includes(cs.overflowX) || ['hidden', 'clip'].includes(cs.overflowY);
    if (!coupe) return;
    // Texte volontairement masque (technique du libelle invisible).
    if (cs.clipPath && cs.clipPath !== 'none') return;
    if (el.clientWidth <= 2 || el.clientHeight <= 2) return;
    const direct = Array.from(el.childNodes).some(n => n.nodeType === 3 && n.textContent.trim().length);
    if (!direct) return;
    if (el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1) {
      anomalies.push({
        type: 'texte-coupe',
        detail: 'contenu tronque (' + el.scrollWidth + 'x' + el.scrollHeight + ' dans ' + el.clientWidth + 'x' + el.clientHeight + ')',
        element: chemin(el),
        texte: texte(el)
      });
    }
  });

  // 3. Elements visibles qui se chevauchent (freres directs)
  const positionnement = el => getComputedStyle(el).position;
  const groupes = new Map();
  document.querySelectorAll('body *').forEach(el => {
    if (!visible(el)) return;
    const cs = getComputedStyle(el);
    if (cs.position === 'absolute' || cs.position === 'fixed') return;
    const r = rect(el);
    if (r.width < 4 || r.height < 4) return;
    const p = el.parentElement;
    if (!p) return;
    if (!groupes.has(p)) groupes.set(p, []);
    groupes.get(p).push(el);
  });
  groupes.forEach(liste => {
    for (let i = 0; i < liste.length; i++) {
      for (let j = i + 1; j < liste.length; j++) {
        const a = rect(liste[i]), b = rect(liste[j]);
        const l = Math.max(a.left, b.left), r = Math.min(a.right, b.right);
        const h = Math.max(a.top, b.top), bt = Math.min(a.bottom, b.bottom);
        if (r <= l || bt <= h) continue;
        const inter = (r - l) * (bt - h);
        const petit = Math.min(a.width * a.height, b.width * b.height);
        if (petit > 0 && inter / petit > 0.3) {
          anomalies.push({
            type: 'chevauchement',
            detail: 'recouvrement de ' + Math.round(100 * inter / petit) + ' % entre deux elements visibles',
            element: chemin(liste[i]) + ' et ' + chemin(liste[j]),
            texte: texte(liste[i]) + ' / ' + texte(liste[j])
          });
        }
      }
    }
  });

  // 4. Corps de texte d'au moins 16 px
  const SELECTEURS_TEXTE = 'p, li, .entry-content, .article__desc, .journal__ctx, .post-description, .card__desc, .hero__text, .contact__text, .article__content, .section__more, .certs__name';
  document.querySelectorAll(SELECTEURS_TEXTE).forEach(el => {
    if (!visible(el)) return;
    if (el.closest('.console__body') || el.closest('.section__eyebrow')) return;
    const direct = Array.from(el.childNodes).some(n => n.nodeType === 3 && n.textContent.trim().length);
    if (!direct) return;
    const cs = getComputedStyle(el);
    // Les dates, la console et les etiquettes sont en police mono : ce sont
    // des etiquettes, pas du corps de texte.
    if (cs.fontFamily && cs.fontFamily.includes('Plex Mono')) return;
    const taille = parseFloat(cs.fontSize);
    if (taille < 16) {
      anomalies.push({
        type: 'texte-trop-petit',
        detail: 'corps de texte a ' + taille + ' px (minimum 16 px)',
        element: chemin(el),
        texte: texte(el)
      });
    }
  });

  // 5. Images deformees (les recadrages object-fit sont volontaires)
  document.querySelectorAll('img').forEach(el => {
    if (!visible(el)) return;
    if (!el.naturalWidth) return;
    const cs = getComputedStyle(el);
    if (cs.objectFit && cs.objectFit !== 'fill') return;
    const r = rect(el);
    if (r.height < 1 || r.width < 1) {
      anomalies.push({type: 'image-deformee', detail: 'image aplatie', element: chemin(el), texte: el.getAttribute('alt') || ''});
      return;
    }
    const ratioAffiche = r.width / r.height;
    const ratioReel = el.naturalWidth / el.naturalHeight;
    if (Math.abs(ratioAffiche - ratioReel) / ratioReel > 0.03) {
      anomalies.push({
        type: 'image-deformee',
        detail: 'ratio affiche ' + ratioAffiche.toFixed(3) + ' contre ratio reel ' + ratioReel.toFixed(3),
        element: chemin(el),
        texte: el.getAttribute('alt') || ''
      });
    }
  });

  // 6. Cibles tactiles d'au moins 44 px (pointeur grossier)
  if (window.matchMedia('(pointer: coarse)').matches) {
    document.querySelectorAll('a, button, summary, input, select, textarea, [role="button"]').forEach(el => {
      if (!visible(el)) return;
      const cs = getComputedStyle(el);
      if (cs.display === 'inline' && el.closest('p, li')) return;  // lien en ligne dans un texte
      const r = rect(el);
      let h = Math.min(r.width, r.height);
      // Une zone tactile peut etre portee par une pseudo-boite.
      const apres = getComputedStyle(el, '::after');
      if (apres && apres.position === 'absolute' && apres.content !== 'none') {
        const pr = el.getBoundingClientRect();
        const ins = apres.inset || '';
        const haut = parseFloat(apres.top);
        const bas = parseFloat(apres.bottom);
        if (!isNaN(haut) && !isNaN(bas)) {
          const pseudo = {top: pr.top - Math.abs(haut), bottom: pr.bottom + Math.abs(bas)};
          h = Math.min(r.width, pseudo.bottom - pseudo.top);
        }
      }
      if (h < 44) {
        anomalies.push({
          type: 'cible-tactile',
          detail: 'cible de ' + Math.round(h) + ' px (minimum 44 px)',
          element: chemin(el),
          texte: texte(el)
        });
      }
    });
  }

  // 7. Rail de la frise : le filet est trace en segments, un par intervalle.
  //    Chaque segment part du bord bas d'un point et s'arrete au bord haut
  //    du point suivant, a 4 px de chaque cote.
  // 8. Aucun pixel du rail ne doit se trouver dans un point ni sur son contour.
  document.querySelectorAll('.journal').forEach((journal) => {
    const items = Array.from(journal.querySelectorAll('.journal__item'));
    const points = [];
    const segments = [];
    items.forEach((it, i) => {
      const rail = it.querySelector('.journal__rail');
      const dot = it.querySelector('.journal__dot');
      if (!rail || !dot) return;
      const r = rail.getBoundingClientRect();
      const d = dot.getBoundingClientRect();
      // Sous un zoom navigateur, les coordonnees de getBoundingClientRect sont
      // mises a l echelle alors que les valeurs calculees ne le sont pas :
      // on ramene le tout dans la meme unite. Le point est mesure (diametre
      // entier) et non la colonne, dont la hauteur arrondie fausserait le
      // facteur. Ce facteur met aussi les marges (4 px) a l echelle du zoom.
      const echelle = (d.height > 0 && dot.offsetHeight > 0) ? d.height / dot.offsetHeight : 1;
      points.push({item: i, el: it, r: d, echelle: echelle});
      ['::before', '::after'].forEach((nom) => {
        const cs = getComputedStyle(rail, nom);
        if (!cs || cs.content === 'none' || cs.display === 'none') return;
        const haut = parseFloat(cs.top);
        const bas = parseFloat(cs.bottom);
        const gauche = parseFloat(cs.left);
        const largeur = parseFloat(cs.width);
        if (isNaN(haut) || isNaN(bas) || isNaN(gauche) || isNaN(largeur)) return;
        segments.push({
          item: i,
          el: it,
          haut: r.top + haut * echelle,
          bas: r.top + r.height - bas * echelle,
          gauche: r.left + gauche * echelle,
          droite: r.left + (gauche + largeur) * echelle
        });
      });
    });

    // 7. Continuite : entre deux points consecutifs, le rail forme une chaine
    //    continue, du bord bas du premier au bord haut du suivant.
    for (let i = 0; i + 1 < points.length; i++) {
      const a = points[i], b = points[i + 1];
      const haut = a.r.bottom, bas = b.r.top;
      // Seuls les segments qui couvrent l'intervalle entre les deux points
      // comptent : le filet du point suivant appartient a l intervalle suivant.
      const k = a.echelle;
      const bouts = segments.filter(s => s.item === i || s.item === i + 1)
        .filter(s => Math.max(s.haut, s.bas) > haut - 2 * k && Math.min(s.haut, s.bas) < bas + 2 * k)
        .filter(s => s.droite > a.r.left && s.gauche < a.r.right)
        .map(s => [Math.min(s.haut, s.bas), Math.max(s.haut, s.bas)])
        .sort((x, y) => x[0] - y[0]);
      const fusion = [];
      bouts.forEach((s) => {
        const dernier = fusion[fusion.length - 1];
        if (dernier && s[0] <= dernier[1] + 2) dernier[1] = Math.max(dernier[1], s[1]);
        else fusion.push([s[0], s[1]]);
      });
      if (!fusion.length) {
        anomalies.push({type: 'rail-interrompu', detail: 'aucun filet entre l\'entree ' + (i + 1) + ' et la suivante', element: chemin(a.el), texte: texte(a.el)});
        continue;
      }
      const depart = fusion[0][0], arrivee = fusion[fusion.length - 1][1];
      if (Math.abs(depart - (haut + 4 * k)) > 2 * k) {
        anomalies.push({type: 'rail-interrompu', detail: 'le filet part a ' + Math.round((depart - haut) / k) + ' px du bord bas du point (4 px attendus)', element: chemin(a.el), texte: texte(a.el)});
      }
      if (Math.abs(arrivee - (bas - 4 * k)) > 2 * k) {
        anomalies.push({type: 'rail-interrompu', detail: 'le filet s\'arrete a ' + Math.round((bas - arrivee) / k) + ' px du bord haut du point suivant (4 px attendus)', element: chemin(a.el), texte: texte(a.el)});
      }
      for (let k = 1; k < fusion.length; k++) {
        if (fusion[k][0] - fusion[k - 1][1] > 2) {
          anomalies.push({type: 'rail-interrompu', detail: 'le filet est interrompu sur ' + Math.round(fusion[k][0] - fusion[k - 1][1]) + ' px', element: chemin(a.el), texte: texte(a.el)});
        }
      }
    }

    // 8. Aucun pixel du rail dans un point, ni sur son contour.
    points.forEach((p) => {
      const marge = 4 * p.echelle;
      // 0,1 px de tolerance : la mise en page arrondit au dixieme de pixel.
      const jeu = 0.1 * p.echelle;
      segments.forEach((s) => {
        const hautSeg = Math.min(s.haut, s.bas), basSeg = Math.max(s.haut, s.bas);
        const verticale = hautSeg < p.r.bottom + marge - jeu && basSeg > p.r.top - marge + jeu;
        const horizontale = s.droite > p.r.left - marge && s.gauche < p.r.right + marge;
        if (verticale && horizontale) {
          anomalies.push({
            type: 'rail-dans-point',
            detail: 'le filet passe dans le point de l\'entree ' + (p.item + 1),
            element: chemin(p.el),
            texte: texte(p.el)
          });
        }
      });
    });
  });


  // 9. Console d'etat du poste : structure, doublons, alignement, retrait.
  const blocConsole = document.querySelector('.console');
  if (blocConsole) {
    const norm = s => (s || '').replace(/\s+/g, ' ').trim();
    const texteConsole = norm(blocConsole.textContent);

    // 9a. Commande, lignes, separateurs, absence de lien et de contact.
    const barre = blocConsole.querySelector('.console__bar');
    const commande = barre ? norm(barre.textContent) : '';
    if (commande !== '$ jalal --status') {
      anomalies.push({type: 'console-etat', detail: 'la commande affiche « ' + commande + ' » au lieu de « $ jalal --status »', element: '.console__bar', texte: commande});
    }
    const lignesConsole = Array.from(blocConsole.querySelectorAll('.console__row'));
    if (lignesConsole.length !== 2) {
      anomalies.push({type: 'console-etat', detail: 'la console compte ' + lignesConsole.length + ' lignes (2 attendues)', element: '.console', texte: ''});
    }
    const libelles = lignesConsole.map(l => norm((l.querySelector('.console__key') || {}).textContent));
    const attendus = ['référent', 'chantiers'];
    if (libelles.join('|') !== attendus.join('|')) {
      anomalies.push({type: 'console-etat', detail: 'libelles « ' + libelles.join(', ') + ' » au lieu de « ' + attendus.join(', ') + ' »', element: '.console', texte: ''});
    }
    if (texteConsole.indexOf('·') !== -1) {
      anomalies.push({type: 'console-etat', detail: 'un separateur « · » subsiste dans la console', element: '.console', texte: texteConsole});
    }
    if (blocConsole.querySelector('a')) {
      anomalies.push({type: 'console-etat', detail: 'la console contient un lien', element: '.console', texte: ''});
    }
    if (/@|linkedin|\bcv\b/i.test(texteConsole)) {
      anomalies.push({type: 'console-etat', detail: 'la console repete une coordonnee de contact', element: '.console', texte: texteConsole});
    }

    // 9b. Aucun texte de la console n'existe a l'identique ailleurs sur la page.
    const textsDehors = new Set();
    document.querySelectorAll('body *').forEach(el => {
      if (blocConsole.contains(el)) return;
      const direct = Array.from(el.childNodes).some(n => n.nodeType === 3 && n.textContent.trim().length);
      if (!direct) return;
      const t = norm(el.textContent);
      if (t) textsDehors.add(t);
    });
    Array.from(blocConsole.querySelectorAll('.console__cmd, .console__key, .console__val')).forEach(el => {
      const t = norm(el.textContent);
      if (!t) return;
      if (textsDehors.has(t)) {
        anomalies.push({type: 'console-doublon', detail: 'texte identique ailleurs sur la page : ' + t, element: chemin(el), texte: t});
      }
    });

    // 9c. Le libelle est aligne sur la premiere ligne de sa valeur.
    lignesConsole.forEach(l => {
      const dt = l.querySelector('.console__key');
      const dd = l.querySelector('.console__val');
      if (!dt || !dd) return;
      const rdt = rect(dt), rdd = rect(dd);
      if (rdt.right > rdd.left + 1) return;   // libelle empile au-dessus : rien a aligner
      const plage = document.createRange();
      plage.selectNodeContents(dt.firstChild || dt);
      const rectsDt = plage.getClientRects();
      plage.selectNodeContents(dd.firstChild || dd);
      const rectsDd = plage.getClientRects();
      if (!rectsDt.length || !rectsDd.length) return;
      const ecart = rectsDt[0].top - rectsDd[0].top;
      if (Math.abs(ecart) > 1) {
        anomalies.push({type: 'console-alignement', detail: 'le libelle est a ' + Math.round(ecart) + ' px de la premiere ligne de la valeur', element: chemin(dt), texte: norm(dt.textContent)});
      }
    });

    // 9d. Les valeurs longues reviennent a la ligne avec un retrait suspendu.
    lignesConsole.forEach(l => {
      const dt = l.querySelector('.console__key');
      const dd = l.querySelector('.console__val');
      if (!dd) return;
      // Sous 480 px le libelle est empile au-dessus de la valeur : il n'y a
      // alors pas de colonne a indenter.
      if (dt && rect(dt).right > rect(dd).left + 1) return;
      const plage = document.createRange();
      plage.selectNodeContents(dd.firstChild || dd);
      const rects = Array.from(plage.getClientRects()).filter(r => r.width > 1);
      if (rects.length < 2) return;
      const retrait = rects[1].left - rects[0].left;
      if (retrait < 1) {
        anomalies.push({type: 'console-retrait', detail: 'la suite de la valeur n est pas en retrait suspendu (' + Math.round(retrait) + ' px)', element: chemin(dd), texte: norm(dd.textContent)});
      }
    });
  }


  // 10. Colonne de lecture : chaque bloc de texte a exactement les memes
  //     bords gauche et droit que la couverture (tolerance 1 px). Les
  //     fiches d experience n'ont pas de couverture : elles sont verifiees
  //     contre la colonne de lecture elle-meme, qui porte la meme largeur.
  const article = document.querySelector('.article');
  if (article) {
    const couverture = article.querySelector('.entry-cover');
    const reference = couverture || article;
    const rc = rect(reference);
    const cibles = [
      '.article__title', '.article__org', '.article__desc', '.article__meta',
      '.article__content p', '.article__content h2', '.article__content h3',
      '.article__content ul', '.article__content ol', '.article__content blockquote',
      '.article__footer', '.article__footer .tags'
    ].join(', ');
    document.querySelectorAll(cibles).forEach(el => {
      if (!visible(el)) return;
      const r = rect(el);
      if (r.width < 4 || r.height < 4) return;
      const gauche = Math.abs(r.left - rc.left);
      const droite = Math.abs(r.right - rc.right);
      if (gauche > 1 || droite > 1) {
        anomalies.push({
          type: 'colonne-lecture',
          detail: 'bord gauche a ' + Math.round(gauche) + ' px et bord droit a ' + Math.round(droite) + ' px de ' + (couverture ? 'la couverture' : 'la colonne de lecture') + ' (tolerance 1 px)',
          element: chemin(el),
          texte: texte(el)
        });
      }
    });
  }

  return anomalies;
}
"""

# --- Verification de l'etat du menu mobile ----------------------------------
JS_MENU = r"""
() => {
  const anomalies = [];
  const visible = el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return false;
    let p = el.parentElement;
    while (p && p !== document.documentElement) {
      const pcs = getComputedStyle(p);
      if (pcs.display === 'none' || pcs.visibility === 'hidden') return false;
      if (pcs.contentVisibility && pcs.contentVisibility === 'hidden') return false;
      if (p.tagName === 'DETAILS' && !p.open) return false;
      p = p.parentElement;
    }
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  };
  const more = document.querySelector('.header__more');
  const panel = document.querySelector('.header__panel');
  if (!more || !panel) return anomalies;
  const etat = more.open ? 'ouvert' : 'ferme';
  const pr = panel.getBoundingClientRect();
  if (!visible(panel)) return anomalies;
  if (pr.left < -1 || pr.right > window.innerWidth + 1) {
    anomalies.push({type: 'menu-mobile', detail: 'panneau hors ecran (' + etat + ')', element: '.header__panel', texte: ''});
  }
  // Le panneau ne doit pas recouvrir le nom, le bouton de theme ou le bouton Menu.
  ['.header__brand', '#theme-toggle', '.header__summary'].forEach(sel => {
    const el = document.querySelector(sel);
    if (!el || !visible(el)) return;
    const a = el.getBoundingClientRect(), b = pr;
    const l = Math.max(a.left, b.left), r = Math.min(a.right, b.right);
    const h = Math.max(a.top, b.top), bt = Math.min(a.bottom, b.bottom);
    if (r > l && bt > h) {
      anomalies.push({type: 'menu-mobile', detail: 'le panneau recouvre ' + sel + ' (' + etat + ')', element: sel, texte: ''});
    }
  });
  // Les entrees du panneau ne doivent pas se chevaucher entre elles.
  const items = Array.from(panel.querySelectorAll('a')).filter(visible);
  for (let i = 0; i < items.length; i++) {
    for (let j = i + 1; j < items.length; j++) {
      const a = items[i].getBoundingClientRect(), b = items[j].getBoundingClientRect();
      const l = Math.max(a.left, b.left), r = Math.min(a.right, b.right);
      const h = Math.max(a.top, b.top), bt = Math.min(a.bottom, b.bottom);
      if (r > l && bt > h) {
        anomalies.push({type: 'menu-mobile', detail: 'entrees de menu superposees (' + etat + ')', element: chemin(items[i]) + ' et ' + chemin(items[j]), texte: ''});
      }
    }
  }
  const debordement = document.documentElement.scrollWidth - window.innerWidth;
  if (debordement > 1) {
    anomalies.push({type: 'menu-mobile', detail: 'debordement de ' + Math.round(debordement) + ' px avec le menu ' + etat, element: '.header__panel', texte: ''});
  }
  function chemin(el) {
    let s = el.tagName.toLowerCase();
    if (el.className && typeof el.className === 'string') s += '.' + el.className.trim().split(/\s+/)[0];
    return s;
  }
  return anomalies;
}
"""


def servir(racine: Path, port: int):
    """Serveur statique local, sans en-tetes de securite (hors contexte CSP).

    Les requetes sont traitees en parallele : le navigateur ouvre plusieurs
    connexions simultanees (polices, images), un serveur sequentiel
    bloquerait le balayage.
    """

    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(racine), **kwargs)

        def log_message(self, *args):  # silence
            pass

    class Serveur(http.server.ThreadingHTTPServer):
        daemon_threads = True
        allow_reuse_address = True
        # File d'attente large : le navigateur ouvre plusieurs connexions
        # simultanees, une file courte fait echouer des requetes (connexion
        # refusee) et pollue le rapport avec la page d'erreur du navigateur.
        request_queue_size = 128

        def handle_error(self, request, client_address):
            # Les requets annules par le navigateur (fermeture de contexte)
            # ne doivent pas polluer la sortie de l'outil.
            pass

    httpd = Serveur(("127.0.0.1", port), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def pages_publiees(racine: Path) -> list[str]:
    """Liste des pages publiees (chemins URL des fichiers index.html)."""
    pages = []
    for index in racine.rglob("index.html"):
        rel = index.parent.relative_to(racine).as_posix()
        pages.append("/" if rel == "." else "/" + rel + "/")
    return sorted(set(pages))


def planche(chemins: list[Path], sortie: Path, etiquette: str) -> bool:
    """Compose les captures d'une page, toutes largeurs cote a cote."""
    if Image is None or not chemins:
        return False
    images = []
    for p in chemins:
        if p.exists():
            images.append(Image.open(p).convert("RGB"))
    if not images:
        return False
    hauteur = 900
    redimensionnees = []
    for im in images:
        ratio = hauteur / im.height
        redimensionnees.append(im.resize((max(1, int(im.width * ratio)), hauteur)))
    largeur = sum(im.width for im in redimensionnees) + 8 * (len(redimensionnees) - 1)
    toile = Image.new("RGB", (largeur, hauteur + 28), (255, 255, 255))
    x = 0
    for im in redimensionnees:
        toile.paste(im, (x, 28))
        x += im.width + 8
    sortie.parent.mkdir(parents=True, exist_ok=True)
    toile.save(sortie)
    return True


def controles(page, base, chemin, largeur, theme, etat=None):
    """Controles d'une page. Une erreur d'outil est notee, jamais fatale."""
    try:
        page.goto(base + chemin, wait_until="load", timeout=20000)
        # Une page d alias (redirection meta refresh generee par Hugo) peut
        # encore naviguer apres le chargement : on attend la fin de la
        # navigation avant de mesurer, sinon le controle s execute sur un
        # contexte detruit.
        try:
            page.wait_for_load_state("networkidle", timeout=8000)
        except Exception:
            pass
        page.wait_for_timeout(120)
        # Page d'erreur du navigateur : le serveur n'a pas repondu. Les
        # controles y mesureraient la page d'erreur, pas le site.
        if page.url.startswith("chrome-error://"):
            return [{
                "type": "erreur-outil",
                "detail": "page non servie (connexion refusee ou reponse absente)",
                "element": chemin,
                "texte": "",
            }]
        try:
            page.evaluate("() => document.fonts && document.fonts.ready ? document.fonts.ready.then(() => true) : true")
        except Exception:
            pass
        anomalies = page.evaluate(JS_CONTROLES)
    except Exception as exc:
        anomalies = [{
            "type": "erreur-outil",
            "detail": str(exc).splitlines()[0],
            "element": chemin,
            "texte": "",
        }]
    return anomalies


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("racine", nargs="?", default="public", help="dossier du site genere")
    parser.add_argument("--port", type=int, default=8996)
    parser.add_argument("--out", default="rapport-responsive")
    parser.add_argument("--prefix", default="")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--no-shots", action="store_true")
    parser.add_argument("--quick", action="store_true")
    parser.add_argument(
        "--largeur",
        type=int,
        action="append",
        default=[],
        help="largeur a analyser seule (a repeter) ; sans option, toutes les largeurs",
    )
    args = parser.parse_args()

    racine = Path(args.racine)
    if not racine.is_absolute():
        racine = (Path.cwd() / racine).resolve()
    if not (racine / "index.html").exists():
        print("Dossier de site introuvable ou incomplet :", racine)
        return 1

    out = Path(args.out)
    if not out.is_absolute():
        out = (Path.cwd() / out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    shots = out / "captures"
    shots.mkdir(parents=True, exist_ok=True)

    pages = pages_publiees(racine)
    if args.prefix:
        pages = [p for p in pages if p.startswith(args.prefix)]
    if args.limit:
        pages = pages[: args.limit]
    if not pages:
        print("Aucune page a analyser.")
        return 0

    largeurs = LARGEURS_QUICK if args.quick else LARGEURS
    if args.largeur:
        largeurs = [w for w in args.largeur if w in LARGEURS]
    httpd = servir(racine, args.port)
    base = "http://127.0.0.1:%d" % args.port

    resultats = {}
    total = 0
    etape = [0]
    with sync_playwright() as p:
        navigateur = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        for theme in THEMES:
            for largeur in largeurs:
                ctx = navigateur.new_context(
                    viewport={"width": largeur, "height": 900},
                    is_mobile=(largeur <= 414),
                    has_touch=(largeur <= 768),
                    device_scale_factor=1,
                )
                ctx.add_init_script(
                    "window.localStorage.setItem('pref-theme', %s);" % json.dumps(theme)
                )
                page = ctx.new_page()
                for chemin in pages:
                    if pages.index(chemin) % 25 == 0:
                        print("  %s %d px : %d/%d pages" % (theme, largeur, pages.index(chemin) + 1, len(pages)), flush=True)
                    anomalies = controles(page, base, chemin, largeur, theme)
                    cle = "%s|%d" % (chemin, largeur)
                    if anomalies:
                        resultats.setdefault(chemin, []).append(
                            {"largeur": largeur, "theme": theme, "anomalies": anomalies}
                        )
                    total += len(anomalies)
                    if not args.no_shots:
                        nom = chemin.strip("/").replace("/", "__") or "accueil"
                        page.screenshot(
                            path=str(shots / ("%s--%s--%d.png" % (nom, theme, largeur))),
                            full_page=False,
                        )
                ctx.close()

            # Paysage mobile : meme page, meme jeu de controles
            ctx = navigateur.new_context(
                viewport={"width": PAYSAGE[0], "height": PAYSAGE[1]},
                is_mobile=True, has_touch=True,
            )
            ctx.add_init_script(
                "window.localStorage.setItem('pref-theme', %s);" % json.dumps(theme)
            )
            page = ctx.new_page()
            for chemin in pages:
                anomalies = controles(page, base, chemin, 844, theme)
                if anomalies:
                    resultats.setdefault(chemin, []).append(
                        {"largeur": "844x390", "theme": theme, "anomalies": anomalies}
                    )
                total += len(anomalies)
                if not args.no_shots:
                    nom = chemin.strip("/").replace("/", "__") or "accueil"
                    page.screenshot(
                        path=str(shots / ("%s--%s--paysage.png" % (nom, theme))),
                        full_page=False,
                    )
            ctx.close()

        # Zoom a 200 % a 1280 px : equivalent a 640 px de largeur utile
        for theme in THEMES:
            ctx = navigateur.new_context(viewport={"width": 1280, "height": 900})
            ctx.add_init_script(
                "window.localStorage.setItem('pref-theme', %s);" % json.dumps(theme)
            )
            page = ctx.new_page()
            for chemin in pages:
                try:
                    page.goto(base + chemin, wait_until="load", timeout=20000)
                    page.wait_for_timeout(120)
                    try:
                        page.evaluate("() => document.fonts && document.fonts.ready ? document.fonts.ready.then(() => true) : true")
                    except Exception:
                        pass
                    page.evaluate("document.documentElement.style.zoom = '2'")
                    page.wait_for_timeout(150)
                    anomalies = page.evaluate(JS_CONTROLES)
                except Exception as exc:
                    anomalies = [{"type": "erreur-outil", "detail": str(exc).splitlines()[0], "element": chemin, "texte": ""}]
                if anomalies:
                    resultats.setdefault(chemin, []).append(
                        {"largeur": "1280 zoom 200 %", "theme": theme, "anomalies": anomalies}
                    )
                total += len(anomalies)
            ctx.close()

        # Menu mobile : ferme puis ouvert
        for theme in THEMES:
            ctx = navigateur.new_context(viewport={"width": 390, "height": 800}, is_mobile=True, has_touch=True)
            ctx.add_init_script(
                "window.localStorage.setItem('pref-theme', %s);" % json.dumps(theme)
            )
            page = ctx.new_page()
            for chemin in pages:
                try:
                    page.goto(base + chemin, wait_until="load", timeout=20000)
                    page.wait_for_timeout(100)
                    anomalies = page.evaluate(JS_MENU)
                except Exception as exc:
                    anomalies = [{"type": "erreur-outil", "detail": str(exc).splitlines()[0], "element": chemin, "texte": ""}]
                if anomalies:
                    resultats.setdefault(chemin, []).append(
                        {"largeur": 390, "theme": theme, "etat": "menu ferme", "anomalies": anomalies}
                    )
                total += len(anomalies)
                ouvre = page.query_selector(".header__summary")
                if ouvre:
                    ouvre.click()
                    page.wait_for_timeout(200)
                    anomalies = page.evaluate(JS_MENU)
                    if anomalies:
                        resultats.setdefault(chemin, []).append(
                            {"largeur": 390, "theme": theme, "etat": "menu ouvert", "anomalies": anomalies}
                        )
                    total += len(anomalies)
                    page.keyboard.press("Escape")
            ctx.close()

        navigateur.close()
    httpd.shutdown()

    # --- Rapport -----------------------------------------------------------
    rapport = out / "rapport-responsive.md"
    with rapport.open("w", encoding="utf-8") as f:
        f.write("# Controle responsive du site\n\n")
        f.write("Largeurs : %s px, plus le paysage mobile 844 x 390, themes clair et sombre,\n" % ", ".join(str(x) for x in largeurs))
        f.write("zoom 200 % a 1280 px, menu mobile ferme et ouvert.\n\n")
        f.write("Pages analysees : %d. Anomalies : %d.\n\n" % (len(pages), total))
        if total == 0:
            f.write("## Aucune anomalie\n\n")
        for chemin in pages:
            entrees = resultats.get(chemin, [])
            f.write("## %s\n\n" % chemin)
            if not entrees:
                f.write("Aucune anomalie sur les largeurs et themes controles.\n\n")
                continue
            for entree in entrees:
                f.write("### %s px, theme %s%s\n\n" % (entree["largeur"], entree["theme"], ", " + entree["etat"] if "etat" in entree else ""))
                for a in entree["anomalies"]:
                    f.write("- **%s** : %s" % (a["type"], a["detail"]))
                    if a.get("element"):
                        f.write(" (`%s`)" % a["element"])
                    if a.get("texte"):
                        f.write(" — « %s »" % a["texte"])
                    f.write("\n")
                f.write("\n")
    with (out / "rapport-responsive.json").open("w", encoding="utf-8") as f:
        json.dump(resultats, f, ensure_ascii=False, indent=2)

    # --- Planches de captures ---------------------------------------------
    if not args.no_shots:
        for chemin in pages:
            nom = chemin.strip("/").replace("/", "__") or "accueil"
            fichiers = []
            for theme in THEMES:
                for largeur in largeurs:
                    fichiers.append(shots / ("%s--%s--%d.png" % (nom, theme, largeur)))
            planche(fichiers, out / ("planche--%s.png" % nom), chemin)

    print("Pages analysees : %d" % len(pages))
    print("Anomalies : %d" % total)
    print("Rapport : %s" % rapport)
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
