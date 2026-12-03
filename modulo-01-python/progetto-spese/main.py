"""
Gestore spese - l'INTERFACCIA da riga di comando.
Legge il comando da sys.argv, usa GestoreSpese e stampa i risultati.

Esempi:
    python main.py aggiungi 12.50 cibo pizza con amici
    python main.py elenco
    python main.py totale
    python main.py totale cibo
    python main.py categorie
    python main.py mese 2026-12
"""
import sys

from spese import GestoreSpese

FILE_DATI = "spese.json"
AIUTO = """Uso:
  python main.py aggiungi <importo> <categoria> [descrizione]
  python main.py elenco
  python main.py totale [categoria]
  python main.py categorie
  python main.py mese <AAAA-MM>"""

def main():
    try:# Passo 4: leggi sys.argv e gestisci i comandi (vedi la tabella nel README)
        argomenti = sys.argv[1:]
        if not argomenti:
            print(AIUTO)
            return
        comando = argomenti[0]
        gestore = GestoreSpese(FILE_DATI)
    except ValueError as e:
        print(f"{e}")
        return
    if comando == "aggiungi":
        if len(argomenti) < 3:
            print(AIUTO)
            return
        try:
            importo = float(argomenti[1])
            spesa = gestore.aggiungi(importo, argomenti[2], " ".join(argomenti[3:]))
        except ValueError:
            print("Errore: importo non valido")
            return
        print(f"Aggiunta: {spesa}")
    elif comando == "elenco":
        if len(gestore) == 0:
            print("Nessuna spesa.")
        else:
            for numero, spesa in enumerate(gestore.spese, start=1):
                print(f"{numero}. {spesa}")
    elif comando == "totale":
        if len(argomenti) > 1:
            categoria = argomenti[1].strip().lower()
            print(f"Totale {categoria}: {gestore.totale(categoria):.2f} €")
        else:
            print(f"Totale: {gestore.totale():.2f} €")
    elif comando == "categorie":
        totali = gestore.per_categoria()
        for categoria in sorted(totali):
            print(f"{categoria}: {totali[categoria]:.2f} €")
    elif comando == "mese":
        if len(argomenti) < 2:
            print(AIUTO)
            return
        mese = argomenti[1]
        spese_mese = gestore.del_mese(mese)
        spese = gestore.del_mese(argomenti[1])
        for numero, spesa in enumerate(spese_mese, start=1):
                       print(f"{numero}. {spesa}") 
        totale = sum(s.importo for s in spese)
        print(f"Totale: {totale:.2f} €")
           
           
    else:
        print(f"Errore: comando sconosciuto '{comando}'")
        print(AIUTO)           




if __name__ == "__main__":
    main()
