"""
Gestore spese - la LOGICA del programma.
Qui non si usano print() né input(): solo classi che fanno il lavoro.
Leggi il README.md per i dettagli di ogni passo.
"""
# Scrivi qui gli import che ti servono (json, os o pathlib, date...)

from datetime import date
import json
import math
# Passo 1
class Spesa:
    def __init__(self, importo, categoria, descrizione="", data=None):
        if not math.isfinite(importo) or importo <= 0:
            raise ValueError("importo non valido")
        self.importo = importo
        self.categoria = categoria.strip().lower()
        self.descrizione = descrizione
        self.data = data
        if self.data is None:
            self.data = date.today().isoformat()

    def to_dict(self):
        return {
            "importo": self.importo,
            "categoria": self.categoria,
            "descrizione": self.descrizione,
            "data": self.data
        }

    @classmethod
    def da_dict(cls, d):
        return cls(
            importo=d["importo"],
            categoria=d["categoria"],
            descrizione=d["descrizione"],
            data=d["data"]
        )

    def __str__(self):
        return f"{self.data} | {self.categoria} | {self.importo:.2f} € | {self.descrizione}"


# Passi 2 e 3
class GestoreSpese:
    def __init__(self, percorso):
        self.percorso = percorso
        self.spese = self.carica()  # carica le spese dal file JSON
    def carica(self):
        try:
            with open(self.percorso, encoding="utf-8") as f:
                dati = json.load(f)
                return [Spesa.da_dict(d) for d in dati]
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            raise ValueError(f"JSON {self.percorso} non valido")

    def salva(self):
        with open(self.percorso, "w", encoding="utf-8") as f:
            json.dump([s.to_dict() for s in self.spese], f, ensure_ascii=False, indent=2)

    def aggiungi(self, importo, categoria, descrizione="", data=None):
        try:
            spesa = Spesa(importo, categoria, descrizione, data)
            self.spese.append(spesa)
            self.salva() 
            return spesa
        except ValueError as e:
            raise ValueError(f"Errore nell'aggiunta della spesa: {e}")
            
    def __len__(self):
        return len(self.spese)

    def totale(self, categoria=None):
        if categoria is None:
            return round(sum(s.importo for s in self.spese), 2)
        else:
            return round(sum(s.importo for s in self.spese if s.categoria == categoria), 2)

    def per_categoria(self):
        result = {}
        for s in self.spese:
            if s.categoria not in result:
                result[s.categoria] = 0
            result[s.categoria] += s.importo
        for categoria in result:
            result[categoria] = round(result[categoria], 2)
        return result     
       

    def del_mese(self, mese):
        mese_sp = [spesa for spesa in self.spese if spesa.data.startswith(mese)]
        return mese_sp
