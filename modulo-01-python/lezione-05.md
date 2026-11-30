# Lezione 5 — Classi e oggetti

**Perché conta per l'AI:** tutte le librerie che userai sono fatte di classi.
```python
client = anthropic.Anthropic()            # un oggetto "client"
modello = LinearRegression()              # un oggetto "modello" di scikit-learn
modello.fit(X, y)                         # un metodo: addestra
modello.predict(X_nuovi)                  # un metodo: prevede
class MiaRete(torch.nn.Module): ...       # in PyTorch le reti si creano EREDITANDO da una classe
```
Se capisci le classi, capisci come leggere (e scrivere) questo codice.

## 1. Il problema che risolvono
Nelle lezioni precedenti avevi dati e funzioni separati:
```python
conversazione = []
aggiungi_messaggio(conversazione, "user", "Ciao")
totale_token(conversazione)
salva_conversazione("chat.json", conversazione)
```
Devi passare `conversazione` a ogni funzione, e nulla ti impedisce di passare la lista sbagliata. Una **classe** mette insieme **dati** (attributi) e **comportamenti** (metodi):
```python
chat = Conversazione()
chat.aggiungi("user", "Ciao")
chat.totale_token()
chat.salva("chat.json")
```

## 2. Classe e oggetto
- La **classe** è lo **stampo** (il progetto di una casa).
- L'**oggetto** (o *istanza*) è una cosa concreta creata dallo stampo (una casa costruita). Da una classe puoi creare tutti gli oggetti che vuoi, ognuno con i suoi dati.

```python
class Messaggio:
    def __init__(self, ruolo, contenuto):    # il "costruttore": parte quando crei l'oggetto
        self.ruolo = ruolo                   # attributo: un dato dell'oggetto
        self.contenuto = contenuto

    def token(self):                         # metodo: una funzione dell'oggetto
        return len(self.contenuto) // 4

m1 = Messaggio("user", "Ciao a tutti")       # crea un oggetto -> chiama __init__
m2 = Messaggio("assistant", "Salve!")        # un altro oggetto, con i suoi dati

m1.contenuto     # "Ciao a tutti"
m1.token()       # 3
m2.token()       # 1
```

## 3. Cos'è `self`?
`self` è **l'oggetto stesso**, "me stesso". Quando scrivi `m1.token()`, Python in realtà chiama `Messaggio.token(m1)`: `self` diventa `m1`.
- Dentro la classe, `self.contenuto` vuol dire "il **mio** contenuto".
- Ogni metodo ha `self` come **primo parametro**, ma quando lo chiami non lo scrivi.
- Dimenticare `self.` è l'errore n°1: `contenuto = ...` crea una variabile che sparisce a fine metodo, `self.contenuto = ...` la salva nell'oggetto.

## 4. Un oggetto che contiene altri oggetti
```python
class Conversazione:
    def __init__(self, sistema=""):
        self.sistema = sistema
        self.messaggi = []              # una lista di oggetti Messaggio

    def aggiungi(self, ruolo, contenuto):
        self.messaggi.append(Messaggio(ruolo, contenuto))

    def totale_token(self):
        totale = 0
        for m in self.messaggi:
            totale += m.token()         # ogni messaggio sa contare i suoi token
        return totale
```

## 5. Metodi speciali (dunder)
Hanno due trattini prima e dopo il nome (*double underscore*, da cui "dunder"). Python li chiama da solo in certe situazioni:
```python
class Conversazione:
    ...
    def __len__(self):            # chiamato da len(chat)
        return len(self.messaggi)

    def __str__(self):            # chiamato da print(chat) e str(chat)
        return f"Conversazione con {len(self)} messaggi"

chat = Conversazione()
len(chat)      # 0
print(chat)    # Conversazione con 0 messaggi
```
`__init__` è anche lui un metodo speciale: Python lo chiama quando crei l'oggetto.

## 6. @classmethod: un altro modo di creare oggetti
A volte vuoi creare un oggetto **da un file**, non da zero. Un `classmethod` riceve la **classe** (`cls`) invece dell'oggetto:
```python
class Conversazione:
    ...
    @classmethod
    def carica(cls, percorso):
        with open(percorso, encoding="utf-8") as f:
            dati = json.load(f)
        chat = cls(dati["sistema"])       # cls(...) == Conversazione(...)
        for m in dati["messaggi"]:
            chat.aggiungi(m["role"], m["content"])
        return chat

chat = Conversazione.carica("chat.json")  # si chiama sulla CLASSE, non su un oggetto
```

## 7. Ereditarietà: estendere una classe esistente
```python
class ConversazioneLimitata(Conversazione):      # "è una Conversazione, ma..."
    def __init__(self, max_token, sistema=""):
        super().__init__(sistema)                # esegue l'__init__ del "genitore"
        self.max_token = max_token               # ...e aggiunge un attributo nuovo

    def aggiungi(self, ruolo, contenuto):        # RIDEFINISCE un metodo del genitore
        super().aggiungi(ruolo, contenuto)       # fa quello che faceva prima...
        # ...e poi qualcosa in più
```
- La classe figlia **eredita** tutti i metodi del genitore (`totale_token`, `__len__`, `salva`...) senza riscriverli.
- `super()` vuol dire "la versione del genitore".
- È esattamente ciò che farai in PyTorch: `class MiaRete(nn.Module)`.

## Ora tocca a te
```powershell
python modulo-01-python\esercizi_05.py
```
6 esercizi che costruiscono, pezzo dopo pezzo, una piccola libreria per chatbot. L'esercizio 6 ⭐ è il tuo primo **modello di Machine Learning** con `addestra()` e `prevedi()`, lo stesso schema di scikit-learn.
