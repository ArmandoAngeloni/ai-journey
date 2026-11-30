"""Soluzioni Lezione 4 - guardale solo dopo averci provato!"""
import csv
import json


def accuratezza_sicura(previsioni, etichette):
    if len(previsioni) != len(etichette):
        raise ValueError("lunghezze diverse")
    if len(previsioni) == 0:
        return 0.0
    giuste = 0
    for prev, vero in zip(previsioni, etichette):
        if prev == vero:
            giuste += 1
    return round(giuste / len(previsioni), 2)


def conta_righe(percorso):
    conteggio = 0
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            if riga.strip():
                conteggio += 1
    return conteggio


def salva_conversazione(percorso, conversazione):
    with open(percorso, "w", encoding="utf-8") as f:
        json.dump(conversazione, f, ensure_ascii=False, indent=2)


def carica_conversazione(percorso):
    try:
        with open(percorso, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def leggi_csv(percorso):
    with open(percorso, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def converti_numero(testo):
    try:
        return float(testo)
    except ValueError:
        return None


def leggi_risposta_llm(risposta):
    try:
        return json.loads(risposta)
    except json.JSONDecodeError:
        return {"errore": "JSON non valido"}


def valuta_modello(percorso_csv):
    righe = leggi_csv(percorso_csv)
    previsioni = []
    etichette = []
    for riga in righe:
        previsioni.append(riga["previsione"])
        etichette.append(riga["etichetta"])
    return accuratezza_sicura(previsioni, etichette)
