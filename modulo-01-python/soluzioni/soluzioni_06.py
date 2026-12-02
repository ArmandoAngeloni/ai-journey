"""Soluzioni Lezione 6 - guardale solo dopo averci provato!
(L'esercizio 5 e' nel file strumenti_ai.py in questa stessa cartella.)"""
import math
import random
from collections import Counter
from pathlib import Path


def sigmoide(x):
    return round(1 / (1 + math.exp(-x)), 4)


def parole_frequenti(testo, n):
    return Counter(testo.lower().split()).most_common(n)


def dividi_dataset(dati, quota_test, seed):
    random.seed(seed)
    copia = dati.copy()
    random.shuffle(copia)
    n_test = int(len(copia) * quota_test)
    return copia[n_test:], copia[:n_test]


def trova_file(cartella, estensione):
    nomi = []
    for f in Path(cartella).glob("*" + estensione):
        nomi.append(f.name)
    return sorted(nomi)


def prodotto_scalare(a, b):
    import numpy as np     # in un progetto vero andrebbe in cima al file
    return float(np.dot(a, b))


# ---------------------------------------------------------------
# TEST AUTOMATICI - non modificare sotto questa riga
# ---------------------------------------------------------------
def _verifica():
    import contextlib
    import importlib.util
    import io
    import os
    import subprocess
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

    def es3():
        dati = list(range(10))
        train, test = dividi_dataset(dati, 0.2, seed=42)
        train2, test2 = dividi_dataset(dati, 0.2, seed=42)
        return (len(train), len(test),
                sorted(train + test) == list(range(10)),   # nessun elemento perso
                dati == list(range(10)),                   # originale intatto
                (train, test) == (train2, test2),          # stesso seed = stesso risultato
                test + train != list(range(10)))           # è stato mescolato

    def es4():
        cartella = tempfile.mkdtemp()
        for nome in ["c.csv", "a.csv", "b.txt"]:
            with open(os.path.join(cartella, nome), "w", encoding="utf-8") as f:
                f.write("x")
        return (trova_file(cartella, ".csv"), trova_file(cartella, ".json"))

    def es5():
        cartella = os.path.dirname(os.path.abspath(__file__))
        percorso = os.path.join(cartella, "strumenti_ai.py")
        if not os.path.exists(percorso):
            return "file strumenti_ai.py non trovato in " + cartella
        spec = importlib.util.spec_from_file_location("strumenti_ai", percorso)
        modulo = importlib.util.module_from_spec(spec)
        stampato = io.StringIO()
        with contextlib.redirect_stdout(stampato):
            spec.loader.exec_module(modulo)
        diretto = subprocess.run([sys.executable, percorso], capture_output=True,
                                 text=True, encoding="utf-8", errors="replace")
        return (modulo.stima_token("Ciao a tutti"),
                modulo.accuratezza([1, 0, 1, 1], [1, 0, 0, 1]),
                modulo.accuratezza([], []),
                errore(lambda: modulo.accuratezza([1, 2], [1])),
                "import silenzioso" if stampato.getvalue() == "" else "import STAMPA qualcosa",
                "esecuzione diretta stampa" if diretto.stdout.strip() else "esecuzione diretta NON stampa")

    casi = [
        ("Esercizio 1", lambda: sigmoide(0), 0.5),
        ("Esercizio 1", lambda: sigmoide(2), 0.8808),
        ("Esercizio 1", lambda: sigmoide(-2), 0.1192),
        ("Esercizio 2", lambda: parole_frequenti("il gatto e il cane e il topo", 2), [("il", 3), ("e", 2)]),
        ("Esercizio 2", lambda: parole_frequenti("AI ai Ai", 1), [("ai", 3)]),
        ("Esercizio 2", lambda: parole_frequenti("", 3), []),
        ("Esercizio 3", es3, (8, 2, True, True, True, True)),
        ("Esercizio 4", es4, (["a.csv", "c.csv"], [])),
        ("Esercizio 5", es5, (3, 0.75, 0.0, "ValueError", "import silenzioso", "esecuzione diretta stampa")),
        ("Esercizio 6", lambda: prodotto_scalare([1, 2, 3], [4, 5, 6]), 32.0),
        ("Esercizio 6", lambda: errore(lambda: prodotto_scalare([1, 2, 3], [4, 5])), "ValueError"),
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
