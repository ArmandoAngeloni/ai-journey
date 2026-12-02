"""
Lezione 6 - Esercizi: moduli, pacchetti e pip
Completa ogni funzione sostituendo `pass` con il tuo codice.
Questa volta gli import li scrivi TU, qui sotto.
Poi esegui:  python modulo-01-python\\esercizi_06.py
"""
# Scrivi qui gli import che ti servono (math, Counter, random, Path...)
import math
from collections import Counter
import random
from pathlib import Path
import strumenti_ai
import numpy as np
# Esercizio 1  (import math: la funzione sigmoide)
# La sigmoide trasforma qualsiasi numero in una probabilità tra 0 e 1.
# È il cuore della regressione logistica e dei neuroni artificiali.
#   sigmoide(x) = 1 / (1 + e^(-x))       (e^y in Python: math.exp(y))
# Arrotonda a 4 decimali.
# Esempio: sigmoide(0) -> 0.5 ; sigmoide(2) -> 0.8808
def sigmoide(x):
    return round(1 / (1 + math.exp(-x)), 4)


# Esercizio 2  (from collections import Counter)
# Restituisci le `n` parole più frequenti del testo (in minuscolo),
# come lista di tuple (parola, conteggio). Usa Counter e .most_common().
# Esempio: parole_frequenti("il gatto e il cane e il topo", 2)
#          -> [("il", 3), ("e", 2)]
def parole_frequenti(testo, n):
    return Counter(testo.lower().split()).most_common(n)


# Esercizio 3  (import random: train/test split, il primo passo di ogni progetto ML)
# Dividi `dati` in due liste: train e test.
#   1. fissa il seme con random.seed(seed)
#   2. mescola una COPIA dei dati (la lista originale NON va modificata!)
#   3. i primi int(len(dati) * quota_test) elementi vanno nel test, il resto nel train
# Restituisci la tupla (train, test).
# Esempio: 10 elementi, quota_test=0.2 -> train di 8, test di 2
def dividi_dataset(dati, quota_test, seed):
    cp_dati = dati.copy()
    n_test = int(len(dati) * quota_test)
    random.seed(seed)
    random.shuffle(cp_dati)
    test = cp_dati[:n_test]
    train = cp_dati[n_test:]
    return train, test

    


# Esercizio 4  (from pathlib import Path)
# Restituisci la lista ORDINATA dei NOMI (solo il nome, non il percorso)
# dei file della cartella che finiscono con `estensione`.
# Esempio: cartella con a.csv, b.txt, c.csv ; estensione ".csv"
#          -> ["a.csv", "c.csv"]
def trova_file(cartella, estensione):
    names = []
    for f in Path(cartella).iterdir():
        if f.is_file() and f.name.endswith(estensione):
            names.append(f.name)
    return sorted(names)        



# Esercizio 5  (il TUO modulo)
# Crea un NUOVO file  modulo-01-python\strumenti_ai.py  con:
#   - stima_token(testo)              -> len(testo) // 4
#   - accuratezza(previsioni, etichette)
#       -> come nella Lezione 4: ValueError se le lunghezze sono diverse,
#          0.0 se le liste sono vuote, altrimenti giuste/totale arrotondato a 2 decimali
#   - un blocco  if __name__ == "__main__":  che stampa una prova delle due funzioni.
# Il test controlla che:
#   - `import strumenti_ai` funzioni e NON stampi niente
#   - `python strumenti_ai.py` stampi qualcosa
# (Non c'è niente da scrivere in questo file per l'esercizio 5.)


# Esercizio 6 ⭐  (pip install: la tua prima libreria esterna)
# 1. Attiva il venv:       .venv\Scripts\Activate.ps1
# 2. Installa numpy:       pip install numpy
# 3. Restituisci il PRODOTTO SCALARE di due liste usando numpy.dot(),
#    convertito in float.
# Esempio: prodotto_scalare([1, 2, 3], [4, 5, 6]) -> 32.0   (1*4 + 2*5 + 3*6)
# Nota: numpy dà errore da solo se le liste hanno lunghezze diverse.
def prodotto_scalare(a, b):
    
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
