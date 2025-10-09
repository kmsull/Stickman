# Grappling Hook System - Technical Overview

This document provides technical details about the simplified grappling hook mechanics.

## Table of Contents
- [Controls Overview](#controls-overview)
- [Hook Throwing](#hook-throwing)
- [Swinging Mechanics](#swinging-mechanics)
- [Rope Length Adjustment](#rope-length-adjustment)
- [Release and Jump](#release-and-jump)
- [Physics Details](#physics-details)
- [Technical Implementation](#technical-implementation)

---

## Controls Overview

### Key Bindings
- **Left Mouse Click**: Throw/retract grappling hook
- **W** (while grappled): Shorten rope length
- **S** (while grappled): Lengthen rope length
- **Space** (while grappled): Release and jump off
- **A/D**: Move left/right (creates swing momentum when grappled)

---

## Hook Throwing

![Hook Throwing](visual-guide/gifs/new_01_hook_throwing.png)

The grappling hook is thrown from the player position toward the mouse cursor location:
- Click to throw the hook
- Hook flies in a **straight line** at 20 pixels per frame
- Automatically attaches when it hits a platform
- Simple line visual connects player to hook point

---

## Swinging Mechanics

![Hook Attached](visual-guide/gifs/new_02_hook_attached.png)

Once attached, the player swings like a pendulum around the hook point:
- Press **A** to swing left
- Press **D** to swing right
- Physics automatically applies:
  - Gravity (0.3 acceleration when grappled)
  - Fixed distance constraint (rope length)
  - Velocity projection to maintain circular motion
- Player is constrained to a circle around the hook point

![Pendulum Swinging](visual-guide/gifs/new_03_swinging.png)

The diagram above shows the natural pendulum motion as the player swings from left to right around the hook point.

---

## Rope Length Adjustment

![Rope Length Adjustment](visual-guide/gifs/new_04_rope_adjustment.png)

Players can adjust the rope length dynamically:
- Press **W** to shorten rope (pull up toward hook)
- Press **S** to lengthen rope (lower down)
- Minimum length: 50 pixels
- Maximum length: 800 pixels
- Adjustment speed: 2 pixels per frame

---

## Release and Jump

Release the grappling hook to return to normal movement:
- Press **Space** to release hook
- Player gets a small upward velocity boost (-10 pixels/frame)
- Can throw new hook immediately after release
- All grappling state is cleanly reset

---

## Physics Details

### Simple Pendulum System
- **Gravity**: 0.5 normal, 0.3 when grappled
- **Throw Speed**: 20 pixels/frame
- **Constraint Method**: Distance-based circle constraint
- **Rope Visual**: Simple line between player and hook

### Performance
- Runs at 120 FPS smoothly
- Minimal computational overhead
- Reliable and predictable physics

---

## Technical Implementation

The grappling hook system uses:
- **Simple Pendulum Physics** - player constrained to circle around hook point
- **Fixed Distance Constraint** - maintains rope length using vector math
- **Velocity Projection** - removes velocity components pulling away from hook
- **pygame.Vector2** for all physics calculations

### Key Code Structure

```python
class GrapplingHook:
    def __init__(self):
        self.is_active = False
        self.hook_pos = None
        self.rope_length = 0
        
    def throw_hook(self, start_pos, target_pos):
        # Straight line throwing
        
    def update_player_swing(self, player):
        # Simple pendulum constraint
        
    def adjust_rope_length(self, direction, adjust_speed=2):
        # Dynamic length adjustment
        
    def release_hook(self):
        # Clean release
        
    def draw(self, screen, player_pos):
        # Simple line visual
```

The system prioritizes **simplicity and reliability** over complex rope simulation, resulting in more predictable and enjoyable gameplay.

See the [main README](../README.md) for getting started and basic usage.
