# Lezione 1 — Variabili, tipi e funzioni

**Perché conta per l'AI:** ogni programma AI, dal più semplice chatbot a un modello che prevede prezzi, è fatto di dati (variabili) trasformati da funzioni. Un prompt per un LLM è una stringa. Un dataset è una lista di dizionari. Una previsione è un float.

## 1. Variabili e tipi
Una variabile è un'etichetta attaccata a un valore.

```python
nome = "Armando"        # str   -> testo
eta = 35                # int   -> numero intero
temperatura = 0.7       # float -> numero decimale (es. la "temperature" di un LLM!)
attivo = True           # bool  -> vero/falso
niente = None           # NoneType -> "nessun valore"

print(type(temperatura))  # <class 'float'>
```

Conversioni:
```python
int("42")      # 42
float("3.5")   # 3.5
str(10)        # "10"
```

## 2. Stringhe: il pane quotidiano degli LLM
```python
domanda = "Cos'è il RAG?"
prompt = f"Rispondi in italiano in modo semplice: {domanda}"   # f-string
print(prompt)

testo = "  Ciao Mondo  "
testo.strip()      # "Ciao Mondo"   (toglie spazi ai lati)
testo.lower()      # "  ciao mondo  "
testo.split()      # ["Ciao", "Mondo"]
len("ciao")        # 4
```

## 3. Funzioni
Una funzione è un pezzo di codice con un nome, che riceve input e restituisce output.

```python
def saluta(nome):
    return f"Ciao {nome}!"

messaggio = saluta("Armando")   # "Ciao Armando!"
```

Parametri con valore di default:
```python
def costo_token(token, prezzo_per_milione=3.0):
    return token / 1_000_000 * prezzo_per_milione

costo_token(500_000)          # 1.5
costo_token(500_000, 15.0)    # 7.5
```

**`return` vs `print`:** `print` mostra a schermo, `return` *restituisce* il valore a chi ha chiamato la funzione, così lo puoi riusare. Nei test controlliamo sempre il `return`.

## 4. Condizioni (anteprima)
```python
def giudica_voto(voto):
    if voto >= 6:
        return "promosso"
    else:
        return "bocciato"
```

## Ora tocca a te
Apri `esercizi_01.py`, completa le funzioni dove c'è `# SCRIVI QUI`, poi:

```powershell
python esercizi_01.py
```

Ogni esercizio risolto stampa ✅. Le soluzioni sono in `soluzioni/`, ma guardale solo dopo averci provato davvero.
