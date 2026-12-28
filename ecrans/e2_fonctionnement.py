# -*- coding: utf-8 -*-
"""Écran 3 — Comment fonctionne le ministère aujourd'hui ?

Ses crédits sont à l'écran du budget. Architecture et textes arrêtés par le CLSE le 30 novembre 2026 : trois chiffres,
l'organigramme, les attributions ; le coût de l'administration n'est plus affiché.
"""
import streamlit as st

import charte as c
from composants import chiffres_cles, carte, en_lettres, entete, fond, glossaire, lire, pied, sigle, tuile

RENVOI = "partie « Comment fonctionne le ministère »"       # intitulé définitif à caler sur le rapport


c.css()
fond(["Saint-Pierre-et-Miquelon", "Wallis-et-Futuna"])
K = lire("fonctionnement_chiffres.csv").set_index("indicateur").valeur
IND = lire("indicateurs.csv").set_index("indicateur")
SOUS_DIR = int(str(IND.valeur["Sous-directions DGOM"]).split(":")[0])         # « 4 : SDPEEDD, … »
CREATION = str(IND.millesime["DéGéOM → DGOM"]).split("/")[-1].strip()       # « 2008 / 2013 »
CAB, SUPPORT = K["Membres du cabinet"], K["Personnels support du cabinet"]
DGOM, SMA = K["Agents de la direction générale des outre-mer"], K["dont militaires du commandement du SMA"]

entete("Écran 3 · Le fonctionnement", "Comment fonctionne le ministère aujourd'hui ?",
       "Une petite administration, et des attributions fixées par décret.")
glossaire(["DGOM"])

chiffres_cles()
t = st.columns(3)
tuile(t[0], "1 cabinet ministériel", f"{CAB:.0f} membres et {SUPPORT:.0f} personnes en fonctions support au "
      "1er juillet 2026")
tuile(t[1], f"{DGOM:.0f} personnes", f"au sein de la Direction générale des Outre-mer ({sigle('DGOM')}), dont "
      f"{SMA:.0f} militaires du commandement du Service militaire adapté (SMA), selon le ministère (2026)", "bleugris")
tuile(t[2], f"{SOUS_DIR} sous-directions", "spécialisées, chargées des politiques économiques et sociales, des affaires "
      "juridiques et du suivi de l'action publique", "bleu")
st.caption(f"Le Sénat indique de son côté {K['Emplois 2026 selon le Sénat']:.0f} emplois à la Direction générale des "
           "Outre-mer pour 2026 (rapport n° 810, 2025-2026) : les périmètres semblent différents.")
st.markdown("")

# ───────────────────────────────────────── 1 · l'organisation
st.markdown("### Une petite administration, payée par l'Intérieur")
g, d = st.columns([1.65, 1], gap="large")
with g:
    st.markdown(f"""
    <div style="display:flex;flex-direction:column;align-items:center;gap:0;margin:6px 0 4px 0">
      <div style="background:linear-gradient(90deg,{c.MARINE},{c.BLEU_GRIS});color:#fff;font-weight:700;
                  padding:12px 26px;text-align:center;min-width:240px">Le ou la ministre des Outre-mer
        <div style="font-weight:400;font-size:.88rem;max-width:380px">Définit les orientations politiques et prend les décisions relevant de ses compétences.</div></div>
      <div style="width:2px;height:14px;background:{c.BLEU_GRIS}"></div>
    </div>
    <div style="margin:0 25%;height:2px;background:{c.BLEU_GRIS}"></div>
    <div style="display:flex;margin-bottom:2px">
      <div style="flex:1;display:flex;justify-content:center"><div style="width:2px;height:12px;background:{c.BLEU_GRIS}"></div></div>
      <div style="flex:1;display:flex;justify-content:center"><div style="width:2px;height:12px;background:{c.BLEU_GRIS}"></div></div>
    </div>""", unsafe_allow_html=True)
    o1, o2 = st.columns(2)
    carte("Le cabinet ministériel", ["Conseille le ministre, prépare les décisions et assure leur suivi politique."],
          "vert", o1)
    carte("La Direction générale des Outre-mer (DGOM)",
          ["Dirigée par un directeur général ou une directrice générale. Prépare, coordonne et suit la mise en œuvre des politiques "
           f"publiques relevant de ses compétences, avec les autres ministères et les territoires. Créée en {CREATION}."],
          "vert", o2)
    carte(f"Les {en_lettres(SOUS_DIR)} sous-directions de la DGOM",
          ["Chacune a une spécialité : économie, politiques sociales, droit et institutions, évaluation et finances "
           "publiques.",
           "Politiques économiques, de l'emploi et du développement durable.",
           "Politiques internationales, sociales et agricoles.",
           "Affaires juridiques et institutionnelles.",
           "Évaluation, prospective et dépense de l'État."], "bleugris", puces=True)
with d:
    carte("Payé par l'Intérieur",
          ["Depuis 2012, une convention de gestion confie les personnels du ministère au programme 216 du "
           "ministère de l'Intérieur : sa masse salariale n'apparaît pas dans sa propre mission."], "orange")
pied("Jaune « Personnels affectés dans les cabinets ministériels », PLF 2027 (situation au 1er juillet 2026) ; Ministère des Outre-mer, "
     "Guide ultramarin du 9 mars 2026 ; Sénat, rapport n° 810 (2025-2026), « Les inégalités systémiques outre-mer » ; PAP 2026, programme 216 ; "
     "arrêté du 30 octobre 2013 (sous-directions)", renvoi=RENVOI)

# ───────────────────────────────────────── 2 · les attributions
st.markdown("### Ce que le décret lui donne")
g, d = st.columns([1.65, 1], gap="large")
with g:
    carte("Ses attributions légales aujourd'hui",
          ["<b>Décret n° 2025-1018 du 29 octobre 2025.</b> Le ministre coordonne l'action du Gouvernement dans les "
           "départements et régions d'outre-mer ; il conduit la politique du Gouvernement à Saint-Barthélemy, "
           "Saint-Martin, Saint-Pierre-et-Miquelon, en Polynésie française, à Wallis-et-Futuna, dans les Terres "
           "australes et antarctiques et en Nouvelle-Calédonie ; il administre Clipperton.",
           "Il a autorité sur la direction générale des outre-mer, partage avec l'Intérieur l'autorité sur son "
           "secrétariat général, et ne dispose des autres administrations qu'« en tant que de besoin »."], "bleugris")
with d:
    carte("Ce que cela veut dire",
          ["<b>Les responsabilités du ministre des Outre-mer sont définies par décret. Elles peuvent donc évoluer d'un "
           "gouvernement à l'autre.</b>"], "orange")
pied("Décret n° 2025-1018 du 29 octobre 2025 relatif aux attributions du ministre des Outre-mer (Légifrance)",
     renvoi=RENVOI)
