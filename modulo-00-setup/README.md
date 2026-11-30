# Modulo 0 — Setup dell'ambiente

Buona notizia: sul tuo PC hai già **Python 3.11**, **Git 2.43** e **VS Code**. Ci mancano solo 4 passi.

## 1. Estensione Python in VS Code
Apri VS Code → icona Estensioni (Ctrl+Shift+X) → cerca **Python** (di Microsoft) → Installa.

## 2. Crea la cartella del corso e un ambiente virtuale
Un *ambiente virtuale* (venv) è una "scatola" isolata dove installi le librerie di un progetto senza sporcare il resto del PC. Ogni AI Engineer lo usa per ogni progetto.

Nel terminale PowerShell, dentro la cartella del corso:

```powershell
python -m venv .venv
```

```powershell
.\.venv\Scripts\Activate.ps1
```

Se vedi `(.venv)` all'inizio della riga, sei dentro. Per uscire: `deactivate`.

> Se PowerShell dice che gli script sono disabilitati, chiedimelo: ti spiego cosa cambia prima di toccare qualsiasi impostazione.

## 3. Configura Git (una volta sola)

```powershell
git config --global user.name "Il tuo nome"
```

```powershell
git config --global user.email "la-tua-email"
```

## 4. Account GitHub
Crea un account gratuito su github.com (lo fai tu). Sarà il tuo portfolio: i recruiter guardano lì.

## Comandi del terminale da sapere
| Comando | Cosa fa |
|---|---|
| `pwd` | Mostra in che cartella sei |
| `ls` | Elenca i file |
| `cd nome` | Entra in una cartella |
| `cd ..` | Torna su di un livello |
| `mkdir nome` | Crea una cartella |
| `python file.py` | Esegue un programma Python |

## Progetto del modulo
Repository GitHub `ai-journey` con dentro questo corso. Lo facciamo insieme quando hai l'account.
