# -*- coding: utf-8 -*-
"""Écran 6 — Quelles inégalités le fonctionnement actuel produit-il, territoire par territoire ?

Indicateurs : onglet DATA_Territorial_PIV du socle (Partie IV du rapport, Sénat 2026, INSEE, IEOM…).
Les rubriques « indice de précarité » et « richesse et effort » sont retirées de l'écran (arbitrage final du CLSE,
8 décembre 2026) ; leurs données restent dans le socle.
L'indicateur 14 (PIB en % de la moyenne nationale, série Sénat) n'est pas proposé : il contredit la série en
euros pour la Polynésie ; le PIB est traité en euros, comme dans le deck.
"""
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

import charte as c
from composants import chiffres_cles, a, carte, en_lettres, le, entete, fond, fr, glossaire, lire, pied, telecharger, tuile

RENVOI = "partie IV « Des droits aux réalités »"            # intitulé de travail de la Partie IV du rapport

c.css()
fond(["Mayotte", "Guyane"])
I = lire("territoires_indicateurs.csv")
I = I[I.num != 14]
E = lire("territoires_pib_effort.csv")


def val(num, terr):
    return I[(I.num == num) & (I.territoire == terr)].valeur.iloc[0]


def millesime(num, terr):
    return str(I[(I.num == num) & (I.territoire == terr)].millesime.iloc[0])


def valeur_fiche(v, u, nd_):
    """Une valeur de la fiche territoriale : nombre à la française, texte tel quel, « ND » si non disponible."""
    if nd_ == "ND":
        return "ND"
    if pd.isna(v):
        return ""
    try:
        x = float(str(v).replace(",", "."))
        v = fr(x, 0 if x.is_integer() else 1)
    except ValueError:
        v = str(v)
    return f"{v} {u}".strip() if isinstance(u, str) else v


def maj(t):
    return t[:1].upper() + t[1:]


def liste(noms):
    """« la Guadeloupe, La Réunion et la Martinique » : une liste de territoires, à la française."""
    n = list(noms)
    n = [le(x) for x in n]
    return n[0] if len(n) == 1 else ", ".join(n[:-1]) + " et " + n[-1]


def silhouettes(T):
    """La diapositive du deck (23 septembre) : en haut, l'effort de l'État par habitant ; en dessous, chaque
    territoire par sa silhouette, dont la surface est proportionnelle au PIB par habitant. L'axe des silhouettes est
    verrouillé à l'échelle de l'axe horizontal : les formes gardent leurs proportions à toutes les largeurs."""
    F = lire("territoires_silhouettes.csv")
    ordre = list(dict.fromkeys(F.territoire))                       # du PIB par habitant le plus haut au plus bas
    D = T.set_index("territoire").loc[ordre]
    larg = F.groupby("territoire").x_px.agg(lambda s: s.max() - s.min()).max()
    k = 0.95 / larg                                                 # la plus large tient dans une colonne
    n = len(ordre)
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True, row_heights=[0.68, 0.32], vertical_spacing=0.02)
    c.barres(fig, list(range(n)), D.effort_hab_eur, c.BLEU, orientation="v", width=0.56,
             text=[f"<b>{fr(v, 0)} €</b>" for v in D.effort_hab_eur], textcolor=c.MARINE,
             name="effort de l'État par habitant (barre)", customdata=ordre,
             hover="<b>%{customdata}</b><br>effort de l'État : %{y:,.0f} € par habitant<extra></extra>")
    for i, t in enumerate(ordre):
        extreme = t in ("Mayotte", "Saint-Barthélemy")
        trait = c.VERT if extreme else c.BLEU_GRIS
        for j, (_p, P_) in enumerate(F[F.territoire == t].groupby("partie")):
            fig.add_trace(go.Scatter(
                x=i + P_.x_px * k, y=P_.y_px * k, mode="lines", fill="toself", line=dict(color=trait, width=1.6),
                fillcolor=c.teinte(trait, 0.45), hoveron="fills", hoverinfo="text",
                text=f"<b>{t}</b><br>PIB par habitant : {fr(D.loc[t, 'pib_hab_eur'], 0)} € "
                     f"({str(D.loc[t, 'annee_pib'])[:4]})",
                name="PIB par habitant (surface)", legendgroup="pib",
                showlegend=(i == 0 and j == 0)), row=2, col=1)
    fig.update_xaxes(range=[-0.6, n - 0.4], showgrid=False, showline=False, tickvals=list(range(n)),
                     ticktext=[f"{t} · <b>{fr(D.loc[t, 'pib_hab_eur'], 0)} €</b>" for t in ordre],
                     tickangle=-35, tickfont=dict(size=11, color=c.MARINE), row=2, col=1)
    fig.update_xaxes(showticklabels=False, showline=False, row=1, col=1)
    fig.update_yaxes(title="€ par habitant", range=[0, D.effort_hab_eur.max() * 1.18], showgrid=True,
                     tickformat=",d", ticksuffix=" €",
                     gridcolor=c.GRILLE, nticks=4, row=1, col=1)
    fig.update_yaxes(scaleanchor="x2", scaleratio=1, range=[-0.5, 0.5], visible=False, row=2, col=1)
    fig.update_layout(height=600, margin=dict(r=10, t=40, b=10),
                      legend=dict(orientation="h", y=1.02, yanchor="bottom", x=0))
    st.plotly_chart(fig, width="stretch", config=c.CONFIG)


entete("Écran 6 · Les inégalités territoriales",
       "Quelles inégalités le fonctionnement actuel produit-il, territoire par territoire ?",
       "Pauvreté, prix, emploi, santé, éducation : les réalités de chaque territoire, comparées à la moyenne nationale.")
glossaire(["seuil de pauvreté national", "NEET", "indice de Gini", "PIB par habitant"])

DROM = ["Guadeloupe", "Martinique", "Guyane", "La Réunion", "Mayotte"]
alim = [val(3, x) for x in DROM]
pib = E.set_index("territoire").pib_hab_eur
chiffres_cles()
# pauvreté, vie chère, santé (colonne Décision) ; l'environnement et le climat viendront des chiffres du CLSE
mi = {x: val(9, x) for x in DROM}
t = st.columns(3)
tuile(t[0], f"{fr(val(1, 'Mayotte'), 0)} %", f"de la population de Mayotte sous le seuil de pauvreté national "
      f"({millesime(1, 'Mayotte')}), contre {fr(val(1, 'France (réf.)'))} % en France", "orange")
tuile(t[1], f"+{fr(min(alim), 0)} à +{fr(max(alim), 0)} %", f"de prix alimentaires dans les départements d'outre-mer "
      f"par rapport à l'Hexagone ({millesime(3, 'Mayotte')})")
tuile(t[2], f"{fr(min(mi.values()))} à {fr(max(mi.values()))} ‰", f"de mortalité infantile dans les départements "
      f"d'outre-mer ({millesime(9, 'Mayotte')}), contre {fr(val(9, 'France (réf.)'))} ‰ en France", "bleugris")
st.markdown("")

noms = I.drop_duplicates("num").set_index("num")       # la liste des indicateurs, pour le tableau par territoire

# ───────────────────────────────────────── 1 · un territoire, tous les indicateurs
st.markdown("### Un territoire, tous ses indicateurs")
FT = lire("fiche_territoriale.csv")
terrs = [t for t in dict.fromkeys(I[(I.reference == "non") & I.valeur.notna()].territoire)
         if "/" not in t and t not in ("COM", "Ensemble outre-mer")]
terrs += [t for t in dict.fromkeys(FT.territoire) if t not in terrs]
choix = st.selectbox("Territoire", terrs, label_visibility="collapsed")
F = FT[FT.territoire == choix]
if len(F):
    # la fiche territoriale tenue par le CLSE (onglet SAISIE_Fiche_territoriale de la base) : onze rubriques,
    # chapitres 4.1 à 4.11 du rapport
    st.dataframe(pd.DataFrame({
        "Rubrique": F.rubrique_num.astype(str) + " · " + F.rubrique, "Indicateur": F.indicateur.fillna(""),
        "Valeur": [valeur_fiche(v, u, n_) for v, u, n_ in zip(F.valeur, F.unite, F.nd)],
        "Année": ["" if pd.isna(x) else str(int(x)) if isinstance(x, float) else str(x) for x in F.annee],
        "Source": F.source.fillna("")}),
        hide_index=True, width="stretch")
    pied("Fiche territoriale du CLSE : " + " ; ".join(dict.fromkeys(F.source.dropna())), renvoi=RENVOI)
else:
    lignes = []
    for n, r in noms.iterrows():
        x = I[(I.num == n) & (I.territoire == choix)]
        f_ = I[(I.num == n) & (I.reference == "oui")]
        if x.empty or pd.isna(x.valeur.iloc[0]):
            continue
        xv, fv = x.valeur.iloc[0], (f_.valeur.iloc[0] if len(f_) else None)
        lignes.append({"Indicateur": f"{r.indicateur} ({r.unite})",
                       choix: f"{x.marque.iloc[0] if isinstance(x.marque.iloc[0], str) else ''}{fr(xv, 2 if n == 13 else 1)}",
                       "France": fr(fv, 2 if n == 13 else 1) if fv is not None else "—",
                       "Écart": (f"× {fr(xv / fv, 1)}" if fv else "—"),
                       "Année": str(x.millesime.iloc[0]),
                       "Comparable": "oui" if x.comparable.iloc[0] == "O" else "non"})
    st.dataframe(pd.DataFrame(lignes), hide_index=True, width="stretch")
    st.caption("« Écart » : la valeur du territoire divisée par la moyenne nationale. Au-dessus de 1, le territoire est "
               "plus haut que la moyenne — ce qui est un retard pour la pauvreté ou le chômage, une avance pour la "
               "densité de médecins ou l'accueil de la petite enfance.")
    pied("Socle « chiffres clés » de la Partie IV : Sénat, commission d'enquête sur les inégalités systémiques outre-mer "
         "(2026), d'après INSEE, DEPP, DGS, DREES, CNAF, Assurance maladie, ISEE, ISPF, STSEE", renvoi=RENVOI)

st.markdown("##### Télécharger")
b = st.columns(3)
telecharger(b[0], "Données · les indicateurs par territoire", "territoires_indicateurs.csv")
