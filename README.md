# Asteroids

A minimal Asteroids clone built with Python and Pygame. Asteroids spawn from the edges of the screen, split when shot, and end the game on contact with the player.

![Gameplay screenshot](screenshot.png)

## Features

- Ship rotation, thrust, and shooting with a cooldown
- Asteroids that spawn continuously and split into smaller ones
- Circle-based collision detection
- Optional JSONL logging of game state and events (for debugging or analysis)

## Controls

| Key     | Action   |
| ------- | -------- |
| `A` / `D` | Rotate   |
| `W` / `S` | Move     |
| `Space` | Shoot    |

## Getting Started

Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run main.py
```

Or with pip:

```bash
pip install pygame
python main.py
```

## Project Structure

| File               | Purpose                              |
| ------------------ | ------------------------------------ |
| `main.py`          | Game loop and entry point            |
| `player.py`        | Player ship logic                    |
| `asteroid.py`      | Asteroid behavior and splitting      |
| `asteroidfield.py` | Asteroid spawning                    |
| `shot.py`          | Projectiles                          |
| `circleshape.py`   | Shared circle shape and collisions   |
| `constants.py`     | Tunable game constants               |
| `logger.py`        | JSONL state/event logging            |

## License

MIT
