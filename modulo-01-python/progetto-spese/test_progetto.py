"""
Test automatici del progetto Gestore spese - NON modificare questo file.
Esegui (dalla cartella progetto-spese):   python test_progetto.py
"""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
from datetime import date

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# La cartella da testare: quella di questo file (o quella passata come argomento)
CARTELLA = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
OGGI = date.today().isoformat()


def carica_modulo():
    spec = importlib.util.spec_from_file_location("spese", os.path.join(CARTELLA, "spese.py"))
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def errore(f):
    try:
        f()
        return "nessun errore"
    except Exception as e:
        return type(e).__name__


def nuova_cartella():
    return tempfile.mkdtemp()


def esegui(cartella, *argomenti):
    """Lancia main.py come farebbe l'utente e restituisce (stdout, stderr)."""
    ambiente = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
    r = subprocess.run([sys.executable, os.path.join(CARTELLA, "main.py"), *argomenti],
                       cwd=cartella, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=ambiente, timeout=30)
    return r.stdout.strip(), r.stderr.strip()


def righe(testo):
    return [r.strip() for r in testo.splitlines() if r.strip()]


# ---------------- Passo 1: Spesa ----------------
def p1_attributi():
    s = sp.Spesa(12.5, "  Cibo ", "pizza", "2026-12-02")
    return (s.importo, s.categoria, s.descrizione, s.data)


def p1_str():
    return str(sp.Spesa(12.5, "cibo", "pizza", "2026-12-02"))


def p1_dict():
    s = sp.Spesa(3, "bar", "caffè", "2026-12-01")
    d = s.to_dict()
    s2 = sp.Spesa.da_dict(d)
    return (d, type(s2).__name__, s2.to_dict() == d)


def p1_oggi():
    return sp.Spesa(5, "varie").data


# ---------------- Passo 2: GestoreSpese in memoria ----------------
def gestore_di_prova():
    g = sp.GestoreSpese(os.path.join(nuova_cartella(), "prova.json"))
    r = g.aggiungi(12.5, "cibo", "pizza", "2026-12-02")
    g.aggiungi(35, "trasporti", "bus", "2026-12-05")
    g.aggiungi(7.25, "Cibo", "bar", "2026-11-30")
    return g, r


def p2_base():
    g, r = gestore_di_prova()
    return (type(r).__name__, len(g), g.totale(), g.totale("cibo"), g.totale("casa") == 0)


def p2_categorie():
    g, _ = gestore_di_prova()
    return g.per_categoria()


def p2_mese():
    g, _ = gestore_di_prova()
    return ([s.descrizione for s in g.del_mese("2026-12")], g.del_mese("2025-01"))


# ---------------- Passo 3: salvare e caricare ----------------
def p3_persistenza():
    p = os.path.join(nuova_cartella(), "spese.json")
    g = sp.GestoreSpese(p)
    vuoto = len(g)
    g.aggiungi(2.5, "bar", "caffè", "2026-12-01")
    g.aggiungi(40, "casa", "bolletta", "2026-12-03")
    esiste = os.path.exists(p)
    with open(p, encoding="utf-8") as f:
        leggibile = "caffè" in f.read()
    g2 = sp.GestoreSpese(p)
    return (vuoto, esiste, leggibile, len(g2), g2.totale(), str(g2.del_mese("2026-12")[0]))


def p3_rotto():
    p = os.path.join(nuova_cartella(), "spese_rotte.json")
    with open(p, "w", encoding="utf-8") as f:
        f.write('[{"importo": 3, "categ')
    try:
        sp.GestoreSpese(p)
        return "nessun errore con un JSON rotto"
    except ValueError as e:
        return ("ValueError", "spese_rotte.json" in str(e))
    except Exception as e:
        return type(e).__name__


# ---------------- Passo 4: main.py ----------------
def p4_flusso():
    c = nuova_cartella()
    out1, _ = esegui(c, "aggiungi", "12.50", "cibo", "pizza", "con", "amici")
    esegui(c, "aggiungi", "35", "trasporti", "bus")
    elenco, _ = esegui(c, "elenco")
    totale, _ = esegui(c, "totale")
    tot_cibo, _ = esegui(c, "totale", "cibo")
    categorie, _ = esegui(c, "categorie")
    mese, _ = esegui(c, "mese", OGGI[:7])
    mese_vuoto, _ = esegui(c, "mese", "1999-01")
    return (out1,
            [r[:3] for r in righe(elenco)],
            totale,
            tot_cibo,
            righe(categorie),
            righe(mese)[-1:],
            righe(mese_vuoto)[-1:],
            os.path.exists(os.path.join(c, "spese.json")))


def p4_vuoto_e_aiuto():
    c = nuova_cartella()
    elenco, _ = esegui(c, "elenco")
    senza, _ = esegui(c)
    sconosciuto, _ = esegui(c, "boh")
    return (elenco, "Uso" in senza, "Uso" in sconosciuto)


# ---------------- Passo 5: a prova di errore ----------------
def p5_errori():
    c = nuova_cartella()
    risultati = []
    for argomenti, atteso in [(["aggiungi", "abc", "cibo"], "Errore: importo non valido"),
                              (["aggiungi", "-5", "cibo"], "Errore: importo non valido"),
                              (["aggiungi", "10"], "Uso"),
                              (["mese"], "Uso")]:
        out, err = esegui(c, *argomenti)
        if "Traceback" in err:
            risultati.append(f"{' '.join(argomenti)}: CRASH -> {err.splitlines()[-1]}")
        else:
            risultati.append(atteso in out)
    elenco, _ = esegui(c, "elenco")
    risultati.append(elenco)     # nessuna spesa sbagliata deve essere stata salvata
    return risultati


casi = [
    ("Passo 1", p1_attributi, (12.5, "cibo", "pizza", "2026-12-02")),
    ("Passo 1", p1_str, "2026-12-02 | cibo | 12.50 € | pizza"),
    ("Passo 1", p1_dict, ({"importo": 3, "categoria": "bar", "descrizione": "caffè", "data": "2026-12-01"},
                          "Spesa", True)),
    ("Passo 1", p1_oggi, OGGI),
    ("Passo 1", lambda: errore(lambda: sp.Spesa(0, "cibo")), "ValueError"),
    ("Passo 1", lambda: errore(lambda: sp.Spesa(-3, "cibo")), "ValueError"),
    ("Passo 2", p2_base, ("Spesa", 3, 54.75, 19.75, True)),
    ("Passo 2", p2_categorie, {"cibo": 19.75, "trasporti": 35}),
    ("Passo 2", p2_mese, (["pizza", "bus"], [])),
    ("Passo 3", p3_persistenza, (0, True, True, 2, 42.5, "2026-12-01 | bar | 2.50 € | caffè")),
    ("Passo 3", p3_rotto, ("ValueError", True)),
    ("Passo 4", p4_flusso, (f"Aggiunta: {OGGI} | cibo | 12.50 € | pizza con amici",
                            ["1. ", "2. "],
                            "Totale: 47.50 €",
                            "Totale cibo: 12.50 €",
                            ["cibo: 12.50 €", "trasporti: 35.00 €"],
                            ["Totale: 47.50 €"],
                            ["Totale: 0.00 €"],
                            True)),
    ("Passo 4", p4_vuoto_e_aiuto, ("Nessuna spesa.", True, True)),
    ("Passo 5", p5_errori, [True, True, True, True, "Nessuna spesa."]),
]

try:
    sp = carica_modulo()
except Exception as e:
    print(f"⚠️  spese.py non si carica: {e!r}\n")
    sp = None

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
        print(f"❌ {nome}:\n   atteso   {atteso!r}\n   ottenuto {ottenuto!r}")
    else:
        print(f"✅ {nome}")
print(f"\nRisultato: {len(nomi) - len(falliti)}/{len(nomi)} passi completati")
