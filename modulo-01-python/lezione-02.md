# Lezione 2 — Liste, dizionari, tuple e set

**Perché conta per l'AI:** una conversazione con un LLM è una **lista di dizionari**. Un dataset è una lista di righe. Il vocabolario di un modello è un **set** di parole. La forma di una matrice è una **tupla**. Queste quattro strutture le userai ogni singolo giorno.

| Struttura | Sintassi | Ordinata? | Modificabile? | Duplicati? | Uso tipico nell'AI |
|---|---|---|---|---|---|
| list | `[1, 2, 3]` | sì | sì | sì | messaggi, righe di un dataset |
| dict | `{"a": 1}` | sì | sì | chiavi uniche | un messaggio, configurazioni, listini |
| tuple | `(3, 4)` | sì | **no** | sì | forma di una matrice, coordinate |
| set | `{"a", "b"}` | **no** | sì | **no** | vocabolario, parole vietate |

## 1. Liste
```python
modelli = ["haiku", "sonnet", "opus"]

modelli[0]        # "haiku"   -> si conta da 0!
modelli[-1]       # "opus"    -> -1 = ultimo elemento
len(modelli)      # 3

modelli.append("fable")    # aggiunge in fondo
"opus" in modelli          # True
```

**Slicing** (prendere un pezzo):
```python
numeri = [10, 20, 30, 40, 50]
numeri[:2]     # [10, 20]       -> i primi 2
numeri[2:]     # [30, 40, 50]   -> dal terzo in poi
numeri[-2:]    # [40, 50]       -> gli ultimi 2
```

Funzioni utili sui numeri:
```python
voti = [7, 9, 6, 8]
sum(voti)      # 30
max(voti)      # 9
min(voti)      # 6
sorted(voti)   # [6, 7, 8, 9]
```

## 2. Dizionari: coppie chiave → valore
```python
messaggio = {"role": "user", "content": "Ciao Claude!"}

messaggio["role"]            # "user"
messaggio["content"] = "Ciao!"   # modifica un valore
messaggio["lingua"] = "it"       # aggiunge una nuova chiave

listino = {"haiku": 1.0, "sonnet": 3.0}
listino["opus"]              # 💥 KeyError: la chiave non esiste
listino.get("opus")          # None  -> nessun errore
listino.get("opus", 0.0)     # 0.0   -> valore di riserva
```

## 3. Il formato chat degli LLM (lo userai nel Modulo 7)
```python
conversazione = [
    {"role": "user",      "content": "Cos'è un token?"},
    {"role": "assistant", "content": "Un pezzo di testo..."},
    {"role": "user",      "content": "Fammi un esempio"},
]

conversazione[-1]["content"]     # "Fammi un esempio"
```
Leggilo da sinistra a destra: `conversazione[-1]` è l'ultimo dizionario e `["content"]` è il suo testo.

## 4. Tuple: liste che non si possono modificare
```python
forma = (28, 28)       # un'immagine 28x28 pixel
righe, colonne = forma # "spacchettamento": righe=28, colonne=28
forma[0] = 30          # 💥 TypeError: le tuple non si modificano
```

## 5. Set: elementi unici
```python
parole = ["il", "gatto", "il", "cane"]
set(parole)            # {"il", "gatto", "cane"}  -> duplicati spariti
len(set(parole))       # 3 parole diverse

a = {"ciao", "mondo"}
b = {"mondo", "ai"}
a & b      # {"mondo"}               -> intersezione (in comune)
a | b      # {"ciao", "mondo", "ai"} -> unione
```

## Ora tocca a te
```powershell
python modulo-01-python\esercizi_02.py
```
Sono 8 esercizi. Nessuno richiede cicli `for`: bastano gli strumenti di questa lezione.
