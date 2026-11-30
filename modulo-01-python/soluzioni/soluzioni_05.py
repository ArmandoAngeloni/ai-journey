"""Soluzioni Lezione 5 - guardale solo dopo averci provato!"""
import json


class Messaggio:
    def __init__(self, ruolo, contenuto):
        self.ruolo = ruolo
        self.contenuto = contenuto

    def token(self):
        return len(self.contenuto) // 4

    def to_dict(self):
        return {"role": self.ruolo, "content": self.contenuto}


class Conversazione:
    RUOLI_VALIDI = {"user", "assistant"}

    def __init__(self, sistema=""):
        self.sistema = sistema
        self.messaggi = []

    def aggiungi(self, ruolo, contenuto):
        if ruolo not in self.RUOLI_VALIDI:
            raise ValueError(f"Ruolo non valido: {ruolo}")
        self.messaggi.append(Messaggio(ruolo, contenuto))

    def __len__(self):
        return len(self.messaggi)

    def totale_token(self):
        totale = 0
        for m in self.messaggi:
            totale += m.token()
        return totale

    def to_list(self):
        return [m.to_dict() for m in self.messaggi]

    def salva(self, percorso):
        dati = {"sistema": self.sistema, "messaggi": self.to_list()}
        with open(percorso, "w", encoding="utf-8") as f:
            json.dump(dati, f, ensure_ascii=False, indent=2)

    @classmethod
    def carica(cls, percorso):
        with open(percorso, encoding="utf-8") as f:
            dati = json.load(f)
        chat = cls(dati["sistema"])
        for m in dati["messaggi"]:
            chat.aggiungi(m["role"], m["content"])
        return chat


class ConversazioneLimitata(Conversazione):
    def __init__(self, max_token, sistema=""):
        super().__init__(sistema)
        self.max_token = max_token

    def aggiungi(self, ruolo, contenuto):
        super().aggiungi(ruolo, contenuto)
        while self.totale_token() > self.max_token and len(self.messaggi) > 1:
            self.messaggi.pop(0)


class ClassificatoreParole:
    def __init__(self):
        self.conteggi = {}

    def addestra(self, testi, etichette):
        for testo, etichetta in zip(testi, etichette):
            for parola in testo.lower().split():
                if parola not in self.conteggi:
                    self.conteggi[parola] = {}
                per_etichetta = self.conteggi[parola]
                per_etichetta[etichetta] = per_etichetta.get(etichetta, 0) + 1

    def prevedi(self, testo):
        punteggi = {}
        for parola in testo.lower().split():
            for etichetta, n in self.conteggi.get(parola, {}).items():
                punteggi[etichetta] = punteggi.get(etichetta, 0) + n
        if not punteggi:
            return None
        migliore = None
        for etichetta, punti in punteggi.items():
            if migliore is None or punti > punteggi[migliore]:
                migliore = etichetta
        return migliore
