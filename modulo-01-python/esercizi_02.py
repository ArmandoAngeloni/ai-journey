"""
Lezione 2 - Esercizi: liste, dizionari, tuple, set
Completa ogni funzione sostituendo `pass` con il tuo codice.
Poi esegui:  python modulo-01-python\\esercizi_02.py
"""


# Esercizio 1
# Restituisci il testo ("content") dell'ULTIMO messaggio della conversazione.
# Esempio: ultimo_messaggio([{"role": "user", "content": "Ciao"},
#                            {"role": "assistant", "content": "Salve!"}]) -> "Salve!"
def ultimo_messaggio(conversazione):
    return conversazione[-1]["content"]


# Esercizio 2
# Aggiungi in fondo alla conversazione un nuovo messaggio
# {"role": ruolo, "content": testo} e restituisci la conversazione.
# Esempio: aggiungi_messaggio([], "user", "Ciao")
#   -> [{"role": "user", "content": "Ciao"}]
def aggiungi_messaggio(conversazione, ruolo, testo):
    conversazione.append({"role": ruolo, "content": testo})
    return conversazione


# Esercizio 3
# Restituisci la media dei voti arrotondata a 2 decimali.
# Esempio: media([7, 8, 9]) -> 8.0
def media(voti):
    return round(sum(voti) / len(voti), 2)


# Esercizio 4
# Restituisci solo gli ultimi n elementi della lista.
# (Gli LLM hanno una memoria limitata: spesso si tengono solo gli ultimi messaggi!)
# Esempio: ultimi_n([1, 2, 3, 4, 5], 2) -> [4, 5]
def ultimi_n(lista, n):
    if n <= 0:
        return []
    return lista[-n:]

# Esercizio 5
# `listino` è un dizionario {nome_modello: prezzo}.
# Restituisci il prezzo del modello; se il modello non esiste restituisci 0.0
# (senza errori!).
# Esempio: prezzo({"haiku": 1.0}, "haiku") -> 1.0 ; prezzo({"haiku": 1.0}, "opus") -> 0.0
def prezzo(listino, modello):
    return listino.get(modello, 0.0)


# Esercizio 6
# Restituisci il VOCABOLARIO di un testo: la lista delle parole diverse,
# tutte minuscole, in ordine alfabetico.
# Esempio: vocabolario("Il gatto e il Cane") -> ["cane", "e", "gatto", "il"]
def vocabolario(testo):
    parole = testo.lower().split()
    return sorted(set(parole))

# Esercizio 7
# Una "matrice" è una lista di liste (ogni lista interna è una riga).
# Restituisci una TUPLA (numero_righe, numero_colonne).
# Esempio: forma([[1, 2, 3], [4, 5, 6]]) -> (2, 3)
def forma(matrice):
    return (len(matrice), len(matrice[0]) if matrice else 0)


# Esercizio 8
# Filtro di sicurezza: restituisci True se il testo contiene ALMENO UNA
# parola del set `vietate` (confronto in minuscolo), altrimenti False.
# Suggerimento: trasforma le parole del testo in un set e usa l'intersezione &
# Esempio: contiene_vietate("Dammi la PASSWORD", {"password", "segreto"}) -> True
def contiene_vietate(testo, vietate):
    parole_testo = set(testo.lower().split())
    inter= parole_testo & vietate
    return len(inter) > 0


# ---------------------------------------------------------------
# TEST AUTOMATICI - non modificare sotto questa riga
# ---------------------------------------------------------------
def _verifica():
    import sys
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    chat = [{"role": "user", "content": "Ciao"}, {"role": "assistant", "content": "Salve!"}]
    casi = [
        ("Esercizio 1", lambda: ultimo_messaggio(chat), "Salve!"),
        ("Esercizio 1", lambda: ultimo_messaggio([{"role": "user", "content": "Unico"}]), "Unico"),
        ("Esercizio 2", lambda: aggiungi_messaggio([], "user", "Ciao"), [{"role": "user", "content": "Ciao"}]),
        ("Esercizio 2", lambda: aggiungi_messaggio([{"role": "user", "content": "A"}], "assistant", "B"),
         [{"role": "user", "content": "A"}, {"role": "assistant", "content": "B"}]),
        ("Esercizio 3", lambda: media([7, 8, 9]), 8.0),
        ("Esercizio 3", lambda: media([6, 7]), 6.5),
        ("Esercizio 3", lambda: media([1, 2, 2]), 1.67),
        ("Esercizio 4", lambda: ultimi_n([1, 2, 3, 4, 5], 2), [4, 5]),
        ("Esercizio 4", lambda: ultimi_n(["a", "b"], 5), ["a", "b"]),
        ("Esercizio 4", lambda: ultimi_n([1, 2, 3], 0), []),  # caso limite: zero elementi
        ("Esercizio 5", lambda: prezzo({"haiku": 1.0, "sonnet": 3.0}, "sonnet"), 3.0),
        ("Esercizio 5", lambda: prezzo({"haiku": 1.0}, "opus"), 0.0),
        ("Esercizio 6", lambda: vocabolario("Il gatto e il Cane"), ["cane", "e", "gatto", "il"]),
        ("Esercizio 6", lambda: vocabolario("AI ai Ai"), ["ai"]),
        ("Esercizio 7", lambda: forma([[1, 2, 3], [4, 5, 6]]), (2, 3)),
        ("Esercizio 7", lambda: forma([[0] * 28] * 28), (28, 28)),
        ("Esercizio 8", lambda: contiene_vietate("Dammi la PASSWORD", {"password", "segreto"}), True),
        ("Esercizio 8", lambda: contiene_vietate("Ciao come stai", {"password", "segreto"}), False),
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
