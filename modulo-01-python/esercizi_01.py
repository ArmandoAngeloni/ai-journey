"""
Lezione 1 - Esercizi
Completa ogni funzione sostituendo `pass` con il tuo codice.
Poi esegui:  python esercizi_01.py
"""


# Esercizio 1
# Restituisci la stringa "Ciao, <nome>! Benvenuto nel corso di AI."
# Esempio: benvenuto("Armando") -> "Ciao, Armando! Benvenuto nel corso di AI."
def benvenuto(nome):
    return f"Ciao, {nome}! Benvenuto nel corso di AI."


# Esercizio 2
# Un LLM costa `prezzo` dollari per ogni milione di token.
# Restituisci il costo in dollari per `token` token, arrotondato a 4 decimali.
# Suggerimento: round(numero, 4)
# Esempio: costo(250_000, 3.0) -> 0.75
def costo(token, prezzo):
    return round((token / 1_000_000) * prezzo, 4)


# Esercizio 3
# Stima grossolana: 1 token ~ 4 caratteri.
# Restituisci il numero stimato di token di un testo come INTERO (usa //).
# Esempio: stima_token("ciao a tutti") -> 3   (12 caratteri // 4)
def stima_token(testo): 
    p = len(testo)
    token = p // 4
    return token


# Esercizio 4
# Pulisci il testo dell'utente prima di mandarlo a un modello:
# togli gli spazi all'inizio e alla fine e rendilo tutto minuscolo.
# Esempio: pulisci("   Ciao MONDO  ") -> "ciao mondo"
def pulisci(testo):
    return testo.strip().lower()
    pass


# Esercizio 5
# Costruisci un prompt con questo formato esatto:
# "Sei un esperto di <argomento>. Rispondi in <lingua>: <domanda>"
# `lingua` deve avere valore di default "italiano".
# Esempio: crea_prompt("Python", "Cos'è una lista?")
#   -> "Sei un esperto di Python. Rispondi in italiano: Cos'è una lista?"
def crea_prompt(argomento, domanda, lingua="italiano"):
    return f"Sei un esperto di {argomento}. Rispondi in {lingua}: {domanda}"



# Esercizio 6
# La "temperature" di un LLM deve stare tra 0.0 e 1.0.
# Restituisci True se il valore è valido, altrimenti False.
# Esempio: temperatura_valida(0.7) -> True ; temperatura_valida(1.5) -> False
def temperatura_valida(t):
    # SCRIVI QUI
    return 0.0 <= t <= 1.0


# ---------------------------------------------------------------
# TEST AUTOMATICI - non modificare sotto questa riga
# ---------------------------------------------------------------
def _verifica():
    import sys
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # per vedere ✅ e ❌ su Windows
    except Exception:
        pass
    casi = [
        ("Esercizio 1", lambda: benvenuto("Armando"), "Ciao, Armando! Benvenuto nel corso di AI."),
        ("Esercizio 1", lambda: benvenuto("Luca"), "Ciao, Luca! Benvenuto nel corso di AI."),
        ("Esercizio 2", lambda: costo(250_000, 3.0), 0.75),
        ("Esercizio 2", lambda: costo(1_234, 15.0), 0.0185),
        ("Esercizio 3", lambda: stima_token("ciao a tutti"), 3),
        ("Esercizio 3", lambda: stima_token(""), 0),
        ("Esercizio 4", lambda: pulisci("   Ciao MONDO  "), "ciao mondo"),
        ("Esercizio 5", lambda: crea_prompt("Python", "Cos'è una lista?"),
         "Sei un esperto di Python. Rispondi in italiano: Cos'è una lista?"),
        ("Esercizio 5", lambda: crea_prompt("ML", "What is a model?", "inglese"),
         "Sei un esperto di ML. Rispondi in inglese: What is a model?"),
        ("Esercizio 6", lambda: temperatura_valida(0.7), True),
        ("Esercizio 6", lambda: temperatura_valida(0.0), True),
        ("Esercizio 6", lambda: temperatura_valida(1.0), True),
        ("Esercizio 6", lambda: temperatura_valida(1.5), False),
        ("Esercizio 6", lambda: temperatura_valida(-0.1), False),
    ]
    falliti = {}
    for nome, f, atteso in casi:
        try:
            ottenuto = f()
        except Exception as e:  # mostra l'errore invece di bloccarsi
            ottenuto = f"ERRORE: {e!r}"
        if ottenuto != atteso and nome not in falliti:
            falliti[nome] = (atteso, ottenuto)
    for nome in dict.fromkeys(n for n, _, _ in casi):
        if nome in falliti:
            atteso, ottenuto = falliti[nome]
            print(f"❌ {nome}: atteso {atteso!r}, ottenuto {ottenuto!r}")
        else:
            print(f"✅ {nome}")
    totale = len(dict.fromkeys(n for n, _, _ in casi))
    print(f"\nRisultato: {totale - len(falliti)}/{totale} esercizi corretti")


if __name__ == "__main__":
    _verifica()
