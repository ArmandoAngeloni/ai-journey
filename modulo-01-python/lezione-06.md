# Lezione 6 — Moduli, pacchetti e pip

**Perché conta per l'AI:** nessuno scrive un modello da zero. Il lavoro di un AI Engineer è **combinare librerie** già pronte:
```python
import numpy as np                              # calcolo con vettori e matrici
import pandas as pd                             # tabelle di dati
from sklearn.linear_model import LogisticRegression
import anthropic                                # le API di Claude
```
Oggi impari come funziona `import`, come scrivere **i tuoi** moduli e come installare librerie con `pip`.

## 1. Cos'è un modulo
Un **modulo** è semplicemente **un file `.py`**. Tutto quello che c'è dentro (funzioni, classi, variabili) si può usare da un altro file con `import`.

Python ha già centinaia di moduli pronti: la **libreria standard** ("batterie incluse").

## 2. Tre modi di importare
```python
import math                       # 1. importi il modulo intero
math.sqrt(16)                     #    -> 4.0   (usi modulo.nome)

from math import sqrt, exp        # 2. importi solo alcuni nomi
sqrt(16)                          #    -> 4.0   (niente prefisso)

import numpy as np                # 3. importi con un soprannome (alias)
np.mean([1, 2, 3])                #    -> 2.0
```
- Il modo 1 è il più chiaro: leggendo `math.sqrt` sai da dove arriva `sqrt`.
- Il modo 3 si usa per nomi lunghi. Alcuni alias sono **convenzioni** che vedrai ovunque: `np` per numpy, `pd` per pandas, `plt` per matplotlib.
- ❌ Evita `from math import *`: importa tutto alla cieca e non sai più da dove arrivano i nomi.

## 3. Moduli della libreria standard utili per l'AI
```python
import math
math.exp(1)                       # 2.718...  (serve per la funzione sigmoide!)
math.log(10)                      # logaritmo naturale (serve per le loss function)

from collections import Counter
Counter(["gatto", "cane", "gatto"])          # Counter({'gatto': 2, 'cane': 1})
Counter("a b a".split()).most_common(1)      # [('a', 2)]  -> lista di tuple

import random
random.seed(42)                   # fissa il "seme": stessi numeri casuali ogni volta
random.shuffle(lista)             # mescola la lista (la MODIFICA, restituisce None!)

from pathlib import Path
cartella = Path("dati")
for f in cartella.glob("*.csv"):  # tutti i file .csv della cartella
    print(f.name)                 # solo il nome: "vendite.csv"
```
> 💡 **Perché `random.seed`?** In ML mescoli i dati in modo casuale, ma vuoi risultati **riproducibili**: con lo stesso seed, chi rilancia il tuo codice ottiene esattamente gli stessi numeri. Vedrai `random_state=42` in scikit-learn ovunque.

Ti ricordi `conta_parole` della Lezione 3? `Counter` lo fa in una riga. **Prima di scrivere una funzione, controlla se esiste già.**

## 4. Scrivere il tuo modulo
Crea un file `strumenti_ai.py`:
```python
# strumenti_ai.py
def stima_token(testo):
    return len(testo) // 4
```
Da un altro file **nella stessa cartella**:
```python
import strumenti_ai
strumenti_ai.stima_token("Ciao a tutti")     # -> 3
```
Python cerca i moduli prima nella **cartella dello script** che stai eseguendo, poi nella libreria standard, poi nei pacchetti installati.

⚠️ **Errore classico:** non chiamare mai un tuo file come un modulo esistente (`random.py`, `json.py`, `numpy.py`...). Python importerebbe il **tuo** file al posto di quello vero, con errori molto strani.

## 5. `if __name__ == "__main__":`
Quando importi un modulo, Python **esegue tutto il file**. Se dentro c'è un `print` di prova, comparirà a ogni `import`. Per evitarlo:
```python
# strumenti_ai.py
def stima_token(testo):
    return len(testo) // 4

if __name__ == "__main__":
    # parte SOLO con:  python strumenti_ai.py
    # NON parte con:   import strumenti_ai
    print(stima_token("Prova veloce"))
```
- `__name__` è una variabile che Python crea da solo per ogni file.
- Se lanci il file direttamente vale `"__main__"`; se lo importi vale il nome del modulo (`"strumenti_ai"`).

L'hai già visto: è in fondo a tutti i tuoi file di esercizi!

## 6. Pacchetti
Un **pacchetto** è una **cartella di moduli**. Per questo scrivi `from sklearn.linear_model import ...`: `sklearn` è una cartella, `linear_model` un modulo al suo interno.

## 7. pip: installare librerie esterne
numpy, pandas, scikit-learn **non** sono nella libreria standard: si installano da internet (dal sito PyPI) con **pip**.

**Prima di tutto attiva il venv**, così le librerie finiscono nel progetto e non in tutto il computer:
```powershell
.venv\Scripts\Activate.ps1          # vedi (.venv) all'inizio della riga
pip install numpy                   # installa
pip list                            # cosa c'è installato
pip freeze > requirements.txt       # salva la lista con le versioni esatte
pip install -r requirements.txt     # (su un altro PC) reinstalla tutto da quella lista
```
- Il **venv** è la "scatola" del progetto: ogni progetto ha le sue librerie, con le sue versioni, senza conflitti.
- `requirements.txt` va su Git; la cartella `.venv` **no** (è già nel tuo `.gitignore`). Chi clona il repo ricrea l'ambiente con `pip install -r requirements.txt`.

## 8. Un assaggio di numpy
```python
import numpy as np
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
a + b              # array([5, 7, 9])   somma elemento per elemento, senza cicli!
np.dot(a, b)       # 32  = 1*4 + 2*5 + 3*6   (prodotto scalare)
```
Il **prodotto scalare** è l'operazione più importante dell'AI: le reti neurali sono fatte di milioni di prodotti scalari, e serve a misurare quanto due **embedding** (frasi trasformate in vettori) si somigliano. Lo approfondiremo nel Modulo 2.

## Ora tocca a te
```powershell
python modulo-01-python\esercizi_06.py
```
6 esercizi: quattro con la libreria standard, uno in cui **crei il tuo modulo** `strumenti_ai.py`, e uno ⭐ in cui **installi numpy con pip**.
