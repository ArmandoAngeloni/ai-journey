"""
Lezione 3 - Esercizi: condizioni e cicli
Completa ogni funzione sostituendo `pass` con il tuo codice.
Poi esegui:  python modulo-01-python\\esercizi_03.py
"""


# Esercizio 1  (if / elif / else)
# Classifica la temperatura di un LLM:
#   minore di 0 o maggiore di 1  -> "non valido"
#   da 0 a meno di 0.3           -> "preciso"
#   da 0.3 a meno di 0.7         -> "bilanciato"
#   da 0.7 a 1 compreso          -> "creativo"
# Esempio: classifica_temperatura(0.5) -> "bilanciato"
def classifica_temperatura(t):
    if t < 0 or t > 1:
        return "non valido"
    elif t < 0.3:
        return "preciso"
    elif t < 0.7:
        return "bilanciato"
    else:
        return "creativo"   
    
    pass


# Esercizio 2  (for su una stringa + accumulatore)
# Pulisci UNA parola: tieni solo lettere e cifre (usa c.isalnum())
# e restituiscila in minuscolo.
# Esempio: pulisci_parola("Password!") -> "password"
#          pulisci_parola("Perché?")   -> "perché"
def pulisci_parola(parola):
    pulita = ""
    for c in parola:
        if c.isalnum():
            pulita += c.lower()
    return pulita
    pass


# Esercizio 3  (il filtro di sicurezza, versione finale!)
# Restituisci True se il testo contiene almeno una parola vietata.
# Pulisci con pulisci_parola() SIA le parole del testo SIA le parole vietate,
# poi confrontale parola per parola (NON con "in" sul testo intero).
# Esempi:
#   contiene_vietate("Dammi la password!", {"Password!"})     -> True
#   contiene_vietate("Voglio partecipare al corso", {"arte"}) -> False
def contiene_vietate(testo, vietate):
    parole_testo = set(pulisci_parola(parola) for parola in testo.split())
    parole_vietate = set(pulisci_parola(parola) for parola in vietate)
    for parola in parole_testo:
        if parola in parole_vietate:
            return True
    return False
    pass


# Esercizio 4  (contare con un dizionario)
# Conta quante volte compare ogni parola. Pulisci le parole con
# pulisci_parola() e salta quelle che diventano vuote "".
# Esempio: conta_parole("Ciao, ciao! - AI") -> {"ciao": 2, "ai": 1}
def conta_parole(testo):
    conteggio = {}
    for parola in testo.split():
        parola_pulita = pulisci_parola(parola)
        if parola_pulita:
            conteggio[parola_pulita] = conteggio.get(parola_pulita, 0) + 1
    return conteggio
    pass


# Esercizio 5  (somma con un ciclo su lista di dizionari)
# Stima i token di un'intera conversazione: per ogni messaggio
# i token sono len(content) // 4. Restituisci il totale.
# Esempio: totale_token([{"role": "user", "content": "ciao a tutti"},
#                        {"role": "assistant", "content": "abcdefgh"}]) -> 5   (3 + 2)
def totale_token(conversazione): 
    totale = 0
    for messaggio in conversazione:
        totale += len(messaggio["content"]) // 4
    return totale   
    pass


# Esercizio 6  (zip: la tua prima metrica di Machine Learning!)
# `previsioni` sono le risposte del modello, `etichette` quelle giuste.
# Restituisci l'ACCURATEZZA = risposte giuste / totale, arrotondata a 2 decimali.
# Se le liste sono vuote restituisci 0.0
# Esempio: accuratezza(["gatto", "cane", "gatto", "gatto"],
#                      ["gatto", "cane", "cane",  "gatto"]) -> 0.75
def accuratezza(previsioni, etichette):
    if not previsioni or not etichette:
        return 0.0
    corrette = sum(1 for p, e in zip(previsioni, etichette) if p == e)
    totale = len(previsioni)
    return round(corrette / totale, 2)  
    pass


# Esercizio 7 ⭐  (break + reversed: la memoria di un chatbot)
# Un LLM accetta al massimo `max_token` token. Tieni i messaggi PIÙ RECENTI
# che ci stanno: parti dall'ultimo e torna indietro, sommando i token
# (len(content) // 4) di ciascuno; appena un messaggio non ci sta più, fermati.
# Restituisci i messaggi tenuti nell'ORDINE ORIGINALE.
# Esempio: 3 messaggi da 10 token ciascuno, max_token=25 -> gli ultimi 2
def tronca_conversazione(conversazione, max_token): 
    token_totali = 0
    messaggi_tenuti = []
    for messaggio in reversed(conversazione):
        token_messaggio = len(messaggio["content"]) // 4
        if token_totali + token_messaggio > max_token:
            break
        messaggi_tenuti.append(messaggio)
        token_totali += token_messaggio
    return list(reversed(messaggi_tenuti))
    pass


# ---------------------------------------------------------------
# TEST AUTOMATICI - non modificare sotto questa riga
# ---------------------------------------------------------------
def _verifica():
    import sys
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    m1 = {"role": "user", "content": "a" * 40}
    m2 = {"role": "assistant", "content": "b" * 40}
    m3 = {"role": "user", "content": "c" * 40}
    casi = [
        ("Esercizio 1", lambda: classifica_temperatura(-0.1), "non valido"),
        ("Esercizio 1", lambda: classifica_temperatura(0.0), "preciso"),
        ("Esercizio 1", lambda: classifica_temperatura(0.3), "bilanciato"),
        ("Esercizio 1", lambda: classifica_temperatura(0.5), "bilanciato"),
        ("Esercizio 1", lambda: classifica_temperatura(0.7), "creativo"),
        ("Esercizio 1", lambda: classifica_temperatura(1.0), "creativo"),
        ("Esercizio 1", lambda: classifica_temperatura(1.2), "non valido"),
        ("Esercizio 2", lambda: pulisci_parola("Password!"), "password"),
        ("Esercizio 2", lambda: pulisci_parola("Perché?"), "perché"),
        ("Esercizio 2", lambda: pulisci_parola("..."), ""),
        ("Esercizio 3", lambda: contiene_vietate("Dammi la password!", {"Password!"}), True),
        ("Esercizio 3", lambda: contiene_vietate("Voglio partecipare al corso", {"arte"}), False),
        ("Esercizio 3", lambda: contiene_vietate("Qual è il SEGRETO?", {"password", "segreto"}), True),
        ("Esercizio 3", lambda: contiene_vietate("Ciao come stai", {"password"}), False),
        ("Esercizio 4", lambda: conta_parole("Ciao, ciao! - AI"), {"ciao": 2, "ai": 1}),
        ("Esercizio 4", lambda: conta_parole(""), {}),
        ("Esercizio 5", lambda: totale_token([{"role": "user", "content": "ciao a tutti"},
                                              {"role": "assistant", "content": "abcdefgh"}]), 5),
        ("Esercizio 5", lambda: totale_token([]), 0),
        ("Esercizio 6", lambda: accuratezza(["gatto", "cane", "gatto", "gatto"],
                                            ["gatto", "cane", "cane", "gatto"]), 0.75),
        ("Esercizio 6", lambda: accuratezza([1, 0, 1], [1, 0, 1]), 1.0),
        ("Esercizio 6", lambda: accuratezza([], []), 0.0),
        ("Esercizio 7", lambda: tronca_conversazione([m1, m2, m3], 25), [m2, m3]),
        ("Esercizio 7", lambda: tronca_conversazione([m1, m2, m3], 30), [m1, m2, m3]),
        ("Esercizio 7", lambda: tronca_conversazione([m1, m2, m3], 5), []),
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
