def stima_token(testo):
    return len(testo) // 4

def accuratezza(previsioni, etichette):
    if len(previsioni) != len(etichette):
        raise ValueError("lunghezze diverse")
    elif not previsioni:
        return 0.0     
    corrette = sum(1 for p, e in zip(previsioni, etichette) if p == e)
    totale = len(previsioni) 
    return round(corrette / totale, 2)


if __name__ == "__main__":           # colonna 0: fuori da tutte le funzioni
    print(stima_token("Ciao a tutti"))
    print(accuratezza([1, 0, 1, 1], [1, 0, 0, 1]))