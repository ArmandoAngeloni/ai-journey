# Lezione 3 — Condizioni e cicli

**Perché conta per l'AI:** addestrare un modello significa ripetere migliaia di volte lo stesso passo (un ciclo). Valutare un modello significa scorrere tutte le previsioni e contare quelle giuste (un ciclo con un contatore). Un agente AI è letteralmente un ciclo: *pensa → usa uno strumento → guarda il risultato → ripeti finché ha finito*.

## 1. Condizioni: if / elif / else
```python
def tipo_modello(prezzo):
    if prezzo < 2:
        return "economico"
    elif prezzo < 10:          # "else if": controllato solo se il primo è falso
        return "intermedio"
    else:
        return "premium"
```
Python controlla le condizioni **dall'alto verso il basso** e si ferma alla **prima vera**. L'ordine conta!

Operatori logici:
```python
eta >= 18 and ha_patente      # entrambe vere
giorno == "sab" or giorno == "dom"   # almeno una vera
not attivo                    # inverte True/False
```

## 2. Il ciclo for: "per ogni elemento..."
```python
modelli = ["haiku", "sonnet", "opus"]
for modello in modelli:
    print(f"Provo il modello {modello}")
```
Funziona su qualsiasi cosa "scorribile":
```python
for lettera in "ciao":        # stringa -> una lettera alla volta
    print(lettera)

listino = {"haiku": 1.0, "opus": 15.0}
for nome, prezzo in listino.items():    # dizionario -> coppie chiave, valore
    print(f"{nome} costa {prezzo}$")

for i in range(3):            # range(3) -> 0, 1, 2
    print(f"Epoca di training {i}")
```

## 3. Il pattern più importante: l'accumulatore
Quasi ogni ciclo che scriverai segue questo schema: **parti da un valore vuoto → aggiorni a ogni giro → restituisci alla fine**.

```python
# Sommare
totale = 0
for voto in [7, 8, 9]:
    totale += voto            # uguale a: totale = totale + voto

# Costruire una lista
lunghe = []
for parola in ["ai", "machine", "learning"]:
    if len(parola) > 3:
        lunghe.append(parola)     # ["machine", "learning"]

# Costruire una stringa
pulita = ""
for c in "Ciao!!":
    if c.isalnum():           # True se è una lettera o una cifra
        pulita += c           # "Ciao"

# Contare con un dizionario
conteggi = {}
for parola in ["ai", "ml", "ai"]:
    conteggi[parola] = conteggi.get(parola, 0) + 1    # {"ai": 2, "ml": 1}
```
L'ultima riga è un trucco classico: `.get(parola, 0)` restituisce il conteggio attuale, o 0 se la parola è nuova.

## 4. zip ed enumerate: scorrere due cose insieme
```python
previsioni = ["gatto", "cane", "gatto"]
etichette  = ["gatto", "gatto", "gatto"]

for prev, vero in zip(previsioni, etichette):     # a coppie
    print(prev == vero)                           # True, False, True

for i, msg in enumerate(["ciao", "come va?"]):    # con il numero di posizione
    print(i, msg)                                 # 0 ciao / 1 come va?
```

## 5. break, continue e while
```python
for parola in testo.split():
    if parola == "":
        continue      # salta al prossimo giro
    if parola == "STOP":
        break         # esce dal ciclo

tentativi = 0
while tentativi < 3:              # ripete finché la condizione è vera
    tentativi += 1                # ⚠️ se dimentichi questa riga: ciclo infinito!
```
`reversed(lista)` scorre una lista dall'ultimo elemento al primo, senza modificarla.

## 6. Bonus: list comprehension (la forma compatta)
```python
lunghe = [p for p in parole if len(p) > 3]
# è identico al ciclo "Costruire una lista" qui sopra, in una riga
```
Non è obbligatoria: usala solo quando il ciclo è semplice e resta leggibile.

## Ora tocca a te
```powershell
python modulo-01-python\esercizi_03.py
```
7 esercizi. Nell'esercizio 3 costruirai finalmente il **filtro di sicurezza** di cui abbiamo parlato.
L'esercizio 7 ⭐ è difficile: è il problema reale di ogni chatbot con memoria limitata.
