# Stickman
An adventure game based around a stickman, a grapple, and the need to explore!

## Features

- **Simple Grappling Hook**: Throw, swing, and navigate using pendulum-based physics
- **Platforming Gameplay**: Jump and grapple across challenging levels
- **Smooth Controls**: Responsive WASD movement with grappling mechanics

## Grappling Hook Mechanics

The game features a streamlined grappling hook system with:
- Hook throwing toward mouse cursor in a straight line
- Simple pendulum swinging physics
- Rope length adjustment (W/S keys)
- Release and jump mechanics (Space key)
- Clean visual feedback with a simple line rope

### 🎮 See It In Action

- **[📖 Visual Guide with Animated GIFs](docs/visual-guide/ROPE_MECHANICS.md)** - See each mechanic demonstrated with gameplay GIFs
- **[📋 Technical Documentation](docs/GRAPPLING_MECHANICS.md)** - Detailed technical implementation guide

## Controls

| Key | Action |
|-----|--------|
| **A/D** | Move left/right |
| **Space** | Jump (or release from rope when grappled) |
| **W/S** | Adjust rope length (when grappled) |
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
3. Once attached, the hook constrains you in a pendulum motion - use **A/D** to swing
4. Use **W/S** to shorten/lengthen the rope
5. Press **Space** to release and jump off the rope
6. Navigate platforms and explore the level!

## Development

### Contributing with GitHub Copilot

This project uses GitHub Copilot coding agent for consistent development practices. All Copilot agent contributions follow the standards defined in [`.github/copilot-instructions.md`](.github/copilot-instructions.md), which ensures:

- **Consistent code quality**: Simple, debuggable implementations integrated with existing systems
- **Aligned documentation**: Docs stay current with code changes, with automatic cleanup of outdated references
- **Incremental development**: Test each phase before adding complexity
- **Performance standards**: Maintain 60fps gameplay with optimized implementations

For developers using Copilot, these instructions automatically guide the agent to follow project conventions, maintain documentation alignment, and implement features that integrate cleanly with the existing Player class and physics system.
