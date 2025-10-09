# Stickman
An adventure game based around a stickman, a grapple, and the need to explore!

## Features

- **Physics-Based Grappling Hook**: Swing, climb, and navigate using a realistic rope physics system
- **Platforming Gameplay**: Jump and grapple across challenging levels
- **Smooth Controls**: Responsive WASD movement with grappling mechanics

## Grappling Hook Mechanics

The game features a complete physics-based grappling hook system with:
- Hook throwing toward mouse cursor
- Realistic rope swinging with pendulum physics
- Rope climbing (W/S keys)
- Release and jump mechanics (Space key)

**[📖 View Visual Guide with Animated GIFs](docs/GRAPPLING_MECHANICS.md)**

## Controls

| Key | Action |
|-----|--------|
| **A/D** | Move left/right |
| **Space** | Jump (or release from rope when grappled) |
| **W/S** | Climb up/down rope (when grappled) |
| **Left Click** | Throw/retract grappling hook |
| **Shift+A/D** | Sprint |

## Getting Started

1. Install dependencies:
   ```bash
   pip install pygame
   ```

2. Run the game:
   ```bash
   python game_window.py
   ```

## How to Play

1. Use **WASD** to move around
2. **Click** to throw your grappling hook toward the cursor
3. Once attached, use **A/D** to swing and **W/S** to climb
4. Press **Space** to release and jump off the rope
5. Navigate platforms and explore the level!
