# 📹 Recording Instructions for Gameplay GIFs

This guide explains how to record, convert, and optimize gameplay GIFs for the visual documentation.

---

## Table of Contents
- [Recommended Tools](#recommended-tools)
- [Recording Setup](#recording-setup)
- [Recording Each Mechanic](#recording-each-mechanic)
- [Converting to GIF](#converting-to-gif)
- [Optimization](#optimization)
- [Update Workflow](#update-workflow)
- [Naming Conventions](#naming-conventions)

---

## Recommended Tools

### Screen Recording
**macOS:**
- **QuickTime Player** (Built-in) - Simple and effective
- **OBS Studio** (Free) - More control, better quality
- **Kap** (Free) - Designed for GIF creation

**Windows:**
- **OBS Studio** (Free) - Industry standard
- **ShareX** (Free) - Easy GIF creation
- **ScreenToGif** (Free) - Purpose-built for GIFs

**Linux:**
- **OBS Studio** (Free) - Cross-platform
- **Peek** (Free) - Lightweight GIF recorder
- **SimpleScreenRecorder** (Free) - Easy to use

### Video to GIF Conversion
- **ffmpeg** (Command-line, all platforms) - Best quality control
- **ezgif.com** (Web-based) - No installation needed
- **Gifski** (macOS/Windows) - High-quality conversion

---

## Recording Setup

### Game Configuration
1. **Resolution**: Set game window to 1280x720 (or consistent size)
2. **Frame Rate**: Game runs at 120 FPS, but record at 30-60 FPS for GIF efficiency
3. **Clear View**: Ensure the mechanic is clearly visible

### Recording Area
- **Full Window**: Capture the entire game window
- **Focused Area**: Or crop to relevant portion (e.g., just player and platforms)
- **Consistency**: Use the same recording area for all mechanics

### Recording Settings
```
Resolution: 1280x720 (or scaled proportionally)
Frame Rate: 30 FPS (for GIFs)
Duration: 3-10 seconds per mechanic
Format: MP4 or MOV (convert to GIF later)
```

---

## Recording Each Mechanic

### 1. Basic Hook Throwing
**What to Show:**
- Player in starting position
- Mouse cursor visible
- Hook throwing trajectory
- Hook attaching to platform

**Steps:**
1. Position player on ground
2. Click to throw hook toward platform
3. Show hook traveling and attaching
4. Duration: ~3-5 seconds

**File Name:** `01_hook_throwing.gif`

---

### 2. Pendulum Swinging
**What to Show:**
- Hook attached to platform
- Player swinging left and right
- Natural pendulum arc
- Multiple swing cycles

**Steps:**
1. Attach hook to platform
2. Press A and D alternately to swing
3. Show at least 2 complete swing cycles
4. Duration: ~5-8 seconds

**File Name:** `02_swinging.gif`

---

### 3. Hook Release
**What to Show:**
- Player grappled and swinging
- Space bar press (could add on-screen indicator)
- Player jumping off with upward boost
- Return to normal movement

**Steps:**
1. Start while grappled and swinging
2. Press Space to release
3. Show the jump boost and landing
4. Duration: ~3-5 seconds

**File Name:** `04_release_jump.gif`

---

### 4. Failed Hook Attempts
**What to Show:**
- Player throwing hook into empty space
- Hook traveling with no collision
- Hook disappearing/failing to attach

**Steps:**
1. Position player
2. Click toward empty space (no platforms)
3. Show hook traveling and disappearing
4. Duration: ~3-4 seconds

**File Name:** `failed-hook.gif`

---

### 5. Platform Interaction
**What to Show:**
- Multiple platforms visible
- Hook attaching to different platforms
- Different attachment points

**Steps:**
1. Show level with multiple platforms
2. Throw hook to different platforms
3. Demonstrate various attachment points
4. Duration: ~5-8 seconds

**File Name:** `05_multi_platform.gif`

---

### 6. Rope Length Adjustment
**What to Show:**
- Hook attached to platform
- Player adjusting rope length up (W) and down (S)
- Visual rope length changes
- Player position changing

**Steps:**
1. Attach hook to platform
2. Press W to shorten rope (pull up)
3. Press S to lengthen rope (lower down)
4. Show several adjustments
5. Duration: ~5-8 seconds

**File Name:** `03_climbing.gif`

---

### 7. Normal Movement
**What to Show:**
- Walking left/right
- Jumping
- Sprinting

**Steps:**
1. Demonstrate WASD movement
2. Show jump
3. Show sprint
4. Duration: ~5-6 seconds

**File Name:** `00_controls.gif`

---

### 8. Grappled Movement
**What to Show:**
- Using A/D while grappled
- Building swing momentum
- Adjusting rope while swinging

**Steps:**
1. Attach hook
2. Press A/D to build momentum
3. Demonstrate W/S adjustment while swinging
4. Duration: ~6-8 seconds

**File Name:** `02_swinging.gif` (or create `grappled-movement.gif`)

---

## Converting to GIF

### Using ffmpeg (Recommended)

**High-Quality Conversion:**
```bash
# Generate palette for better colors
ffmpeg -i input.mp4 -vf "fps=30,scale=1280:-1:flags=lanczos,palettegen" palette.png

# Convert using palette
ffmpeg -i input.mp4 -i palette.png -filter_complex "fps=30,scale=1280:-1:flags=lanczos[x];[x][1:v]paletteuse" output.gif
```

**Quick Conversion:**
```bash
ffmpeg -i input.mp4 -vf "fps=30,scale=1280:-1:flags=lanczos" -loop 0 output.gif
```

### Using Online Tools

**ezgif.com:**
1. Go to https://ezgif.com/video-to-gif
2. Upload your video file
3. Set frame rate: 30 FPS
4. Set size: 1280 width (or desired)
5. Click "Convert to GIF"
6. Optimize using their optimizer tool

### Using Desktop Apps

**Gifski (macOS/Windows):**
1. Open Gifski
2. Drag video file
3. Set quality: 90-100
4. Set FPS: 30
5. Click "Save GIF"

---

## Optimization

### Target Specifications
```
Resolution: 1280x720 (or 800x450 for smaller)
Frame Rate: 30 FPS
Duration: 3-10 seconds
File Size: < 5 MB per GIF (GitHub displays well)
Colors: 256 (standard GIF palette)
Loop: Infinite
```

### Optimization Techniques

**1. Reduce Frame Rate**
```bash
# 30 FPS to 20 FPS
ffmpeg -i input.gif -vf "fps=20" output.gif
```

**2. Reduce Resolution**
```bash
# Scale to 800px width
ffmpeg -i input.gif -vf "scale=800:-1:flags=lanczos" output.gif
```

**3. Reduce Colors**
```bash
# Use 128 colors instead of 256
ffmpeg -i input.gif -vf "split[s0][s1];[s0]palettegen=max_colors=128[p];[s1][p]paletteuse" output.gif
```

**4. Use Online Optimizers**
- ezgif.com/optimize
- gifcompressor.com
- Compress GIF with lossy compression (slight quality reduction, major size reduction)

### Quality Checks
- [ ] GIF loops smoothly
- [ ] Important details are visible
- [ ] Text/UI is readable (if present)
- [ ] File size is reasonable (< 5 MB)
- [ ] Colors look good (no excessive dithering)

---

## Update Workflow

### When Rope Mechanics Change

**Step 1: Identify Affected GIFs**
- Review the code changes
- Note which mechanics are visually affected
- Check the TODO comments in code files

**Step 2: Record New Footage**
- Run the updated game
- Follow the recording instructions for affected mechanics
- Save with temporary filenames (e.g., `new-02_swinging.mp4`)

**Step 3: Convert to GIF**
- Use ffmpeg or preferred tool
- Apply optimization
- Save with proper naming convention

**Step 4: Replace Old GIFs**
```bash
# Backup old version (optional)
mv gifs/02_swinging.gif gifs/backup/02_swinging-v1.gif

# Move new GIF
mv new-02_swinging.gif gifs/02_swinging.gif
```

**Step 5: Update Documentation**
- Update "Last Updated" date in ROPE_MECHANICS.md
- Update any changed technical details
- Note version/changelog if needed

**Step 6: Commit Changes**
```bash
git add docs/visual-guide/gifs/
git add docs/visual-guide/ROPE_MECHANICS.md
git commit -m "Update [mechanic name] GIF for [change description]"
```

---

## Naming Conventions

### File Naming Format
```
[mechanic-name].gif
```

### Standard Names
```
01_hook_throwing.gif       # Hook throwing mechanic
02_swinging.gif            # Swinging physics
04_release_jump.gif        # Releasing the hook
failed-hook.gif            # Failed hook attempts (to be recorded)
05_multi_platform.gif      # Platform collision
03_climbing.gif            # Length adjustment (W/S keys)
00_controls.gif            # WASD movement not grappled
02_swinging.gif            # Movement while grappled
```

### Version Naming (for archives)
```
[mechanic-name]-v[version].gif
[mechanic-name]-[date].gif

Examples:
02_swinging-v1.gif
02_swinging-2024-01-15.gif
```

### Temporary/Draft Files
```
draft-[mechanic-name].gif
new-[mechanic-name].mp4
temp-[mechanic-name].gif
```

**Note:** Add temporary files to `.gitignore` to avoid committing drafts

---

## Tips for Best Results

### Recording Tips
1. **Clean Background**: Use a simple, consistent background
2. **Smooth Playback**: Ensure game runs at stable frame rate
3. **Clear Actions**: Exaggerate inputs slightly for visibility
4. **Multiple Takes**: Record several times, pick the best
5. **Consistent Timing**: Keep similar mechanics at similar durations

### Conversion Tips
1. **Use Palettes**: Better color quality with palette generation
2. **Test File Size**: Aim for < 5 MB for fast GitHub loading
3. **Preview Before Commit**: Always view the GIF before adding to docs
4. **Infinite Loop**: Ensure GIFs loop seamlessly

### Documentation Tips
1. **Update Metadata**: Change "Last Updated" date
2. **Version Notes**: Keep changelog of major visual changes
3. **Cross-Reference**: Link between visual guide and technical docs
4. **User Feedback**: Note if users report clarity issues

---

## Troubleshooting

### GIF Too Large
- Reduce resolution: 1280x720 → 800x450
- Lower frame rate: 30 FPS → 20 FPS
- Reduce colors: 256 → 128
- Trim duration: Keep only essential frames
- Use lossy compression

### Poor Quality
- Increase resolution (balance with file size)
- Use palette generation with ffmpeg
- Increase color count (up to 256)
- Record at higher source quality
- Avoid excessive compression

### Choppy Playback
- Increase frame rate (20 → 30 FPS)
- Ensure source video is smooth
- Check game performance during recording
- Use better screen recorder

### Not Looping Smoothly
- Record extra frames at start/end
- Use video editing to create seamless loop
- Start and end in same position/state

---

## Quick Reference Commands

### Screen Recording (OBS Studio)
1. Set source to Game Capture or Window Capture
2. Recording format: MP4, 1280x720, 30-60 FPS
3. Start recording before action
4. Stop recording after action completes

### ffmpeg Conversion
```bash
# High-quality with palette
ffmpeg -i input.mp4 -vf "fps=30,scale=1280:-1:flags=lanczos,palettegen" palette.png
ffmpeg -i input.mp4 -i palette.png -filter_complex "fps=30,scale=1280:-1:flags=lanczos[x];[x][1:v]paletteuse" output.gif

# Quick optimization
ffmpeg -i large.gif -vf "scale=800:-1:flags=lanczos,fps=20" optimized.gif
```

### Batch Processing
```bash
# Convert all MP4s in folder to GIFs
for file in *.mp4; do
    ffmpeg -i "$file" -vf "fps=30,scale=1280:-1:flags=lanczos" "${file%.mp4}.gif"
done
```

---

*For questions or issues with recording, refer to the tool documentation or open an issue in the repository.*
