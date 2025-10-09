# Visual Documentation Maintenance Checklist

Use this checklist when updating rope mechanics to ensure visual documentation stays current.

---

## When Rope Mechanics Are Modified

### 1. Identify Changes
- [ ] Review code changes in `grapple/grappling_hook.py`
- [ ] Review code changes in `game_window.py` (input handling)
- [ ] Review code changes in `player/stickman_player.py` (movement)
- [ ] Check TODO comments for visual documentation notes
- [ ] List which mechanics are affected

### 2. Determine Impact
Which GIFs need updating?
- [ ] `01_hook_throwing.gif` - Hook throwing mechanics changed?
- [ ] `02_swinging.gif` - Swinging physics changed?
- [ ] `04_release_jump.gif` - Release behavior changed?
- [ ] `failed-hook.gif` *(to be recorded)* - Failure behavior changed?
- [ ] `05_multi_platform.gif` - Platform collision changed?
- [ ] `03_climbing.gif` - Rope length adjustment changed?
- [ ] `00_controls.gif` - Normal movement changed?
- [ ] `02_swinging.gif` - Grappled movement changed?

### 3. Record New Footage
For each affected GIF:
- [ ] Run the updated game
- [ ] Follow recording instructions in `docs/visual-guide/recording-instructions.md`
- [ ] Record with optimal settings (1280x720, 30 FPS)
- [ ] Save as temporary file (e.g., `new-[mechanic].mp4`)

### 4. Convert and Optimize
- [ ] Convert video to GIF using ffmpeg or preferred tool
- [ ] Optimize GIF (target < 5 MB file size)
- [ ] Verify GIF loops smoothly
- [ ] Check visual quality and clarity

### 5. Update Files
- [ ] Backup old GIF (optional): `mv [old].gif backup/[old]-v[X].gif`
- [ ] Replace with new GIF: `mv [new].gif gifs/[mechanic].gif`
- [ ] Verify GIF displays correctly in markdown preview

### 6. Update Documentation
- [ ] Update `ROPE_MECHANICS.md` if technical details changed
- [ ] Update "Last Updated" date in `ROPE_MECHANICS.md`
- [ ] Update descriptions if behavior significantly changed
- [ ] Update control information if inputs changed

### 7. Update Code Comments
- [ ] Verify TODO comments are still accurate
- [ ] Add new TODO comments for new mechanics
- [ ] Update docstrings with visual documentation references

### 8. Commit Changes
```bash
git add docs/visual-guide/gifs/
git add docs/visual-guide/ROPE_MECHANICS.md
git add grapple/grappling_hook.py
git commit -m "Update visual documentation for [mechanic] changes"
git push
```

---

## Quick Update Workflow

### For Minor Visual Changes
If only visual appearance changed (colors, line thickness, etc.) but behavior is same:
1. Re-record affected GIFs
2. Replace old files
3. Update "Last Updated" date
4. Commit

### For Major Mechanic Changes
If behavior or physics fundamentally changed:
1. Re-record affected GIFs
2. Update GIF files
3. Update technical descriptions in `ROPE_MECHANICS.md`
4. Update controls if changed
5. Update TODO comments in code
6. Update "Last Updated" date and add changelog note
7. Commit with detailed message

### For New Mechanics
If a new mechanic is added:
1. Create new section in `ROPE_MECHANICS.md`
2. Record new GIF following naming convention
3. Add GIF to `gifs/` folder
4. Add to table of contents
5. Add TODO comments in relevant code
6. Update maintenance checklist
7. Commit

---

## Version Tracking (Optional)

### Keeping Historical Versions
Create a `backup/` or `archive/` folder:
```bash
mkdir -p docs/visual-guide/gifs/backup
```

When replacing GIFs:
```bash
# Copy old version to backup with version number
cp gifs/pendulum-swing.gif gifs/backup/pendulum-swing-v1.gif

# Or with date
cp gifs/pendulum-swing.gif gifs/backup/pendulum-swing-2024-01-15.gif
```

### Changelog in Documentation
Add a changelog section to `ROPE_MECHANICS.md`:
```markdown
## Changelog

### 2024-01-15
- Updated pendulum-swing.gif: Changed gravity from 0.5 to 0.3
- Updated rope-adjustment.gif: New max length 800px (was 500px)

### 2024-01-10
- Initial visual guide created
- All GIFs recorded for version 1.0
```

---

## Quality Standards

### Before Committing New GIFs
Verify each GIF meets these standards:
- [ ] Resolution: 1280x720 or 800x450
- [ ] Frame rate: 30 FPS (or 20 FPS for optimization)
- [ ] File size: < 5 MB
- [ ] Duration: 3-10 seconds (appropriate for mechanic)
- [ ] Loops seamlessly
- [ ] Shows mechanic clearly
- [ ] No distracting artifacts or compression issues
- [ ] Consistent style with other GIFs

### Documentation Standards
- [ ] Clear captions explaining what's shown
- [ ] Technical details accurate
- [ ] Controls clearly documented
- [ ] Links to code references work
- [ ] Markdown formatting correct
- [ ] Table of contents updated

---

## Troubleshooting

### GIF Not Displaying in GitHub
- Check file path in markdown is correct
- Verify GIF file is committed to repository
- Ensure GitHub Pages/Actions didn't fail
- Try clearing browser cache

### GIF Quality Issues
- Re-record at higher resolution
- Use palette generation with ffmpeg
- Reduce compression level
- Check source video quality

### File Size Too Large
- Reduce resolution (1280x720 → 800x450)
- Lower frame rate (30 → 20 FPS)
- Reduce color palette (256 → 128 colors)
- Trim unnecessary frames
- Use lossy compression

---

## Contact

For questions about visual documentation:
- Check `docs/visual-guide/recording-instructions.md`
- Review existing GIFs for examples
- Open an issue if something is unclear

---

*Keep this checklist updated as the documentation workflow evolves.*
