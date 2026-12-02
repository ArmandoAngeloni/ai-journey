"""
Lezione 5 - Esercizi: classi e oggetti
Costruisci, pezzo dopo pezzo, una piccola libreria per chatbot.
Completa i metodi sostituendo `pass` con il tuo codice.
Poi esegui:  python modulo-01-python\\esercizi_05.py
"""
import json


# Esercizio 1  (la prima classe)
# Un Messaggio ha due attributi: `ruolo` e `contenuto`.
#   token()   -> stima dei token: len(contenuto) // 4
#   to_dict() -> {"role": ruolo, "content": contenuto}   (il formato delle API!)
class Messaggio:
    def __init__(self, ruolo, contenuto):
        self.ruolo = ruolo
        self.contenuto = contenuto

    def token(self):
        return len(self.contenuto) // 4

    def to_dict(self):
        return {"role": self.ruolo, "content": self.contenuto}


# Esercizi 2, 3, 4  (una classe che contiene altri oggetti)
class Conversazione:
    RUOLI_VALIDI = {"user", "assistant"}   # attributo di CLASSE: uguale per tutti gli oggetti

    # Esercizio 2a
    # Salva `sistema` (il prompt di sistema) in un attributo
    # e crea l'attributo `messaggi` come lista vuota.
    def __init__(self, sistema=""):
        self.sistema = sistema
        self.messaggi = []
        

    # Esercizio 2b
    # Se `ruolo` non è in RUOLI_VALIDI -> raise ValueError
    # Altrimenti crea un Messaggio e aggiungilo in fondo a self.messaggi.
    # Suggerimento: dentro un metodo puoi scrivere self.RUOLI_VALIDI
    def aggiungi(self, ruolo, contenuto):
        if ruolo not in self.RUOLI_VALIDI:
            raise ValueError(f"Ruolo non valido: {ruolo}")
        msg = Messaggio(ruolo, contenuto)
        self.messaggi.append(msg)

    # Esercizio 2c
    # len(chat) deve restituire il numero di messaggi.
    def __len__(self):
        return len(self.messaggi)

    # Esercizio 3a
    # Somma dei token di tutti i messaggi (usa il metodo token() di Messaggio!).
    def totale_token(self):
        return sum(msg.token() for msg in self.messaggi)

    # Esercizio 3b
    # Restituisci la lista dei messaggi come dizionari (usa to_dict()).
    # Esempio: [{"role": "user", "content": "Ciao"}, ...]
    def to_list(self):
        return [msg.to_dict() for msg in self.messaggi]

    # Esercizio 4a
    # Salva in JSON (ensure_ascii=False, indent=2) un dizionario così:
    #   {"sistema": <sistema>, "messaggi": <to_list()>}
    def salva(self, percorso):
        with open(percorso, "w", encoding="utf-8") as f:
            json.dump({"sistema": self.sistema, "messaggi": self.to_list()}, f, ensure_ascii=False, indent=2)

    # Esercizio 4b
    # Crea e restituisci una NUOVA Conversazione leggendo il file salvato da salva().
    # Usa cls(...) per creare l'oggetto e il metodo aggiungi() per i messaggi.
    @classmethod
    def carica(cls, percorso):
        with open(percorso, encoding="utf-8") as f:
            dati = json.load(f)
        chat = cls(dati["sistema"])       # cls(...) == Conversazione(...)
        for m in dati["messaggi"]:
            chat.aggiungi(m["role"], m["content"])
        return chat


# Esercizio 5  (ereditarietà)
# Una conversazione con memoria limitata: dopo ogni aggiungi(), finché
# totale_token() supera max_token, elimina il messaggio PIÙ VECCHIO
# (self.messaggi.pop(0)), ma lascia sempre almeno 1 messaggio.
class ConversazioneLimitata(Conversazione):
    def __init__(self, max_token, sistema=""):
        self.max_token = max_token
        super().__init__(sistema)

    def aggiungi(self, ruolo, contenuto):
        super().aggiungi(ruolo, contenuto)
        while self.totale_token() > self.max_token and len(self.messaggi) > 1:
            self.messaggi.pop(0)


# Esercizio 6 ⭐  (il tuo primo "modello" di Machine Learning!)
# Un classificatore di testi che IMPARA dagli esempi, con la stessa interfaccia
# di scikit-learn: prima addestra(), poi prevedi().
#
# addestra(testi, etichette):
#   per ogni coppia (testo, etichetta), per ogni parola del testo (in minuscolo),
#   conta quante volte quella parola è comparsa con quell'etichetta.
#   Salva i conteggi in self.conteggi, un dizionario di dizionari:
#     {"adoro": {"positivo": 2}, "pessimo": {"negativo": 1}, ...}
#
# prevedi(testo):
#   per ogni etichetta, somma i conteggi delle parole del testo.
#   Restituisci l'etichetta con il punteggio più alto.
#   Se nessuna parola è conosciuta, restituisci None.
class ClassificatoreParole:
    def __init__(self):
        self.conteggi = {}

    def addestra(self, testi, etichette):   
        for testo, etichetta in zip(testi, etichette):
            for parola in testo.lower().split():
                if parola not in self.conteggi:
                    self.conteggi[parola] = {}
                if etichetta not in self.conteggi[parola]:
                    self.conteggi[parola][etichetta] = 0
                self.conteggi[parola][etichetta] += 1

    def prevedi(self, testo):
        punteggi = {}
        for parola in testo.lower().split():
            if parola in self.conteggi:              
                for etichetta, n in self.conteggi[parola].items():
                    punteggi[etichetta] = punteggi.get(etichetta, 0) + n
        if not punteggi:                     
          return None                       
        git add .return max(punteggi, key=punteggi.get)


# ---------------------------------------------------------------
# TEST AUTOMATICI - non modificare sotto questa riga
# ---------------------------------------------------------------
def _verifica():
    import os
    import sys
    import tempfile
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    def errore(f):
        try:
            f()
            return "nessun errore"
        except Exception as e:
            return type(e).__name__

    def es1():
        m = Messaggio("user", "Ciao a tutti")
        return (m.ruolo, m.contenuto, m.token(), m.to_dict())

    def es2():
        c = Conversazione("Sei un tutor")
        c.aggiungi("user", "Ciao")
        c.aggiungi("assistant", "Salve!")
        return (c.sistema, len(c), isinstance(c.messaggi[0], Messaggio))

    def es2_errore():
        c = Conversazione()
        c.aggiungi("robot", "Bip")

    def es3():
        c = Conversazione()
        c.aggiungi("user", "ciao a tutti")
        c.aggiungi("assistant", "abcdefgh")
        return (c.totale_token(), c.to_list())

    def es4():
        percorso = os.path.join(tempfile.mkdtemp(), "chat.json")
        c = Conversazione("Rispondi in italiano")
        c.aggiungi("user", "Perché il cielo è blu?")
        c.aggiungi("assistant", "Per la diffusione di Rayleigh.")
        c.salva(percorso)
        c2 = Conversazione.carica(percorso)
        return (type(c2).__name__, c2.sistema, c2.to_list() == c.to_list())

    def es5():
        c = ConversazioneLimitata(25, "Sistema")
        for lettera in "abc":
            c.aggiungi("user", lettera * 40)          # 10 token ciascuno
        return (len(c), c.messaggi[0].contenuto[0], c.sistema,
                isinstance(c, Conversazione), c.max_token)

    def es5_minimo():
        c = ConversazioneLimitata(5)
        c.aggiungi("user", "x" * 400)                 # 100 token: troppi, ma resta
        return len(c)

    def es6():
        modello = ClassificatoreParole()
        modello.addestra(
            ["Adoro questo prodotto", "Prodotto fantastico, lo adoro",
             "Pessimo servizio", "Servizio lento e pessimo"],
            ["positivo", "positivo", "negativo", "negativo"])
        return (modello.prevedi("Lo adoro davvero"),
                modello.prevedi("che servizio pessimo"),
                modello.prevedi("parole mai viste"),
                modello.conteggi.get("adoro"))

    casi = [
        ("Esercizio 1", es1, ("user", "Ciao a tutti", 3, {"role": "user", "content": "Ciao a tutti"})),
        ("Esercizio 2", es2, ("Sei un tutor", 2, True)),
        ("Esercizio 2", lambda: errore(es2_errore), "ValueError"),
        ("Esercizio 3", es3, (5, [{"role": "user", "content": "ciao a tutti"},
                                  {"role": "assistant", "content": "abcdefgh"}])),
        ("Esercizio 4", es4, ("Conversazione", "Rispondi in italiano", True)),
        ("Esercizio 5", es5, (2, "b", "Sistema", True, 25)),
        ("Esercizio 5", es5_minimo, 1),
        ("Esercizio 6", es6, ("positivo", "negativo", None, {"positivo": 2})),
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
