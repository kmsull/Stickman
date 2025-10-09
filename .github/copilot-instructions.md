# GitHub Copilot Coding Agent Instructions

This file contains repository-specific instructions for the GitHub Copilot coding agent to follow consistent rules and workflows for all future pull requests in the Stickman project.

---

## Pull Request Rules

- **Always update documentation when code changes affect user-facing features**
  - If a feature's behavior changes, update the corresponding documentation
  - Keep README.md, technical docs, and visual guides aligned with the codebase
  
- **Remove outdated documentation references when implementations change**
  - Clean up references to old implementations or removed features
  - Update code references in documentation when file names or structures change
  
- **Update README.md when new features or controls are added**
  - Add new controls to the controls table
  - Update feature descriptions to reflect new capabilities
  - Keep "How to Play" section current with gameplay changes
  
- **Ensure documentation stays aligned with actual codebase**
  - Verify that all code references in docs point to existing files and methods
  - Check that technical details match the actual implementation
  - Update version numbers or "Last Updated" dates when documentation changes
  
- **Check for and fix broken links in documentation files**
  - Test relative links between documentation files
  - Ensure GIF references point to existing files
  - Validate technical reference links to code files

---

## Grappling Hook Specific Rules

- **When grappling mechanics are modified, note that visual documentation may need updates**
  - Changes to physics constants (gravity, rope length limits, etc.) may require new GIFs
  - Update the visual guide at `docs/visual-guide/ROPE_MECHANICS.md` if behavior changes
  - Follow the maintenance checklist in `docs/visual-guide/MAINTENANCE_CHECKLIST.md`
  
- **If control schemes change, update all relevant documentation**
  - Update README.md controls table
  - Update visual guide control descriptions
  - Update technical documentation with new key bindings
  - Check `docs/GRAPPLING_MECHANICS.md` for control-related sections
  
- **When starting fresh implementations, clean up outdated documentation**
  - Remove documentation for old/removed implementations
  - Archive or delete obsolete technical references
  - Update file structure documentation if files are reorganized
  
- **Maintain the simple, clean documentation structure established in PR #7**
  - Keep documentation minimal and focused
  - Use clear, descriptive headings and sections
  - Maintain the visual guide format with GIFs, technical details, and code references
  - Follow the established file organization in `docs/` and `docs/visual-guide/`

---

## Documentation Standards

- **Keep documentation minimal and focused**
  - Write concise, clear explanations
  - Avoid redundant information across multiple files
  - Focus on what's necessary for users and developers
  
- **Remove duplicate or redundant documentation files**
  - Consolidate overlapping documentation
  - Keep a single source of truth for each topic
  - Cross-reference related documents instead of duplicating content
  
- **Use clear, descriptive commit messages**
  - Format: `<action>: <description>` (e.g., "Update: grappling hook rope length limits")
  - Include what was changed and why
  - Reference issue/PR numbers when applicable
  
- **Maintain consistent markdown formatting**
  - Use proper heading hierarchy (# for title, ## for sections, ### for subsections)
  - Use code blocks with language tags (```python, ```bash)
  - Use tables for structured data (controls, features, etc.)
  - Use bullet points and numbered lists consistently
  
- **Ensure relative links work correctly**
  - Test links between documentation files
  - Use relative paths (e.g., `../GRAPPLING_MECHANICS.md`)
  - Verify GIF paths in visual documentation
  - Check that README links to docs work from repository root

---

## Code Quality Standards

- **Use existing code style and patterns from the project**
  - Follow the pygame.Vector2 pattern for physics (pos, vel, acc)
  - Match indentation and formatting of existing code
  - Use similar naming conventions (snake_case for functions/variables)
  - Follow existing class structure patterns
  
- **Integrate cleanly with existing Player class and physics system**
  - Work with Player's `pos`, `vel`, `acc` Vector2 attributes
  - Respect the `is_grappled` state for player behavior
  - Maintain compatibility with player movement and jumping mechanics
  - Use the established gravity values (0.5 normal, 0.3 when grappled)
  
- **Test incrementally - get basic functionality working before adding complexity**
  - Start with minimal working implementation
  - Add features one at a time
  - Verify each addition works before proceeding
  - Avoid over-engineering or premature optimization
  
- **Use simple, debuggable approaches over complex solutions**
  - Prefer straightforward physics calculations
  - Use simple distance formulas and constraints
  - Keep code readable and maintainable
  - Add comments only when logic is non-obvious
  
- **Maintain compatibility with existing game loop and input handling**
  - Hook into the existing event loop in `game_window.py`
  - Work with pygame.key.get_pressed() for input
  - Use pygame.event for mouse clicks
  - Maintain 60fps performance target with clock.tick(60)

---

## Project-Specific Context

### Game Overview
- **This is a Stickman adventure game with grappling hook mechanics**
  - Focus on platforming and exploration gameplay
  - Grappling hook is the core mechanic for navigation
  - Simple, arcade-style physics for fun gameplay
  
### Technical Stack
- **Player class uses pygame.Vector2 for physics (pos, vel, acc)**
  - Position, velocity, and acceleration are Vector2 objects
  - Physics updates happen in player.move() method
  - Grappling constraints apply after player movement
  
- **Game uses WASD for movement, Space for jumping, mouse for aiming**
  - A/D: Move left/right
  - W/S: Adjust rope length when grappled (NOT for jumping/ducking)
  - Space: Jump (or release from rope when grappled)
  - Left Click: Throw/retract grappling hook
  - Shift+A/D: Sprint
  
- **Prioritize simple, reliable implementations over complex physics**
  - Simple pendulum physics, not full rope simulation
  - Distance constraint (circle) for player-hook relationship
  - Tangential velocity projection for swinging
  - Avoid segment-based rope systems or complex spring physics
  
- **Keep performance at 60fps for smooth gameplay**
  - Optimize collision detection
  - Use simple math operations
  - Avoid expensive calculations in game loop
  - Profile if performance issues arise

### Current Implementation
- **Grappling hook**: `grapple/simple_hook.py` - SimpleGrapplingHook class
- **Player**: `player/stickman_player.py` - Player class with grappling state
- **Game loop**: `game_window.py` - Main game loop and integration
- **Platforms**: `world/testing_level.py` - Platform and collision objects

---

## Workflow Standards

- **Make incremental changes and test each phase**
  - Phase 1: Plan and design
  - Phase 2: Implement minimal version
  - Phase 3: Test basic functionality
  - Phase 4: Add features incrementally
  - Phase 5: Final testing and documentation
  
- **Clean up unused imports and commented code**
  - Remove old commented-out implementations
  - Delete unused import statements
  - Remove debug print statements
  - Keep code clean and production-ready
  
- **Update file headers and documentation as needed**
  - Add/update module docstrings
  - Document class purposes and key methods
  - Include usage examples in docstrings when helpful
  - Keep inline comments minimal and meaningful
  
- **Ensure all new files follow project structure conventions**
  - Place grappling code in `grapple/` directory
  - Place player code in `player/` directory
  - Place world/level code in `world/` directory
  - Place documentation in `docs/` or `docs/visual-guide/`
  - Follow existing naming patterns (lowercase with underscores)

---

## Testing and Validation

- **Test basic functionality manually**
  - Run `python game_window.py` to test changes
  - Verify controls work as expected
  - Check that grappling mechanics feel responsive
  - Ensure no crashes or errors occur
  
- **Check for visual/gameplay issues**
  - Verify rope renders correctly
  - Ensure player movement is smooth
  - Check that physics feel natural
  - Test edge cases (hook at extreme angles, rapid input, etc.)
  
- **Validate documentation updates**
  - Read through updated documentation
  - Click all links to verify they work
  - Check that GIF references are valid
  - Ensure technical details match code

---

## Summary

These instructions ensure consistent quality, maintainability, and documentation standards across all GitHub Copilot coding agent contributions to the Stickman project. The focus is on:

1. **Simplicity**: Keep implementations simple and debuggable
2. **Documentation**: Keep docs aligned with code, minimal but complete
3. **Testing**: Incremental development with frequent testing
4. **Compatibility**: Work cleanly with existing systems
5. **Performance**: Maintain smooth 60fps gameplay

When in doubt, refer to existing implementations (especially `grapple/simple_hook.py` and related integration) as examples of the preferred approach.
