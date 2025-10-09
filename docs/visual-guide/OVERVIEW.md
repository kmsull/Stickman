# Visual Documentation System - Overview

## What is This?

This is a comprehensive visual documentation system for the Stickman grappling hook mechanics. It provides:

1. **Visual Guide** - GIF demonstrations of each mechanic
2. **Recording Instructions** - How to create and update GIFs
3. **Maintenance System** - Keeping documentation current with code changes
4. **Workflow Tools** - Quick references and checklists

## Directory Structure

```
docs/visual-guide/
├── README.md                      # This overview
├── ROPE_MECHANICS.md              # Main visual guide (GIF demonstrations)
├── recording-instructions.md      # Detailed recording guide
├── WORKFLOW.md                    # Quick reference for updates
├── MAINTENANCE_CHECKLIST.md       # Checklist for maintaining docs
└── gifs/                          # GIF storage
    ├── README.md                  # GIF inventory and guidelines
    ├── basic-hook-throw.gif       # [To be recorded]
    ├── pendulum-swing.gif         # [To be recorded]
    ├── hook-release.gif           # [To be recorded]
    ├── failed-hook.gif            # [To be recorded]
    ├── platform-interaction.gif   # [To be recorded]
    ├── rope-adjustment.gif        # [To be recorded]
    ├── normal-movement.gif        # [To be recorded]
    └── grappled-movement.gif      # [To be recorded]
```

## Quick Links

### For Users/Players
- 🎮 [**View Visual Guide**](ROPE_MECHANICS.md) - See mechanics in action

### For Developers
- 📹 [**Recording Instructions**](recording-instructions.md) - How to create GIFs
- ⚡ [**Quick Workflow**](WORKFLOW.md) - Fast update reference
- ✅ [**Maintenance Checklist**](MAINTENANCE_CHECKLIST.md) - When mechanics change

### For Contributors
- 📂 [**GIF Directory**](gifs/README.md) - Where to place recordings
- 🔧 [**Code TODO Comments**](../../grapple/grappling_hook.py) - Visual doc reminders in code

## How It Works

### 1. Visual Guide (ROPE_MECHANICS.md)
The main visual documentation showing each mechanic with:
- Animated GIF demonstration
- Technical details
- Controls used
- Code references

### 2. GIF Files (gifs/)
Gameplay recordings showing mechanics in action:
- Each mechanic has its own GIF
- Optimized for GitHub display (< 5 MB)
- Loop infinitely for continuous demonstration

### 3. Recording System
Complete guide for creating/updating GIFs:
- Tools and software recommendations
- Optimal recording settings
- Conversion and optimization techniques
- Step-by-step workflows

### 4. Maintenance Integration
Reminders in code to update docs:
- TODO comments in relevant code files
- Checklists for systematic updates
- Version tracking system (optional)

## Recording Your First GIF

1. **Install a screen recorder**
   - macOS: QuickTime, OBS, or Kap
   - Windows: OBS or ShareX
   - Linux: OBS or Peek

2. **Record gameplay**
   ```bash
   python game_window.py
   # Record the specific mechanic (3-10 seconds)
   ```

3. **Convert to GIF**
   ```bash
   ffmpeg -i recording.mp4 -vf "fps=30,scale=1280:-1" output.gif
   ```

4. **Optimize if needed**
   ```bash
   ffmpeg -i output.gif -vf "scale=800:-1,fps=20" optimized.gif
   ```

5. **Place in gifs/ folder**
   ```bash
   mv optimized.gif docs/visual-guide/gifs/[mechanic-name].gif
   ```

See [recording-instructions.md](recording-instructions.md) for detailed steps.

## Updating Documentation

### When Code Changes

1. **Check what changed**
   - Review code modifications
   - Check TODO comments in code
   - Identify affected mechanics

2. **Re-record if needed**
   - Follow recording instructions
   - Record only affected mechanics
   - Use consistent settings

3. **Update files**
   - Replace old GIF with new one
   - Update technical details if needed
   - Update "Last Updated" date

4. **Commit changes**
   ```bash
   git add docs/visual-guide/gifs/
   git add docs/visual-guide/ROPE_MECHANICS.md
   git commit -m "Update visual docs for [change]"
   ```

See [MAINTENANCE_CHECKLIST.md](MAINTENANCE_CHECKLIST.md) for full checklist.

## Integration with Code

### TODO Comments
Code files have reminders to update visual docs:

```python
# In grapple/grappling_hook.py
# TODO: When modifying grappling hook mechanics, update visual documentation:
# - docs/visual-guide/ROPE_MECHANICS.md
# - Record new GIFs following docs/visual-guide/recording-instructions.md
# - Update affected GIF files in docs/visual-guide/gifs/
```

### Docstring References
Methods reference which GIF demonstrates them:

```python
def throw_hook(self, start_pos, target_pos):
    """Simple straight line hook throwing
    
    Visual Documentation: basic-hook-throw.gif
    Update GIF if throw speed, trajectory, or visual feedback changes.
    """
```

## Benefits

### For Users
- **Easy Understanding** - See mechanics in action, not just descriptions
- **Quick Reference** - Visual guide is faster than reading code
- **Debugging** - Compare expected vs actual behavior visually

### For Developers  
- **Documentation Maintenance** - Clear process for keeping docs updated
- **Change Tracking** - Visual history of mechanic changes
- **Onboarding** - New contributors quickly understand mechanics

### For the Project
- **Showcase** - Easy to share gameplay mechanics with others
- **Issue Reporting** - Users can reference specific mechanics
- **Quality** - Forces thinking about mechanic clarity

## Document Roles

| Document | Purpose | Audience | Update Frequency |
|----------|---------|----------|------------------|
| `ROPE_MECHANICS.md` | Main visual guide | Users, Developers | When mechanics change |
| `recording-instructions.md` | How to create GIFs | Developers | Rarely (process improvements) |
| `WORKFLOW.md` | Quick reference | Developers | Rarely (process improvements) |
| `MAINTENANCE_CHECKLIST.md` | Update checklist | Developers | When process changes |
| `gifs/README.md` | GIF inventory | Developers | When GIFs added/removed |
| `README.md` (this file) | System overview | Everyone | Rarely (structural changes) |

## Getting Started

### As a User
1. Open [ROPE_MECHANICS.md](ROPE_MECHANICS.md)
2. Browse the GIF demonstrations
3. Try the mechanics in-game

### As a Developer
1. Read [recording-instructions.md](recording-instructions.md)
2. Bookmark [WORKFLOW.md](WORKFLOW.md) for quick reference
3. Review [MAINTENANCE_CHECKLIST.md](MAINTENANCE_CHECKLIST.md)
4. Check TODO comments in code files

### As a Contributor
1. Follow the recording instructions to create GIFs
2. Use the maintenance checklist when updating
3. Keep documentation in sync with code
4. Update "Last Updated" dates

## Best Practices

### Recording
- ✅ Keep recordings 3-10 seconds
- ✅ Use consistent resolution (1280x720)
- ✅ Show clear, focused gameplay
- ✅ Ensure smooth playback
- ❌ Don't include unnecessary UI elements
- ❌ Don't use excessive file sizes

### Documentation
- ✅ Update when mechanics change
- ✅ Include technical details
- ✅ Reference code locations
- ✅ Keep links working
- ❌ Don't let docs drift from code
- ❌ Don't forget "Last Updated" dates

### Maintenance
- ✅ Check TODO comments regularly
- ✅ Use version control for GIFs (optional)
- ✅ Test GIFs before committing
- ✅ Follow naming conventions
- ❌ Don't commit unoptimized GIFs
- ❌ Don't skip the checklist

## Troubleshooting

### GIFs Not Displaying
- Check file paths in markdown
- Verify GIF is committed to git
- Clear browser cache
- Check file permissions

### File Size Too Large
- Reduce resolution: 1280x720 → 800x450
- Lower frame rate: 30 → 20 FPS
- Use palette optimization
- Reduce color count: 256 → 128

### Quality Issues
- Use palette generation with ffmpeg
- Record at higher resolution
- Avoid excessive compression
- Use better recording software

## Future Enhancements

Potential improvements to this system:

- [ ] Automated GIF generation from game replays
- [ ] Comparison GIFs (before/after changes)
- [ ] Side-by-side mechanic comparisons
- [ ] Integration with GitHub Actions for validation
- [ ] Automated link checking in CI/CD
- [ ] GIF thumbnails for quick browsing
- [ ] Video alternatives for detailed explanations

## Support

For questions or issues:
- Check [recording-instructions.md](recording-instructions.md)
- Review [WORKFLOW.md](WORKFLOW.md) for quick answers
- See existing GIFs for examples
- Open an issue in the repository

## License

This documentation is part of the Stickman project and follows the same license.

---

**Next Steps:**
1. Record the 8 gameplay GIFs following [recording-instructions.md](recording-instructions.md)
2. Share the [visual guide](ROPE_MECHANICS.md) with users
3. Keep documentation updated as mechanics evolve

*System created: 2024*
*Last Updated: [To be set when first GIFs are recorded]*
