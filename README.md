# Memory Game — Computer Sciences I (2026-III)

Juego de memoria para dos jugadores (humano vs. computador) en Python y Pygame.
El oponente usa una **lista doblemente enlazada** como memoria de las cartas
reveladas para encontrar parejas.

**Equipo 5:** Cusba Marin Gabriel Mateo, Herreño Cifuentes Dilan Santiago

## Requisitos
- Python 3.9+
- pygame (`pip install pygame`)

## Cómo ejecutar
    python src/main.py

## Reglas
- Tablero 4x4 con 8 parejas, todas las cartas empiezan boca abajo.
- En su turno, el jugador voltea dos cartas.
- Si coinciden, suma un punto y conserva el turno; si no, el turno pasa al rival.
- Gana quien tenga más parejas al final. Con la partida terminada, `R` o el botón reinicia.

## Pruebas y benchmark
    python src/tests.py
    python experiments/benchmark.py   # genera results/benchmark.txt

## Estructura
- `src/`: código (`game.py`, `opponent.py`, `ui.py`, `main.py`, `tests.py`)
- `experiments/`: simulaciones, `results/`: salidas, `docs/`: reporte técnico