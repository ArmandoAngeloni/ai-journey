# Progetto Modulo 1 — Gestore spese da riga di comando

Il tuo primo **programma vero**: lo userai davvero per tenere traccia delle tue spese. Mette insieme tutto il Modulo 1: classi, liste e dizionari, cicli, file JSON, eccezioni e moduli.

```powershell
python main.py aggiungi 12.50 cibo pizza con amici
#  Aggiunta: 2026-12-02 | cibo | 12.50 € | pizza con amici

python main.py elenco
#  1. 2026-12-02 | cibo | 12.50 € | pizza con amici
#  2. 2026-12-02 | trasporti | 35.00 € | abbonamento bus

python main.py totale
#  Totale: 47.50 €

python main.py categorie
#  cibo: 12.50 €
#  trasporti: 35.00 €
```

## Com'è fatto
| File | Cosa contiene | Chi lo scrive |
|---|---|---|
| `spese.py` | la **logica**: le classi `Spesa` e `GestoreSpese` | tu |
| `main.py` | l'**interfaccia**: legge i comandi e stampa i risultati | tu |
| `test_progetto.py` | i test automatici, divisi per passo | già pronto, non modificarlo |
| `spese.json` | i tuoi dati, creato dal programma | il programma |

Separare **logica** e **interfaccia** è una regola d'oro: domani potrai riusare `spese.py` in un sito web o in un chatbot senza cambiare una riga. È lo stesso motivo per cui hai creato `strumenti_ai.py`.

## Come si lavora
Lavora **un passo alla volta**, e dopo ogni passo lancia i test:
```powershell
cd modulo-01-python\progetto-spese
python test_progetto.py
```
All'inizio vedrai tutto ❌: è normale. Ogni passo che completi diventa ✅.

---

## 🧰 Tre cose nuove che ti servono

### 1. Le date con `datetime`
```python
from datetime import date
date.today()               # un oggetto data: 2026-12-02
date.today().isoformat()   # la stringa "2026-12-02"
"2026-12-02".startswith("2026-12")   # True -> è di dicembre 2026
```
Salviamo le date come stringhe `"AAAA-MM-GG"` perché si scrivono facilmente nel JSON e si ordinano da sole in ordine cronologico.

### 2. Formattare i numeri nelle f-string
```python
importo = 12.5
f"{importo:.2f} €"     # "12.50 €"   -> sempre 2 decimali
f"{3:.2f}"             # "3.00"
```
`:.2f` vuol dire "numero decimale (**f**loat) con **2** cifre dopo la virgola".

### 3. Leggere i comandi con `sys.argv`
Quando lanci `python main.py aggiungi 12.50 cibo pizza`, Python mette le parole in una lista:
```python
import sys
sys.argv   # ["main.py", "aggiungi", "12.50", "cibo", "pizza"]
#            [0] nome    [1] comando  [2]     [3]     [4:] il resto
```
- `sys.argv[0]` è sempre il nome del file.
- Sono **tutte stringhe**: `"12.50"` va convertito con `float()`, e può fallire!
- Per unire le parole della descrizione: `" ".join(sys.argv[4:])` → `"pizza con amici"`.

---

## Passo 1 — La classe `Spesa`  (in `spese.py`)
Una singola spesa, con 4 attributi: `importo`, `categoria`, `descrizione`, `data`.
- **Validazione**: se `importo` non è un numero maggiore di 0 → `raise ValueError`.
- La categoria va salvata **pulita**: minuscolo e senza spazi ai lati (`" Cibo "` → `"cibo"`).
- Se `data` non viene passata (`None`), usa la data di oggi in formato `"AAAA-MM-GG"`.
- `to_dict()` → `{"importo": ..., "categoria": ..., "descrizione": ..., "data": ...}`
- `da_dict(d)` → un `@classmethod` che ricrea una `Spesa` da quel dizionario.
- `__str__()` → `"2026-12-02 | cibo | 12.50 € | pizza"`

## Passo 2 — `GestoreSpese` in memoria  (in `spese.py`)
Gestisce la lista di tutte le spese:
- `aggiungi(importo, categoria, descrizione="", data=None)` → crea una `Spesa`, la aggiunge e la **restituisce**.
- `len(gestore)` → numero di spese.
- `totale(categoria=None)` → somma degli importi, arrotondata a 2 decimali. Se passi una categoria, somma solo quelle.
- `per_categoria()` → `{"cibo": 12.5, "trasporti": 35.0}` (arrotondati a 2 decimali).
- `del_mese(mese)` → la lista delle spese del mese, es. `del_mese("2026-12")`.

## Passo 3 — Salvare e caricare  (in `spese.py`)
Le spese devono sopravvivere alla chiusura del programma:
- `__init__(percorso)` salva il percorso del file e **carica subito** le spese.
- `carica()`: se il file non esiste → nessuna spesa (lista vuota). Se il JSON è rotto → `ValueError` con il percorso nel messaggio (non vogliamo cancellare i dati di nessuno!).
- `salva()`: scrive tutte le spese nel file JSON (`ensure_ascii=False`, `indent=2`).
- `aggiungi()` deve **salvare automaticamente** dopo ogni aggiunta.

## Passo 4 — L'interfaccia  (in `main.py`)
Leggi `sys.argv` e gestisci i comandi:

| Comando | Cosa stampa |
|---|---|
| `aggiungi <importo> <categoria> [descrizione...]` | `Aggiunta: <la spesa>` |
| `elenco` | ogni spesa numerata: `1. <spesa>`; se non ce ne sono: `Nessuna spesa.` |
| `totale` | `Totale: 47.50 €` |
| `totale <categoria>` | `Totale cibo: 12.50 €` |
| `categorie` | una riga per categoria, **in ordine alfabetico**: `cibo: 12.50 €` |
| `mese <AAAA-MM>` | le spese di quel mese numerate, poi `Totale: ... €` |
| nessun comando, o comando sconosciuto | un messaggio di **aiuto** che spiega i comandi e contiene la parola `Uso` |

## Passo 5 ⭐ — A prova di errore
Un programma vero non deve **mai** mostrare un traceback all'utente:
- `aggiungi abc cibo` → `Errore: importo non valido` (non un crash!)
- `aggiungi -5 cibo` → `Errore: importo non valido`
- `aggiungi 10` (manca la categoria) → il messaggio di aiuto con `Uso`
- `mese` senza mese → il messaggio di aiuto con `Uso`

## 🏁 Quando hai finito
1. `python test_progetto.py` dà **5/5**.
2. **Usalo davvero** per una settimana con le tue spese!
3. Commit e push. Aggiungi `spese.json` al `.gitignore` se non vuoi pubblicare le tue spese su GitHub.

💡 **Bonus** per chi vuole di più (non testati): un comando `rimuovi <numero>`, oppure `categorie` ordinate dalla più costosa (ti serve `sorted` con `key=`, che hai già visto con `max`).
