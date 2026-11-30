"""Soluzioni Lezione 1 - guardale solo dopo averci provato!"""


def benvenuto(nome):
    return f"Ciao, {nome}! Benvenuto nel corso di AI."


def costo(token, prezzo):
    return round(token / 1_000_000 * prezzo, 4)


def stima_token(testo):
    return len(testo) // 4


def pulisci(testo):
    return testo.strip().lower()


def crea_prompt(argomento, domanda, lingua="italiano"):
    return f"Sei un esperto di {argomento}. Rispondi in {lingua}: {domanda}"


def temperatura_valida(t):
    return 0.0 <= t <= 1.0
