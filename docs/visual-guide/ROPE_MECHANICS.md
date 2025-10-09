# 🎮 Rope Mechanics - Visual Guide

A comprehensive visual documentation of the grappling hook and rope mechanics in Stickman.

> **Note**: This guide uses animated GIFs to demonstrate each mechanic in action. If you're viewing this on GitHub, the GIFs will play automatically.

---

## Table of Contents
- [1. Basic Hook Throwing](#1-basic-hook-throwing)
- [2. Pendulum Swinging](#2-pendulum-swinging)
- [3. Hook Release](#3-hook-release)
- [4. Failed Hook Attempts](#4-failed-hook-attempts)
- [5. Platform Interaction](#5-platform-interaction)
- [6. Rope Length Adjustment](#6-rope-length-adjustment)
- [7. Movement Controls](#7-movement-controls)
- [Recording Your Own](#recording-your-own)

---

## 1. Basic Hook Throwing

### What's Happening
The grappling hook is thrown from the player position toward the mouse cursor location in a straight line.

![Basic Hook Throw](gifs/01_hook_throwing.gif)

### Technical Details
- **Hook Speed**: 20 pixels per frame
- **Trajectory**: Straight line from player to mouse cursor
- **Attachment**: Automatic when hook collides with a platform
- **Visual Feedback**: Line visualization from player to hook

### Controls Used
- **Left Mouse Click**: Throw hook toward cursor position

### Code Reference
```python
# In grapple/grappling_hook.py
def throw_hook(self, start_pos, target_pos):
    """Simple straight line hook throwing"""
    # Hook flies at 20 px/frame toward target
```

---

## 2. Pendulum Swinging

### What's Happening
Once the hook attaches to a platform, the player becomes constrained to swing in a circular arc around the hook point, creating natural pendulum physics.

![Pendulum Swing](gifs/02_swinging.gif)

### Technical Details
- **Physics Model**: Simple pendulum with fixed rope length
- **Gravity**: 0.3 acceleration when grappled (reduced from normal 0.5)
- **Constraint**: Player position maintained at fixed distance from hook point
- **Velocity Projection**: Components pulling away from hook are removed

### Controls Used
- **A**: Apply force to swing left
- **D**: Apply force to swing right
- Natural gravity creates the pendulum arc

### Physics Explained
The player is constrained to move in a circle around the hook point:
1. Distance from hook is constantly maintained (rope length)
2. Velocity components pulling away from the hook are projected out
3. Gravity and player input create swinging momentum
4. The result is smooth, predictable pendulum motion

---

## 3. Hook Release

### What's Happening
Releasing the hook returns the player to normal movement mode with a small upward velocity boost.

![Hook Release](gifs/04_release_jump.gif)

### Technical Details
- **Release Velocity**: -10 pixels/frame upward boost
- **State Reset**: All grappling state is cleanly cleared
- **Immediate Reuse**: Can throw a new hook instantly after release

### Controls Used
- **Space**: Release hook and jump off the rope

### Use Cases
- Jumping to reach higher platforms
- Gaining momentum for precise landings
- Quick transitions between grappling points

---

## 4. Failed Hook Attempts

### What's Happening
When the hook doesn't connect with a platform, it simply disappears after traveling its maximum distance.

<!-- ![Failed Hook](gifs/failed-hook.gif) -->
> **Note**: GIF for failed hook attempts to be recorded.

### Technical Details
- **Max Distance**: Hook disappears if no collision detected
- **No Penalty**: Can immediately throw another hook
- **Visual Feedback**: Hook point fades when connection fails

### Common Scenarios
- Throwing into empty space
- Aiming too far from platforms
- Targeting non-grappable surfaces

---

## 5. Platform Interaction

### What's Happening
The hook interacts with all platform surfaces, attaching to the first collision point.

![Platform Interaction](gifs/05_multi_platform.gif)

### Technical Details
- **Collision Detection**: Sprite-based collision with platform group
- **Attachment Point**: Exact collision location becomes hook anchor
- **Multiple Platforms**: Hook attaches to first platform hit along trajectory

### Platform Types
Currently, all platforms are grappable. The hook attaches to:
- Horizontal platforms
- Platforms at different heights
- Platforms of varying widths

---

## 6. Rope Length Adjustment

### What's Happening
While grappled, players can dynamically adjust the rope length to pull closer or lower away from the hook point.

![Rope Adjustment](gifs/03_climbing.gif)

### Technical Details
- **Minimum Length**: 50 pixels
- **Maximum Length**: 800 pixels
- **Adjustment Speed**: 2 pixels per frame
- **Smooth Transition**: Length changes while maintaining physics

### Controls Used
- **W** (while grappled): Shorten rope (pull up toward hook)
- **S** (while grappled): Lengthen rope (lower down)

### Strategic Uses
- Pull up to reach higher platforms
- Lower down to access areas below
- Adjust swing radius for precise movement

---

## 7. Movement Controls

### Normal Movement (Not Grappled)

![Normal Movement](gifs/00_controls.gif)

**Controls:**
- **A/D**: Walk left/right
- **Shift+A/D**: Sprint
- **Space**: Jump
- **S**: Duck (visual only)

**Physics:**
- Gravity: 0.5 acceleration
- Ground friction: -0.12
- Air control: Full directional control

### Grappled Movement

![Grappled Movement](gifs/02_swinging.gif)

**Controls:**
- **A/D**: Apply swing force left/right
- **W/S**: Adjust rope length
- **Space**: Release and jump

**Physics:**
- Gravity: 0.3 acceleration (reduced)
- Constrained to circular motion around hook
- Momentum-based swinging

---

## Recording Your Own

Want to capture your own gameplay GIFs? See the [Recording Instructions](recording-instructions.md) for:
- Recommended tools and software
- Optimal GIF settings for GitHub
- Step-by-step recording process
- Converting and optimizing GIFs

---

## Technical Reference

For detailed technical implementation, see:
- [Grappling Mechanics Technical Docs](../GRAPPLING_MECHANICS.md)
- [Implementation Summary](../IMPLEMENTATION_SUMMARY.md)
- [Main README](../../README.md)

### Key Code Files
- `grapple/grappling_hook.py` - Hook physics and mechanics
- `game_window.py` - Game loop and input handling
- `player/stickman_player.py` - Player movement and state

---

## Maintenance Notes

**When to Update This Guide:**
- When rope physics are modified (update relevant GIF)
- When new mechanics are added (create new section)
- When controls change (update control sections)
- When visual feedback is altered (re-record affected GIFs)

See [Recording Instructions](recording-instructions.md) for the update workflow.

---

*Last Updated: [Date when GIFs were recorded]*
*Game Version: Current development version*
