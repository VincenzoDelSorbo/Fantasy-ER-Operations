# Fantasy ER Operations 🏥🚑🧙‍♂️

Gestione frenetica di un pronto soccorso in un mondo fantasy.

## Struttura del progetto

```
fantasy_er/
├── main.py                 # Entry point + menu CLI
├── config.py               # Costanti di bilanciamento
├── core/                   # Logica centrale
│   ├── __init__.py
│   ├── models.py           # Classi Paziente, Medico + patologie
│   ├── game_state.py       # Stato condiviso + lock
│   └── storage.py          # Persistenza JSON thread-safe
├── workers/                # Thread concorrenti
│   ├── __init__.py
│   ├── generator.py        # Genera pazienti automaticamente
│   ├── treatment.py        # Cura + cooldown
│   └── monitor.py          # Controlla morti e sconfitta
├── data/                   # File JSON di persistenza
│   ├── pazienti.json
│   └── risorse_ospedale.json
└── utils/                  # (vuoto, per future utility)
    └── __init__.py
```

## Come avviare

```bash
cd fantasy_er
python main.py
```

## Ordine di sviluppo consigliato

1. `config.py` + `core/models.py`
2. `core/storage.py`
3. `core/game_state.py`
4. `workers/generator.py`
5. `workers/treatment.py` + menu in `main.py`
6. `workers/monitor.py`
7. Specializzazioni (già incluse nel codice di base)

## Dipendenze

Solo libreria standard Python (`threading`, `json`, `dataclasses`, `time`, `random`).
Nessun package esterno richiesto.
