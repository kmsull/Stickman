# Grappling Hook System - Visual Guide

This document demonstrates the grappling hook mechanics in action through animated GIFs.

## Table of Contents
- [Controls Overview](#controls-overview)
- [Hook Throwing](#hook-throwing)
- [Swinging Mechanics](#swinging-mechanics)
- [Climbing](#climbing)
- [Release and Jump](#release-and-jump)
- [Multi-Platform Navigation](#multi-platform-navigation)

---

## Controls Overview

![Controls](gifs/00_controls.gif)

### Key Bindings
- **Left Mouse Click**: Throw/retract grappling hook
- **W** (while grappled): Climb up rope
- **S** (while grappled): Climb down rope
- **Space** (while grappled): Release and jump off
- **A/D**: Move left/right (creates swing momentum when grappled)

---

## Hook Throwing

![Hook Throwing](gifs/01_hook_throwing.gif)

The grappling hook is thrown from the player position toward the mouse cursor location:
- Click to throw the hook
- Hook flies at 20 pixels per frame
- Automatically attaches when it hits a platform
- Rope is created with physics-based segments

---

## Swinging Mechanics

![Swinging](gifs/02_swinging.gif)

Once attached, the player swings naturally like a pendulum:
- Press **A** to swing left
- Press **D** to swing right
- Physics automatically applies:
  - Gravity (0.5 acceleration)
  - Centripetal forces for realistic swinging
  - Rope length constraint
- Build momentum to reach distant platforms

---

## Climbing

![Climbing](gifs/03_climbing.gif)

Climb up and down the rope while grappled:
- Press **W** to climb up toward the hook (2 pixels/frame)
- Press **S** to climb down away from the hook (2 pixels/frame)
- Climbing changes the effective rope length
- Use climbing to adjust height and swing radius

---

## Release and Jump

![Release and Jump](gifs/04_release_jump.gif)

Release from the rope at any time:
- Press **Space** to release and jump off
- Upward velocity boost (-10) helps reach platforms
- Use momentum from swinging for longer jumps
- Click mouse to release without jumping

---

## Multi-Platform Navigation

![Multi-Platform Navigation](gifs/05_multi_platform.gif)

Combine all mechanics to navigate between platforms:
1. Throw hook to first platform
2. Swing and build momentum
3. Release at the right moment
4. Throw new hook mid-air to next platform
5. Chain movements to traverse complex levels

---

## Physics Details

### Rope System
- **Segment Length**: 10 pixels per segment
- **Gravity**: 0.5 acceleration (0.3 when grappled)
- **Constraints**: Distance-based to prevent stretching
- **Collision**: Segments interact with platforms

### Performance
- Runs at 60+ FPS
- Handles 200+ rope segments smoothly
- Optimized constraint-based physics

---

## Tips and Tricks

### For Swinging
- Build momentum gradually by pressing A/D in sync with your swing
- Release at the peak of your swing for maximum distance
- Use gravity to your advantage on downswings

### For Climbing
- Climb up to reduce rope length and get closer to platforms
- Climb down to increase swing radius for wider arcs
- Combine climbing with swinging for precise positioning

### For Navigation
- Plan your hook throws - look for good anchor points
- Use release jumps to chain multiple grapples
- Practice timing your releases for optimal trajectory

---

## Technical Implementation

The grappling hook system uses:
- **Verlet Integration** for stable rope physics
- **Distance Constraints** to maintain rope integrity
- **Centripetal Forces** for realistic pendulum motion
- **pygame.Vector2** for all physics calculations

See the [main README](../README.md) for code examples and API documentation.
