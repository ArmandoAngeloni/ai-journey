"""
Lezione 4 - Esercizi: file, JSON ed eccezioni
Completa ogni funzione sostituendo `pass` con il tuo codice.
Poi esegui:  python modulo-01-python\\esercizi_04.py
"""
import csv
import json


# Esercizio 1  (raise: sistemiamo il bug di zip!)
# Come l'accuratezza della Lezione 3, ma:
#   - se le liste hanno lunghezze diverse -> raise ValueError("lunghezze diverse")
#   - se sono vuote -> 0.0
# Esempio: accuratezza_sicura([1, 2, 3], [1, 2]) -> 💥 ValueError
def accuratezza_sicura(previsioni, etichette):
    if len(previsioni) != len(etichette):
        raise ValueError("lunghezze diverse")
    elif not previsioni:
        return 0.0
     
    corrette = sum(1 for p, e in zip(previsioni, etichette) if p == e)
    totale = len(previsioni)
    return round(corrette / totale, 2)
    


# Esercizio 2  (leggere un file di testo)
# Restituisci il numero di righe NON vuote del file
# (una riga con solo spazi conta come vuota).
# Ricorda: encoding="utf-8"
def conta_righe(percorso):
    contatore = 0
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            if riga.strip() != "":
                contatore += 1
    return contatore


# Esercizio 3a  (scrivere JSON)
# Salva la conversazione (lista di dizionari) nel file in formato JSON,
# con ensure_ascii=False e indent=2. Non deve restituire nulla.
def salva_conversazione(percorso, conversazione):
    with open(percorso, "w", encoding="utf-8") as f:
        json.dump(conversazione, f, ensure_ascii=False, indent=2)
    


# Esercizio 3b  (leggere JSON + try/except)
# Carica e restituisci la conversazione dal file JSON.
# Se il file NON esiste, restituisci una lista vuota [] (senza crashare).
def carica_conversazione(percorso):
    try:
        with open(percorso, encoding="utf-8") as f:
            dati = json.load(f)
        return dati
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        raise ValueError("JSON non valido")


# Esercizio 4  (leggere un CSV)
# Restituisci le righe del CSV come lista di dizionari (usa csv.DictReader).
# Esempio: file "testo,etichetta\nCiao,positivo\n"
#   -> [{"testo": "Ciao", "etichetta": "positivo"}]
def leggi_csv(percorso):
    with open(percorso, encoding="utf-8", newline="") as f:
        righe = list(csv.DictReader(f))
    return righe


# Esercizio 5  (try/except ValueError)
# Converti una stringa in float. Se non è un numero valido restituisci None.
# Esempio: converti_numero("3.5") -> 3.5 ; converti_numero("abc") -> None
def converti_numero(testo):
    try:
        return float(testo)
    except ValueError:
        return None 
    


# Esercizio 6  (il caso reale: parsing della risposta di un LLM)
# Prova a interpretare `risposta` come JSON con json.loads().
# Se non è JSON valido restituisci {"errore": "JSON non valido"}.
# Esempio: leggi_risposta_llm('{"sentiment": "positivo"}') -> {"sentiment": "positivo"}
#          leggi_risposta_llm('Ecco: {"sentiment": ...')   -> {"errore": "JSON non valido"}
def leggi_risposta_llm(risposta):
    try:
        return json.loads(risposta)
    except json.JSONDecodeError:
        return {"errore": "JSON non valido"}


# Esercizio 7 ⭐  (mettere tutto insieme)
# Il file CSV ha le colonne "previsione" ed "etichetta".
# Restituisci l'accuratezza del modello sul file, RIUSANDO leggi_csv()
# e accuratezza_sicura().
# Esempio: CSV con 4 righe di cui 3 giuste -> 0.75
def valuta_modello(percorso_csv):
    righe = leggi_csv(percorso_csv)
    previsioni = []
    etichette = []
    for riga in righe:

        previsioni.append(riga["previsione"])
        etichette.append(riga["etichetta"])
    return accuratezza_sicura(previsioni,etichette)


# ---------------------------------------------------------------
# TEST AUTOMATICI - non modificare sotto questa riga
# ---------------------------------------------------------------
def _verifica():
    import os
    import sys
    import tempfile
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    def errore(f):
        try:
            f()
            return "nessun errore"
        except Exception as e:
            return type(e).__name__

    cartella = tempfile.mkdtemp()
    p = lambda nome: os.path.join(cartella, nome)

    with open(p("righe.txt"), "w", encoding="utf-8") as f:
        f.write("prima riga\n\n   \nseconda è qui\nterza\n")
    with open(p("dataset.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("testo,etichetta\nAdoro questo prodotto,positivo\nPessimo servizio,negativo\n")
    with open(p("previsioni.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("previsione,etichetta\ngatto,gatto\ncane,cane\ngatto,cane\ngatto,gatto\n")

    chat = [{"role": "user", "content": "Perché il cielo è blu?"},
            {"role": "assistant", "content": "Per la diffusione di Rayleigh."}]

    def prova_json():
        salva_conversazione(p("chat.json"), chat)
        with open(p("chat.json"), encoding="utf-8") as f:
            grezzo = f.read()
        if "Perché" not in grezzo:
            return "file senza 'Perché' leggibile: hai usato ensure_ascii=False?"
        return carica_conversazione(p("chat.json"))

    casi = [
        ("Esercizio 1", lambda: errore(lambda: accuratezza_sicura([1, 2, 3], [1, 2])), "ValueError"),
        ("Esercizio 1", lambda: accuratezza_sicura([1, 0, 1, 1], [1, 0, 0, 1]), 0.75),
        ("Esercizio 1", lambda: accuratezza_sicura([], []), 0.0),
        ("Esercizio 2", lambda: conta_righe(p("righe.txt")), 3),
        ("Esercizio 3", prova_json, chat),
        ("Esercizio 3", lambda: carica_conversazione(p("non_esiste.json")), []),
        ("Esercizio 4", lambda: leggi_csv(p("dataset.csv")),
         [{"testo": "Adoro questo prodotto", "etichetta": "positivo"},
          {"testo": "Pessimo servizio", "etichetta": "negativo"}]),
        ("Esercizio 5", lambda: converti_numero("3.5"), 3.5),
        ("Esercizio 5", lambda: converti_numero("42"), 42.0),
        ("Esercizio 5", lambda: converti_numero("abc"), None),
        ("Esercizio 5", lambda: converti_numero("1,5"), None),
        ("Esercizio 6", lambda: leggi_risposta_llm('{"sentiment": "positivo"}'), {"sentiment": "positivo"}),
        ("Esercizio 6", lambda: leggi_risposta_llm('Ecco: {"sentiment": "positivo"}'), {"errore": "JSON non valido"}),
        ("Esercizio 6", lambda: leggi_risposta_llm('{"sentiment": "posit'), {"errore": "JSON non valido"}),
        ("Esercizio 7", lambda: valuta_modello(p("previsioni.csv")), 0.75),
    ]
    falliti = {}
    for nome, f, atteso in casi:
        try:
            ottenuto = f()
        except Exception as e:
            ottenuto = f"ERRORE: {e!r}"
        if (ottenuto != atteso or type(ottenuto) is not type(atteso)) and nome not in falliti:
            falliti[nome] = (atteso, ottenuto)
    nomi = list(dict.fromkeys(n for n, _, _ in casi))
    for nome in nomi:
        if nome in falliti:
            atteso, ottenuto = falliti[nome]
            print(f"❌ {nome}: atteso {atteso!r}, ottenuto {ottenuto!r}")
        else:
            print(f"✅ {nome}")
    print(f"\nRisultato: {len(nomi) - len(falliti)}/{len(nomi)} esercizi corretti")


if __name__ == "__main__":
    _verifica()
