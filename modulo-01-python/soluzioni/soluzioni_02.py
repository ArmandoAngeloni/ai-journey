"""Soluzioni Lezione 2 - guardale solo dopo averci provato!"""


def ultimo_messaggio(conversazione):
    return conversazione[-1]["content"]


def aggiungi_messaggio(conversazione, ruolo, testo):
    conversazione.append({"role": ruolo, "content": testo})
    return conversazione


def media(voti):
    return round(sum(voti) / len(voti), 2)


def ultimi_n(lista, n):
    # Attenzione: lista[-0:] == lista[0:] == TUTTA la lista! Il caso n=0 va gestito a parte.
    if n <= 0:
        return []
    return lista[-n:]


def prezzo(listino, modello):
    return listino.get(modello, 0.0)


def vocabolario(testo):
    return sorted(set(testo.lower().split()))


def forma(matrice):
    return (len(matrice), len(matrice[0]))


def contiene_vietate(testo, vietate):
    return len(set(testo.lower().split()) & vietate) > 0
