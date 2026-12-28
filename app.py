# -*- coding: utf-8 -*-
"""CLSE_MOM — le compagnon numérique du rapport du CLSE sur le ministère des Outre-mer.

Huit écrans, dans l'ordre demandé par le CLSE le 30 novembre 2026, formulés
comme des questions. Données : `donnees/`, écrites par `_scripts/exporter_socle.py`.

Lancement local :  streamlit run app.py
"""
import streamlit as st

st.set_page_config(page_title="Le ministère des Outre-mer en chiffres — CLSE", page_icon="🌊",
                   layout="wide", initial_sidebar_state="collapsed")  # le site s'ouvre sur l'accueil, le menu replié (CLSE, 30 novembre)

import charte as c                      # noqa: E402  (après set_page_config)
from composants import NBSP, entete, fond, fr, fr_typo, lire    # noqa: E402

# (adresse, mot du menu, question, contenu) : intitulés arrêtés par le CLSE le 30 novembre 2026
ECRANS = [
    ("histoire", "L'histoire", "D'où vient le ministère des Outre-mer ?",
     "Une frise historique et quelques chiffres de contexte."),
    ("statuts", "Les statuts", "Outre-mer : quels statuts pour quels territoires ?",
     "La carte des statuts français, puis la lecture européenne."),
    ("fonctionnement", "Le fonctionnement", "Comment fonctionne le ministère aujourd'hui ?",
     "Son administration, ses effectifs et les attributions que lui donne le décret."),
    ("ministres", "Les ministres", "Qui a dirigé le ministère ?",
     "Rang, rattachement, durée des mandats, parité de genre et ancrage ultramarin."),
    ("budget", "Le budget", "Quel pouvoir budgétaire a le ministère ?",
     "De l'effort budgétaire de l'État aux crédits de la mission Outre-mer, leur répartition et la part sur laquelle "
     "le ministère décide ou codécide."),
    ("territoires", "Les inégalités territoriales",
     "Quelles inégalités le fonctionnement actuel produit-il, territoire par territoire ?",
     "Environnement et climat, souveraineté alimentaire, précarité et vie chère, démocratie : les réalités territoire "
     "par territoire."),
    ("representation", "Représentation et pouvoir de décision",
     "Quelle représentation et quel pouvoir de décision pour les Outre-mer ?",
     "La représentation parlementaire des Outre-mer et leur place dans les décisions politiques."),
    ("transformer", "Transformer le ministère", "Que faut-il transformer ?",
     "Le CLSE propose une réforme du ministère des Outre-mer."),
]


def accueil():
    c.css()
    fond(voile=0.42)
    cas = lire("budget_cascade.csv").set_index("etape")
    n_terr = len(lire("statuts.csv"))
    effort, marge = cas.loc[1, "haut_eur"] / 1e9, cas.loc[5, "part_dpt_pct"]
    st.markdown(f"""<style>
    .accueil {{ padding: 18px 10px 18px 10px;
                margin-top: 8px; }}
    .accueil h1 {{ font-size: clamp(1.8rem, 4vw, 2.7rem); line-height:1.12; margin:.3rem 0 .5rem 0; padding:0;
                   color:{c.MARINE}; font-weight:900; }}
    .accueil .sous {{ color:{c.GRIS}; font-style:italic; font-size:1.05rem; line-height:1.5; max-width:640px; }}
    .accueil .sous2 {{ color:{c.MARINE}; font-weight:700; font-size:.88rem; line-height:1.45; max-width:640px;
                      margin-top:8px; }}
    .accueil .chiffres {{ display:flex; flex-wrap:wrap; gap:0; margin:22px 0 6px 0; }}
    .accueil .chiffre {{ flex:1 1 160px; padding:2px 18px 6px 0; margin-right:18px; border-right:1px solid {c.FILET}; }}
    .accueil .chiffre:last-child {{ border-right:none; }}
    .accueil .chiffre b {{ display:block; font-size:1.7rem; font-weight:700; color:{c.MARINE}; line-height:1.1; }}
    .accueil .chiffre span {{ font-size:.85rem; color:{c.GRIS}; line-height:1.35; }}
    .questions {{ display:grid; grid-template-columns:1fr 1fr; column-gap:36px; margin-top:22px; }}
    .questions a, .questions .q {{ display:grid; grid-template-columns:52px 1fr 22px; gap:10px; align-items:start;
        padding:16px 4px 16px 0; border-top:1px solid {c.FILET}; text-decoration:none !important;
        color:{c.MARINE} !important; transition: background .15s; }}
    .questions .num {{ font-size:1.9rem; font-weight:300; color:{c.VERT}; line-height:1; letter-spacing:-.02em; }}
    .questions .titre {{ display:block; font-weight:700; font-size:1.06rem; line-height:1.3; }}
    .questions .desc {{ display:block; color:{c.GRIS}; font-size:.88rem; line-height:1.4; margin-top:3px; }}
    .questions .fleche {{ color:{c.VERT}; font-size:1.2rem; opacity:.35; transition: transform .15s, opacity .15s; }}
    .questions a:hover {{ background: linear-gradient(90deg, {c.teinte(c.VERT, 0.08)}, rgba(255,255,255,0)); }}
    .questions a:hover .fleche {{ opacity:1; transform: translateX(4px); }}
    .questions a:hover .titre {{ color:{c.VERT}; }}
    .questions .q.avenir {{ opacity:.55; cursor:default; }}
    .questions .q.avenir .num {{ color:{c.GRIS}; }}
    .questions .bientot {{ display:inline-block; font-size:.66rem; font-weight:700; letter-spacing:.08em;
        text-transform:uppercase; border:1px solid {c.FILET}; padding:0 6px; margin-left:6px; color:{c.GRIS}; }}
    .accueil .note {{ color:{c.GRIS}; font-size:.8rem; font-style:italic; border-top:1px solid {c.FILET};
                      padding-top:8px; margin-top:4px; }}
    @media (max-width: 760px) {{
        .questions {{ grid-template-columns:1fr; }}
        .accueil {{ padding: 18px 14px 12px 14px; }}
        .accueil .chiffre {{ border-right:none; border-bottom:1px solid {c.FILET}; margin-right:0; padding:6px 0; }}
    }}
    </style>""", unsafe_allow_html=True)
    items = []
    for i, (cle, _, q, quoi) in enumerate(ECRANS, start=1):
        corps = (f'<span class="num">{i:02d}</span><span><span class="titre">{fr_typo(q)}</span>'
                 f'<span class="desc">{fr_typo(quoi)}</span></span>')
        if cle in CONSTRUITS:
            # lien relatif : le site vit sous /MOM/ sur GitHub Pages ; « data-ecran » permet à la page du site
            # d'ouvrir l'écran comme le menu, sans recharger l'application (outils/construire_index.py)
            items.append(f'<a href="./{cle}" data-ecran="{cle}" target="_self">{corps}'
                         f'<span class="fleche">→</span></a>')
        else:
            items.append(f'<div class="q avenir">{corps.replace("</span></span>", "")}'
                         f'<span class="bientot">en préparation</span></span></span><span></span></div>')
    st.markdown(
        # titre et sous-titres arrêtés par le CLSE (Partie 5, 21 décembre 2026)
        f'<div class="accueil"><h1>Le ministère des Outre-mer en chiffres</h1>'
        f'<div class="sous">{fr_typo("Comprendre son histoire, son fonctionnement, ses moyens et son pouvoir de décision. Explorer les pistes pour le transformer.")}</div>'
        f'<div class="sous2">Un outil interactif pour explorer les données et les enseignements du rapport du CLSE.</div>'
        f'<div class="chiffres">'
        f'<div class="chiffre"><b>{n_terr}</b><span>territoires dits d\'Outre-mer, aux statuts différents</span></div>'
        f'<div class="chiffre"><b>{fr(effort, 2)}{NBSP}Md€</b><span>initialement prévus par l\'État pour les '
        f'Outre-mer en 2026, tous ministères confondus</span></div>'
        f'<div class="chiffre"><b>{fr(marge, 2)}{NBSP}%</b><span>de ce budget global sur lesquels le ministère des '
        f'Outre-mer dispose d\'un pouvoir de décision ou de codécision*, soit {fr(marge, 0)}{NBSP}€ sur 100'
        f'</span></div></div>'
        f'<div class="questions">{"".join(items)}</div>'
        f'<div class="note">* Données budgétaires issues du projet de loi de finances 2026, en crédits de paiement. '
        f'Sources, méthode de calcul et détail des arbitrages disponibles dans le rapport du CLSE.<br>'
        f'En arrière-plan : représentation cartographique des treize territoires dits ultramarins, à des échelles '
        f'différentes (source : Natural Earth).</div></div>',
        unsafe_allow_html=True)


def a_venir(numero, question, quoi):
    def page():
        c.css()
        entete(f"Écran {numero}", question, quoi, "bleugris")
        st.info("Écran en préparation.")
    return page


pages = [st.Page(accueil, title="Accueil", url_path="accueil", default=True)]
st.session_state["page_accueil"] = pages[0]           # le lien « Accueil » en tête de chaque écran (composants.entete)
CONSTRUITS = {"histoire": "ecrans/e1_histoire.py", "fonctionnement": "ecrans/e2_fonctionnement.py",
              "statuts": "ecrans/e5_statuts.py", "territoires": "ecrans/e6_territoires.py",
              "representation": "ecrans/e7_representation.py", "ministres": "ecrans/e3_ministres.py",
              "budget": "ecrans/e4_budget.py"}
for i, (cle, mot, q, quoi) in enumerate(ECRANS, start=1):
    if cle in CONSTRUITS:
        pages.append(st.Page(CONSTRUITS[cle], title=f"{i} · {mot}", url_path=cle))
    else:
        pages.append(st.Page(a_venir(i, q, quoi), title=f"{i} · {mot}", url_path=cle))

st.sidebar.markdown(f"<div style='font-weight:700;letter-spacing:.09em;text-transform:uppercase;"
                    f"font-size:.74rem;color:{c.VERT}'>CLSE · Le ministère des Outre-mer en chiffres</div>",
                    unsafe_allow_html=True)
st.navigation(pages).run()
st.sidebar.caption("Sources, références documentaires et méthodologies de calcul détaillées dans le rapport · "
                   "[www.clse.fr](https://www.clse.fr)")
