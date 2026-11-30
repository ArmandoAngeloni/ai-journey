"""Soluzioni Lezione 3 - guardale solo dopo averci provato!"""


def classifica_temperatura(t):
    if t < 0 or t > 1:
        return "non valido"
    elif t < 0.3:
        return "preciso"
    elif t < 0.7:
        return "bilanciato"
    else:
        return "creativo"


def pulisci_parola(parola):
    pulita = ""
    for c in parola:
        if c.isalnum():
            pulita += c
    return pulita.lower()


def contiene_vietate(testo, vietate):
    vietate_pulite = set()
    for v in vietate:
        vietate_pulite.add(pulisci_parola(v))
    for parola in testo.split():
        if pulisci_parola(parola) in vietate_pulite:
            return True          # appena ne trovo una, posso fermarmi
    return False


def conta_parole(testo):
    conteggi = {}
    for parola in testo.split():
        p = pulisci_parola(parola)
        if p == "":
            continue
        conteggi[p] = conteggi.get(p, 0) + 1
    return conteggi


def totale_token(conversazione):
    totale = 0
    for messaggio in conversazione:
        totale += len(messaggio["content"]) // 4
    return totale


def accuratezza(previsioni, etichette):
    if len(previsioni) == 0:
        return 0.0
    giuste = 0
    for prev, vero in zip(previsioni, etichette):
        if prev == vero:
            giuste += 1
    return round(giuste / len(previsioni), 2)


def tronca_conversazione(conversazione, max_token):
    tenuti = []
    totale = 0
    for messaggio in reversed(conversazione):
        token = len(messaggio["content"]) // 4
        if totale + token > max_token:
            break
        tenuti.insert(0, messaggio)   # inserisco all'inizio per mantenere l'ordine
        totale += token
    return tenuti
