#!/usr/bin/env python3
"""Help texts after "TimeCoins follow the size of the table" (Gabriele 2026-12-21, PR #585): Guides, FAQ and the
TimeCoins page no longer say a fixed 8. One TimeCoin per person at the table, yourself included.
Plain text replacement in EN/IT/ES (Greek is paused: its old lines stay, unused while languages are dormant).
Usage: python3 coins-by-size/patch_help.py   (idempotent; run on built pages after help-preserve/, before fouc/)."""
import glob
PAIRS = [
 # Guides, step "Rate and award"
 ("award your 8 TimeCoins to the people who inspired you", "award your TimeCoins to the people who inspired you"),
 ("assegna i tuoi 8 TimeCoins a chi ti ha ispirato", "assegna i tuoi TimeCoins a chi ti ha ispirato"),
 ("da tus 8 TimeCoins a quien te inspiró", "da tus TimeCoins a quien te inspiró"),
 # Guides, TimeCoins
 ("you get 8 TimeCoins to award. Split", "you get one TimeCoin to award for each person at the table, yourself included. Split"),
 ("ricevi 8 TimeCoins da assegnare. Dividili", "ricevi un TimeCoin da assegnare per ogni persona al tavolo, te compreso. Dividili"),
 ("recibes 8 TimeCoins para dar. Repártelos", "recibes un TimeCoin para dar por cada persona de la mesa, contándote a ti. Repártelos"),
 # TimeCoins page
 ("when it ends you get 8 TimeCoins to award to the people", "when it ends you get one TimeCoin per person at the table to award to the people"),
 ("alla fine ricevi 8 TimeCoins da assegnare a chi", "alla fine ricevi un TimeCoin per ogni persona al tavolo da assegnare a chi"),
 ("recibes 8 TimeCoins para dar a quienes", "recibes un TimeCoin por cada persona de la mesa para dar a quienes"),
 ("Each table finished creates 8 coins per person", "Each table finished gives everyone one coin per person at the table"),
 ("Ogni tavolo concluso crea 8 monete a persona", "Ogni tavolo concluso dà a ciascuno una moneta per ogni persona al tavolo"),
 ("Cada mesa terminada crea 8 monedas por persona", "Cada mesa terminada da a cada uno una moneda por cada persona de la mesa"),
 # Guides heading
 ("8 coins after every table", "Coins after every table"),
 ("8 monete dopo ogni tavolo", "Monete dopo ogni tavolo"),
 ("8 monedas después de cada mesa", "Monedas después de cada mesa"),
 # FAQ
 ("The 8 coins you get to award after a table expire", "The coins you get to award after a table expire"),
 ("Le 8 monete da assegnare dopo un tavolo", "Le monete da assegnare dopo un tavolo"),
 ("Las 8 monedas para dar después de una mesa", "Las monedas para dar después de una mesa"),
]
FILES = sorted(set(glob.glob("**/*.html", recursive=True) + ["help/dict-help.txt", "timecoins/dict-coins.txt"]))
for F in FILES:
    s = open(F, encoding="utf-8").read(); t = s
    for a, b in PAIRS: t = t.replace(a, b)
    if t != s:
        open(F, "w", encoding="utf-8").write(t); print("coins-help:", F)
