# Lezione 4 — File, JSON ed eccezioni

**Perché conta per l'AI:** i dataset arrivano da file CSV. Le conversazioni e le configurazioni si salvano in JSON. E gli LLM rispondono con JSON che **a volte è sbagliato**: se il tuo programma non gestisce l'errore, crasha in produzione davanti all'utente. Saper leggere file e gestire gli errori è ciò che separa uno script da un'applicazione vera.

## 1. Leggere e scrivere file di testo
```python
# Scrivere ("w" = write: crea il file o lo SOVRASCRIVE)
with open("note.txt", "w", encoding="utf-8") as f:
    f.write("Prima riga\n")        # \n = a capo
    f.write("Seconda riga\n")

# Leggere tutto ("r" = read)
with open("note.txt", "r", encoding="utf-8") as f:
    contenuto = f.read()           # una stringa unica

# Leggere riga per riga
with open("note.txt", encoding="utf-8") as f:
    for riga in f:
        print(riga.strip())        # strip() toglie il \n finale
```
- **`with`** chiude il file automaticamente alla fine del blocco, anche se c'è un errore. Usalo sempre.
- **`encoding="utf-8"`**: su Windows mettilo **sempre**. Senza, le lettere accentate (è, à, perché) diventano simboli strani o fanno crashare il programma.
- `"a"` (append) aggiunge in fondo senza cancellare: utile per i log.

## 2. JSON: il formato dei dati dell'AI
JSON è testo che rappresenta dizionari e liste. È il formato con cui parlano le API, comprese quelle degli LLM.
```python
import json

conversazione = [{"role": "user", "content": "Perché il cielo è blu?"}]

# Da Python a file JSON
with open("chat.json", "w", encoding="utf-8") as f:
    json.dump(conversazione, f, ensure_ascii=False, indent=2)

# Da file JSON a Python
with open("chat.json", encoding="utf-8") as f:
    dati = json.load(f)            # di nuovo una lista di dizionari!

# Da/verso STRINGA (senza file): nota la "s" finale
testo = json.dumps({"a": 1})       # '{"a": 1}'
oggetto = json.loads('{"a": 1}')   # {"a": 1}
```
- `ensure_ascii=False` salva "perché" così com'è (invece di `perché`).
- `indent=2` rende il file leggibile da un umano.

## 3. CSV: il formato dei dataset
```
testo,etichetta
Adoro questo prodotto,positivo
Pessimo servizio,negativo
```
```python
import csv

with open("recensioni.csv", encoding="utf-8", newline="") as f:
    righe = list(csv.DictReader(f))
# [{"testo": "Adoro questo prodotto", "etichetta": "positivo"}, ...]
```
`DictReader` usa la prima riga come nomi delle colonne. Ogni riga diventa un dizionario. **Attenzione:** i valori sono sempre stringhe, anche i numeri (`"42"`, non `42`).

Nel Modulo 2 userai Pandas, che fa tutto questo in una riga. Ma ora sai cosa succede sotto.

## 4. Eccezioni: gestire gli errori
Quando qualcosa va storto Python **solleva un'eccezione** e, se nessuno la gestisce, il programma si ferma.
```python
int("ciao")              # 💥 ValueError
open("non_esiste.txt")   # 💥 FileNotFoundError
{"a": 1}["b"]            # 💥 KeyError
10 / 0                   # 💥 ZeroDivisionError
```

**Catturarle con try / except:**
```python
try:
    numero = int(input("Quanti token? "))
except ValueError:
    print("Non è un numero valido")
    numero = 0
```
Python prova il blocco `try`. Se esplode con *quell'*errore, esegue `except` invece di crashare.

**Regole d'oro:**
- Cattura errori **specifici** (`except ValueError`), mai un generico `except:` che nasconde tutti i bug.
- Metti nel `try` solo le righe che possono fallire.

## 5. Sollevare eccezioni: raise
A volte è **il tuo** codice che deve dire "questo input non ha senso":
```python
def accuratezza(previsioni, etichette):
    if len(previsioni) != len(etichette):
        raise ValueError("previsioni ed etichette hanno lunghezze diverse")
    ...
```
È il bug di `zip` della Lezione 3: **meglio crashare con un messaggio chiaro che restituire un numero sbagliato in silenzio**.

## 6. Il caso reale: un LLM che risponde in JSON
```python
risposta = 'Ecco il risultato: {"sentiment": "positivo"}'   # il modello ha aggiunto del testo!

try:
    dati = json.loads(risposta)
except json.JSONDecodeError:
    dati = {"errore": "JSON non valido"}
```
Gli LLM a volte aggiungono frasi, dimenticano una virgola o tagliano la risposta. Ogni app seria con LLM ha un `try/except` intorno al parsing.

## Ora tocca a te
```powershell
python modulo-01-python\esercizi_04.py
```
7 esercizi. I test creano file temporanei da soli: non devi preparare nulla.
