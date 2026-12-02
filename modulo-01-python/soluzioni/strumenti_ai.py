"""Soluzione Lezione 6 - Esercizio 5: un modulo di strumenti riusabili."""


def stima_token(testo):
    return len(testo) // 4


def accuratezza(previsioni, etichette):
    if len(previsioni) != len(etichette):
        raise ValueError("lunghezze diverse")
    if not previsioni:
        return 0.0
    corrette = 0
    for p, e in zip(previsioni, etichette):
        if p == e:
            corrette += 1
    return round(corrette / len(previsioni), 2)


if __name__ == "__main__":
    print("stima_token('Ciao a tutti') =", stima_token("Ciao a tutti"))
    print("accuratezza([1, 0, 1, 1], [1, 0, 0, 1]) =", accuratezza([1, 0, 1, 1], [1, 0, 0, 1]))
