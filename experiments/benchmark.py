"""
Computer Science I - Semestre 2026-3
Equipo: 5
Juego: Memory Game (Doubly linked list para gestion de cartas)
Integrantes: Dilan Herreño Y mateo Cusba

Script: benchmark.py
Simula partidas automáticas (sin interfaz gráfica) de MemoryAI contra un
jugador aleatorio y guarda los resultados en results/benchmark.txt.
"""

import random
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from opponent import MemoryAI  # noqa: E402

# ---------- configuración del experimento ----------
ROWS, COLS = 4, 4          # tablero 4x4 -> 8 parejas
NUM_GAMES = 100
SEED = 2026
OUTPUT_FILE = ROOT / "results" / "benchmark.txt"


def play_game(rng, ai_starts, use_memory=True, ai_kwargs=None):
    """Simula una partida completa. Retorna un dict con el resultado.

    Jugador "A" = MemoryAI (o jugador aleatorio si use_memory=False,
    sirve como línea base). Jugador "B" = aleatorio.
    Regla: quien encuentra una pareja conserva el turno.
    """
    positions = [(r, c) for r in range(ROWS) for c in range(COLS)]
    values = list(range(len(positions) // 2)) * 2
    rng.shuffle(values)
    board = dict(zip(positions, values))

    available = set(positions)
    ai = MemoryAI(seed=rng.randrange(10**9), **(ai_kwargs or {}))
    scores = {"A": 0, "B": 0}
    turn = "A" if ai_starts else "B"
    turns = 0

    while available:
        avail_list = sorted(available)
        turns += 1

        if turn == "A" and use_memory:
            first = ai.choose_first_card(avail_list)
            v1 = board[first]
            ai.observe_card(v1, first)
            second = ai.choose_second_card(first, v1, avail_list)
            v2 = board[second]
            ai.observe_card(v2, second)
        else:
            first, second = rng.sample(avail_list, 2)
            v1, v2 = board[first], board[second]
            # La IA ve todas las cartas que se voltean, también las del rival
            ai.observe_card(v1, first)
            ai.observe_card(v2, second)

        if v1 == v2:                      # pareja: suma punto y conserva turno
            scores[turn] += 1
            available.discard(first)
            available.discard(second)
            ai.notify_match(first, second)
        else:
            turn = "B" if turn == "A" else "A"

    return {"A": scores["A"], "B": scores["B"], "turns": turns}


def run_experiment(num_games, use_memory, seed, ai_kwargs=None):
    rng = random.Random(seed)
    wins_a = wins_b = draws = 0
    total_a = total_b = total_turns = 0

    for i in range(num_games):
        result = play_game(rng, ai_starts=(i % 2 == 0),
                           use_memory=use_memory, ai_kwargs=ai_kwargs)
        total_a += result["A"]
        total_b += result["B"]
        total_turns += result["turns"]
        if result["A"] > result["B"]:
            wins_a += 1
        elif result["B"] > result["A"]:
            wins_b += 1
        else:
            draws += 1

    return {
        "wins_a": wins_a, "wins_b": wins_b, "draws": draws,
        "avg_a": total_a / num_games, "avg_b": total_b / num_games,
        "avg_turns": total_turns / num_games,
    }


def format_block(title, stats, label_a):
    n = NUM_GAMES
    return "\n".join([
        title,
        "-" * len(title),
        f"{label_a} gana:        {stats['wins_a']:>3} ({stats['wins_a'] / n:.0%})",
        f"Aleatorio gana:   {stats['wins_b']:>3} ({stats['wins_b'] / n:.0%})",
        f"Empates:          {stats['draws']:>3} ({stats['draws'] / n:.0%})",
        f"Parejas promedio {label_a}: {stats['avg_a']:.2f}",
        f"Parejas promedio Aleatorio: {stats['avg_b']:.2f}",
        f"Turnos promedio por partida: {stats['avg_turns']:.1f}",
    ])


LEVELS = {
    "Memoria completa": {},
    "Medio (límite 6, olvido 15%)": {"memory_limit": 6, "forget_prob": 0.15},
    "Fácil (límite 3, olvido 35%)": {"memory_limit": 3, "forget_prob": 0.35},
}


def main():
    blocks = []
    for name, kwargs in LEVELS.items():
        stats = run_experiment(NUM_GAMES, use_memory=True, seed=SEED, ai_kwargs=kwargs)
        blocks.append(format_block(f"MemoryAI - {name} vs Aleatorio", stats, "MemoryAI"))

    base_stats = run_experiment(NUM_GAMES, use_memory=False, seed=SEED)
    blocks.append(format_block("Línea base: Aleatorio vs Aleatorio", base_stats, "Aleatorio A"))

    header = [
        "BENCHMARK - Memory Game (MemoryAI vs jugador aleatorio)",
        "=" * 55,
        f"Fecha: {datetime.now():%Y-%m-%d %H:%M}",
        f"Tablero: {ROWS}x{COLS} ({ROWS * COLS // 2} parejas) | "
        f"Partidas: {NUM_GAMES} | Semilla: {SEED}",
        "El primer turno se alterna entre ambos jugadores.",
        "",
    ]
    report = "\n".join(header) + "\n" + "\n\n".join(blocks) + "\n"

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(report, encoding="utf-8")
    print(report)
    print(f"Resultados guardados en {OUTPUT_FILE}")



if __name__ == "__main__":
    main()