# -*- coding: utf-8 -*-
"""Écran 5 — Quel pouvoir budgétaire a le ministère ?

Textes et chiffres de l'arbitrage final du CLSE (Partie 4 du document de suivi, 8 décembre 2026), validés par José
le 9 décembre : la part sur laquelle le ministère dispose d'un pouvoir de décision ou de codécision vient de l'analyse
ligne par ligne du CLSE (onglet DATA_PAP_2026_lignes du socle), pas d'une convention. Dépenses fiscales : montant
du DPT 2026, p. 10 (arbitrage du CLSE, Partie 5, 21 décembre 2026). Tous les chiffres des phrases viennent des données.
"""
import plotly.graph_objects as go
import streamlit as st

import charte as c
from composants import (chiffres_cles, annees, carte, deux_lignes, entete, fond, fr, glossaire, lire, pied, sigle,
                        telecharger, tuile)

RENVOI = "partie « Comment fonctionne le ministère »"       # intitulé définitif à caler sur le rapport
RANG = {1: "première", 2: "deuxième", 3: "troisième", 4: "quatrième"}

c.css()
fond(["Mayotte", "TAAF"])

cas = lire("budget_cascade.csv")
dpt, mission, marge = cas.haut_eur[0], cas.haut_eur[2], cas.haut_eur[4]
p_mission, p_marge = 100 * mission / dpt, 100 * marge / dpt
contrib = lire("budget_contributeurs.csv")
serie = lire("budget_serie.csv")
A = lire("fonctionnement_actions.csv")
A["libelle"] = A.action.map(lambda t: deux_lignes(t, 26))
LIG = lire("budget_lignes_2026.csv")
K = lire("chiffres_cites.csv").set_index("cle").valeur
part_decide = lambda S: 100 * S.decide_eur.sum() / S.cp_eur.sum()          # noqa: E731
P = {p: A[A.programme == p] for p in ("P123", "P138")}
act = A.set_index("code")

entete("Écran 5 · Le budget", "Quel pouvoir budgétaire a le ministère ?",
       "Ce que l'État consacre aux Outre-mer, la part du budget portée par leur ministère et son pouvoir de décision "
       "financière. Tous les montants sont exprimés en crédits de paiement, c'est-à-dire les sommes destinées à être "
       "versées au cours de l'année.")
glossaire(["DPT", "Mission Outre-mer", "P138", "P123", "LODEOM", "CP", "dépenses fiscales"])

# ───────────────────────────────────────── les quatre chiffres
chiffres_cles()
t = st.columns(4)
tuile(t[0], f"{fr(dpt / 1e9, 2)} Md€", "initialement prévus par l'État pour les Outre-mer en 2026, <b>tous "
      "ministères confondus</b> (appelés « effort budgétaire de l'État »)")
tuile(t[1], f"{fr(p_mission, 1)} %", f"de cet effort global prévus au budget du ministère des Outre-mer (MOM), soit "
      f"{fr(mission / 1e9, 2)} Md€, <b>avec ou sans pouvoir de décision</b>", "bleugris")
tuile(t[2], f"{fr(100 * marge / mission, 1)} %", "de son <b>propre budget</b> sur lesquels le MOM dispose d'un pouvoir "
      "de décision ou de codécision", "bleugris")
tuile(t[3], f"{fr(p_marge, 2)} %", f"de <b>l'effort global</b> sur lesquels le MOM dispose d'un pouvoir de décision ou de "
      f"codécision*, <b>soit seulement {fr(p_marge, 0)} € sur 100 €</b> prévus par l'État pour les Outre-mer", "orange")
st.caption(r"\* Le résultat affiché repose sur les montants prévus dans le projet de loi de finances 2026, disponibles au "
           "moment de la consolidation de l'étude. Les montants finalement votés sont présentés dans le rapport.")

# ───────────────────────────────────────── 1 · la cascade
st.markdown("### Quel pouvoir de décision sur le budget des Outre-mer ?")
g, d = st.columns([1.65, 1], gap="large")
with g:
    # cascade horizontale, lue de haut en bas : cinq libellés ne tiennent pas côte à côte sur un téléphone
    couleurs = [c.MARINE, c.SABLE, c.BLEU_GRIS, c.BLEU, c.VERT]
    libelles = list(cas.libelle)
    fig = go.Figure()
    c.barres(fig, libelles, (cas.haut_eur - cas.bas_eur) / 1e9, couleurs, base=cas.bas_eur / 1e9, width=0.62,
             customdata=cas.part_dpt_pct, hover="%{x:.2f} Md€ · %{customdata:.1f} % de l'effort<extra></extra>")
    for i, (h, col) in enumerate(zip(cas.haut_eur, [c.MARINE, None, c.BLEU_GRIS, None, c.VERT])):
        if col:
            fig.add_annotation(y=libelles[i], x=h / 1e9, text=f"<b>{fr(h / 1e9, 2)}</b>", xanchor="left", xshift=6,
                               showarrow=False, font=dict(size=14, color=col))
    fig.add_annotation(y=libelles[4], x=marge / 1e9, text=f"<b>soit {fr(p_marge, 2)} %</b>", xanchor="left",
                       xshift=46, showarrow=False, font=dict(size=18, color=c.ORANGE))
    fig.update_layout(height=380, margin=dict(r=12),
                      xaxis=dict(title="Md€ (crédits de paiement)", range=[0, 30], dtick=5, showgrid=True,
                                 gridcolor=c.GRILLE),
                      yaxis=dict(tickfont=dict(size=12, color=c.MARINE), showgrid=False,
                                 categoryorder="array", categoryarray=libelles[::-1]), bargap=0.3)
    st.plotly_chart(fig, width="stretch", config=c.CONFIG)
with d:
    carte("Financer ne signifie pas décider.",
          [f"Sur 100 € initialement prévus par l'État pour les Outre-mer en 2026, près de {fr(p_mission, 0)} € passent "
           f"par le budget du ministère des Outre-mer. Mais, selon notre analyse, celui-ci ne dispose d'un pouvoir de "
           f"décision ou de codécision que sur environ {fr(p_marge, 0)} €.",
           "Une partie importante de son propre budget sert en effet à financer des dépenses automatiques ou des "
           "dispositifs dont le pouvoir de décision financière relève d'autres acteurs.",
           f"À ces {fr(dpt / 1e9, 2)} Md€ s'ajoutent {fr(K['depenses_fiscales_2026'] / 1e9, 2)} Md€ de {sigle('dépenses fiscales')} "
           f"estimées pour 2026, correspondant notamment aux exonérations et réductions d'impôts en faveur des "
           "Outre-mer. Le pouvoir de décision du ministère sur ces dispositifs fiscaux n'a pas été étudié ici."],
          "orange")
pied("DPT Outre-mer, PLF 2026, p. 10 (effort budgétaire et dépenses fiscales) ; PAP de la mission Outre-mer, récapitulation des crédits par action ; analyse des textes "
     "juridiques, budgétaires et contractuels relatifs aux dispositifs étudiés ; Voies et Moyens, tome II, PLF 2026 (écart sur les dépenses fiscales)",
     statut="Calcul", renvoi=RENVOI)
# José, 28 décembre 2026 : le montant du DPT est accepté, l'écart avec la série des Voies et Moyens est expliqué
VM = lire("fiscal_serie.csv").set_index("annee").fiscal_m[2026]
st.caption(f"Pourquoi un autre document officiel donne {fr(VM / 1000, 2)} Md€ de dépenses fiscales : le tome II des « Voies "
           f"et Moyens » compte un crédit d'impôt pour les investissements productifs à son dernier montant connu "
           f"({fr(K['fiscal_ecart_credit_impot_2026'], 0)} M€), alors que le DPT le laisse à zéro, faute de chiffrage pour "
           f"2026. Le DPT ajoute en revanche deux dispositifs, sur le tabac et les déchets "
           f"({fr(K['fiscal_ecart_ajouts_dpt_2026'], 0)} M€).")

# ───────────────────────────────────────── 2 · la mission, action par action
st.markdown("### Ses crédits, action par action")
FINANCE, DECIDE = "Le MOM finance", "Le MOM finance et décide ou codécide"
g, d = st.columns([1.65, 1], gap="large")
with g:
    choix = st.radio("Programme", ["Les deux programmes", "Emploi outre-mer (P138)", "Conditions de vie (P123)"],
                     horizontal=True, label_visibility="collapsed")
    fig = go.Figure()
    if choix.startswith("Les deux"):
        # les deux programmes dans leur globalité : leur montant et la part avec pouvoir de décision (CLSE, 8 déc.)
        S = A.groupby("programme")[["cp_eur", "sans_pouvoir_eur", "decide_eur"]].sum().reset_index()
        S["libelle"] = S.programme.map({"P123": "Conditions de vie<br>outre-mer (P123)",
                                        "P138": "Emploi outre-mer<br>(P138)"})
        S["part"] = 100 * S.decide_eur / S.cp_eur
        S = S.sort_values("cp_eur")
        c.barres(fig, S.libelle, S.decide_eur / 1e6, c.VERT, name=DECIDE, width=0.5, customdata=S.part,
                 hover=f"{DECIDE} : %{{x:,.0f}} M€ (%{{customdata:.1f}} %)<extra></extra>")
        c.barres(fig, S.libelle, S.sans_pouvoir_eur / 1e6, c.BLEU, base=S.decide_eur / 1e6, name=FINANCE, width=0.5,
                 hover=f"{FINANCE} : %{{x:,.0f}} M€<extra></extra>")
        for r in S.itertuples():
            fig.add_annotation(y=r.libelle, x=r.cp_eur / 1e6, xanchor="left", xshift=5, showarrow=False,
                               text=f"<b>{fr(r.cp_eur / 1e6, 0)} M€ · dont {fr(r.part, 0)} % décidés</b>",
                               font=dict(size=12, color=c.VERT if r.part >= 50 else c.BLEU))
        hauteur, xmax = 260, S.cp_eur.max() / 1e6 * 1.7
    else:
        S = P["P138" if "138" in choix else "P123"].sort_values("cp_eur")
        cd = S[["programme", "part_programme_pct", "action"]].values
        c.barres(fig, S.libelle, S.decide_eur / 1e6, c.VERT, name=DECIDE, customdata=cd, width=0.66,
                 hover=f"<b>%{{customdata[2]}}</b><br>{DECIDE} : %{{x:,.1f}} M€<extra></extra>")
        c.barres(fig, S.libelle, S.sans_pouvoir_eur / 1e6, c.BLEU, base=S.decide_eur / 1e6, name=FINANCE,
                 customdata=cd, width=0.66, hover=f"<b>%{{customdata[2]}}</b><br>{FINANCE} : %{{x:,.1f}} M€<extra></extra>")
        for r in S.itertuples():
            # la plus longue barre porte son étiquette à l'intérieur : sur un téléphone, elle sortirait du cadre
            dedans = r.cp_eur == S.cp_eur.max() and len(S) > 1
            fig.add_annotation(y=r.libelle, x=r.cp_eur / 1e6, xanchor="right" if dedans else "left",
                               xshift=-6 if dedans else 5, showarrow=False,
                               text=f"<b>{fr(r.cp_eur / 1e6, 0)} M€ · {fr(r.part_programme_pct, 0)} %</b>",
                               font=dict(size=12, color="#FFFFFF" if dedans else
                                         (c.BLEU if r.sans_pouvoir_eur > r.decide_eur else c.VERT)))
        hauteur, xmax = 100 + 40 * len(S), S.cp_eur.max() / 1e6 * 1.55
    fig.update_layout(height=hauteur, margin=dict(r=20),
                      xaxis=dict(title="M€ (crédits de paiement 2026)", range=[0, xmax], showgrid=True,
                                 gridcolor=c.GRILLE, nticks=5),
                      yaxis=dict(showgrid=False, tickfont=dict(size=12, color=c.MARINE)),
                      legend=dict(orientation="h", y=1.02, yanchor="bottom", traceorder="normal"))
    st.plotly_chart(fig, width="stretch", config=c.CONFIG)
    if not choix.startswith("Les deux"):
        st.caption("Les pourcentages correspondent à la part de chaque action dans le budget du programme concerné.")
    st.caption("En bleu, les crédits pour lesquels notre analyse n'a pas permis d'établir un pouvoir de décision ou de "
               "codécision du ministère.")
with d:
    log, cont = act.loc["123-01"], act.loc["123-03"]
    carte("Ce graphique montre que…",
          [f"Selon les domaines, le ministère des Outre-mer n'a pas le même pouvoir de décision sur son budget. Il "
           f"décide ou codécide de près de {fr(part_decide(P['P123']), 0)} % des crédits du programme « Conditions de "
           f"vie Outre-mer », mais cette part tombe à {fr(part_decide(P['P138']), 0)} % pour le programme « Emploi "
           f"Outre-mer ».",
           f"Les écarts sont encore plus marqués entre certaines actions : son pouvoir de décision ou de codécision "
           f"porte sur {fr(100 * log.decide_eur / log.cp_eur, 0)} % des crédits du logement, mais seulement "
           f"{fr(100 * cont.decide_eur / cont.cp_eur, 1)} % des crédits de la continuité territoriale."], "orange")
pied(f"PAP Mission Outre-mer 2026, récapitulation des crédits par programme et action ({sigle('CP')}) ; analyse "
     f"ligne par ligne des {len(LIG)} dispositifs des deux programmes", statut="Calcul", renvoi=RENVOI)

# ───────────────────────────────────────── 3 · la répartition de l'effort
st.markdown("### Comment se répartit le budget de l'État pour les Outre-mer ?")
g, d = st.columns([1.65, 1], gap="large")
with g:
    # intitulés compréhensibles par tous (retour du CLSE) ; le nom officiel de la mission reste au survol
    COURT = {"Enseignement scolaire": "Écoles, collèges, lycées",
             "Outre-mer": "Le ministère des Outre-mer",
             "Relations avec les collectivités territoriales": "Dotations aux collectivités",
             "Solidarité, insertion et égalité des chances": "Aides sociales",
             "Sécurités": "Police et gendarmerie",
             "Défense": "Armées",
             "Cohésion des territoires": "Logement et villes",
             "Recherche et enseignement supérieur": "Universités et recherche",
             "Justice": "Justice",
             "Travail et emploi": "Emploi",
             "Gestion des finances publiques": "Impôts et douanes",
             "Écologie, développement et mobilité durables": "Environnement et transports",
             "Administration générale et territoriale de l'État": "Préfectures",
             "Agriculture, alimentation, forêt et affaires rurales": "Agriculture"}
    seuil = 1.0
    part = lambda m: contrib.set_index("mission").part_pct[m]        # noqa: E731 — part d'une mission, en %
    grandes = contrib[contrib.part_pct >= seuil].sort_values("part_pct")
    petites = contrib[contrib.part_pct < seuil]
    noms = [f"Les {len(petites)} autres"] + [COURT.get(n, n) for n in grandes.mission]
    officiels = [f"{len(petites)} missions sous {fr(seuil, 0)} %"] + list(grandes.mission)
    parts = [petites.part_pct.sum()] + list(grandes.part_pct)
    montants = [petites.cp_eur.sum()] + list(grandes.cp_eur)
    coul = [c.CLAIR[c.MARINE]] + [c.VERT if n == "Outre-mer" else c.MARINE for n in grandes.mission]
    fig = go.Figure()
    c.barres(fig, noms, parts, coul, text=[f"<b>{fr(p)} %</b>" for p in parts],
             textcolor=[c.VERT if "ministère" in n else c.MARINE for n in noms],
             customdata=[[o, fr(m / 1e9, 2)] for o, m in zip(officiels, montants)],
             hover="<b>%{customdata[0]}</b><br>%{x:.1f} % de l'effort · %{customdata[1]} Md€<extra></extra>")
    fig.update_layout(height=520, margin=dict(r=30),
                      xaxis=dict(title="% de l'effort de l'État", range=[0, 36], dtick=10,
                                 showgrid=True, gridcolor=c.GRILLE),
                      yaxis=dict(showgrid=False, tickfont=dict(size=12, color=c.MARINE)), bargap=0.3)
    st.plotly_chart(fig, width="stretch", config=c.CONFIG)
with d:
    ordre = list(contrib.sort_values("part_pct", ascending=False).mission)
    assert ordre[0] == "Enseignement scolaire" and 25 <= part("Enseignement scolaire") < 35, \
        "« près d'un tiers » pour les écoles ne tient plus : revoir la phrase"
    carte("Ce graphique montre que…",
          [f"Sur les {fr(dpt / 1e9, 2)} Md€ initialement prévus par l'État pour les Outre-mer en 2026, près d'un tiers "
           f"est destiné au fonctionnement des écoles, collèges et lycées, "
           f"notamment à la rémunération des enseignants.",
           f"Le ministère des Outre-mer arrive en {RANG[ordre.index('Outre-mer') + 1]} position avec "
           f"{fr(p_mission, 1)} % du budget global. Il est donc chargé de coordonner une politique publique dont "
           f"{fr(100 - p_mission, 1)} % des crédits relèvent d'autres ministères."], "orange")
pied(f"DPT Outre-mer 2026, annexe « Synthèse tous crédits », p. 229-232, PLF 2026 ; {len(contrib)} missions, "
     f"{fr(K['programmes_dpt_2026'], 0)} programmes dont {fr(K['psr_dpt_2026'], 0)} prélèvements sur recettes "
     f"(DPT, p. 10)", renvoi=RENVOI)

# ───────────────────────────────────────── 4 · la trajectoire
st.markdown("### Budget global en hausse, poids du MOM en baisse !")
s0, s1 = serie.iloc[0], serie.iloc[-1]
g, d = st.columns([1.65, 1], gap="large")
with g:
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=serie.annee, y=serie.part_pct, mode="lines+markers", connectgaps=False,
                             line=dict(color=c.BLEU_GRIS, width=3), marker=dict(size=6),
                             fill="tozeroy", fillcolor=c.teinte(c.BLEU_GRIS, 0.10),
                             hovertemplate="%{x} : %{y:.1f} % de l'effort de l'État<extra></extra>"))
    for an_, v in ((s0.annee, s0.part_pct), (s1.annee, s1.part_pct)):
        fig.add_annotation(x=an_, y=v, text=f"<b>{fr(v)} %</b>", yshift=16, showarrow=False,
                           font=dict(color=c.BLEU_GRIS, size=14))
    fig.update_layout(height=320, xaxis=dict(dtick=2), showlegend=False,
                      yaxis=dict(title="part du ministère dans l'effort de l'État (%)", range=[0, 20]))
    st.plotly_chart(fig, width="stretch", config=c.CONFIG)
    trous = serie[serie.dpt_md.isna()].annee
    if len(trous):
        st.caption(f"*{annees(trous)} : le document de l'année ne donne pas l'effort global en crédits de paiement.*")
with d:
    assert 18 <= s1.annee - s0.annee < 20, "« près de 20 ans » ne tient plus : revoir la phrase"
    carte("Ce graphique montre que…",
          [f"En près de 20 ans, malgré l'augmentation de son budget, le poids du ministère des "
           f"Outre-mer dans l'effort budgétaire global de l'État a diminué, passant de <b>{fr(s0.part_pct)} % en "
           f"{s0.annee} à {fr(s1.part_pct)} % en {s1.annee}</b>."], "bleugris")
pied(f"Documents de politique transversale « Outre-mer » {s0.annee}-{s1.annee} ; PLF, état B (mission Outre-mer, CP)",
     renvoi=RENVOI)

# ───────────────────────────────────────── téléchargements
st.markdown("##### Télécharger")
b = st.columns(4)
telecharger(b[0], f"Données · les {len(LIG)} lignes de la mission", "budget_lignes_2026.csv")
telecharger(b[1], f"Données · les {len(A)} actions", "fonctionnement_actions.csv")
telecharger(b[2], "Données · missions 2026", "budget_contributeurs.csv")
telecharger(b[3], f"Données · série {s0.annee}-{s1.annee}", "budget_serie.csv")
b = st.columns(4)
telecharger(b[0], "Figure · qui porte l'effort", "missions_contributrices_2026.png", figure=True)
