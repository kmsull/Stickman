# GIF Update Workflow - Quick Reference

A condensed guide for quickly updating visual documentation.

---

## 🎯 Quick Steps

### 1. Record (2-5 minutes per GIF)
```bash
# Open the game
python game_window.py

# Use screen recorder (OBS/QuickTime/etc.)
# Record the specific mechanic (3-10 seconds)
# Save as MP4: recordings/[mechanic-name].mp4
```

### 2. Convert (1 minute)
```bash
# High-quality conversion with ffmpeg
ffmpeg -i input.mp4 -vf "fps=30,scale=1280:-1:flags=lanczos,palettegen" palette.png
ffmpeg -i input.mp4 -i palette.png -filter_complex "fps=30,scale=1280:-1:flags=lanczos[x];[x][1:v]paletteuse" output.gif

# OR quick conversion
ffmpeg -i input.mp4 -vf "fps=30,scale=1280:-1:flags=lanczos" output.gif
```

### 3. Optimize (30 seconds)
```bash
# If file > 5 MB, reduce size
ffmpeg -i large.gif -vf "scale=800:-1:flags=lanczos,fps=20" optimized.gif

# OR use online: https://ezgif.com/optimize
```

### 4. Replace (10 seconds)
```bash
# Move to correct location
mv optimized.gif docs/visual-guide/gifs/[mechanic-name].gif
```

### 5. Commit (30 seconds)
```bash
git add docs/visual-guide/gifs/[mechanic-name].gif
git add docs/visual-guide/ROPE_MECHANICS.md  # if updated
git commit -m "Update [mechanic-name] GIF"
git push
```

---

## 📋 GIF Checklist

Quick quality check before committing:
- [ ] File size < 5 MB
- [ ] Resolution 1280x720 or 800x450
- [ ] Loops smoothly
- [ ] Shows mechanic clearly
- [ ] 3-10 seconds duration

---

## 🎮 What to Record

| Mechanic | File Name | Duration | Key Actions |
|----------|-----------|----------|-------------|
| Hook throwing | `basic-hook-throw.gif` | 3-5s | Click → Hook flies → Attaches |
| Swinging | `pendulum-swing.gif` | 5-8s | A/D to swing back and forth |
| Release | `hook-release.gif` | 3-5s | Swinging → Space → Jump off |
| Failed hook | `failed-hook.gif` | 3-4s | Click into empty space |
| Platform hit | `platform-interaction.gif` | 5-8s | Hit different platforms |
| Rope adjust | `rope-adjustment.gif` | 5-8s | W to shorten, S to lengthen |
| Normal move | `normal-movement.gif` | 5-6s | WASD, jump, sprint |
| Grapple move | `grappled-movement.gif` | 6-8s | A/D while grappled, W/S |

---

## ⚡ One-Liner Commands

### Record Screen (macOS)
```bash
# QuickTime: File → New Screen Recording → Select area → Record
```

### Record Screen (Windows - OBS)
```bash
# OBS Studio → Add Source → Window Capture → Start Recording
```

### Record Screen (Linux)
```bash
peek  # Simple GIF recorder GUI
# OR
simplescreenrecorder
```

### Convert Video to GIF
```bash
ffmpeg -i video.mp4 -vf "fps=30,scale=1280:-1" output.gif
```

### Optimize GIF
```bash
ffmpeg -i input.gif -vf "scale=800:-1,fps=20" optimized.gif
```

### Batch Convert All Videos
```bash
for f in *.mp4; do ffmpeg -i "$f" -vf "fps=30,scale=1280:-1" "${f%.mp4}.gif"; done
```

---

## 🔧 Settings Reference

### Recording Settings
```
Resolution: 1280x720 (game window)
FPS: 30-60 (will convert to 30 for GIF)
Format: MP4 or MOV
Duration: 3-10 seconds
```

### GIF Settings
```
Resolution: 1280x720 (or 800x450 for smaller)
FPS: 30 (or 20 for smaller file)
Colors: 256 (or 128 for smaller file)
Loop: Infinite
Max Size: 5 MB
```

---

## 🚨 Common Issues

**GIF too large?**
```bash
ffmpeg -i large.gif -vf "scale=800:-1,fps=20" smaller.gif
```

**Poor quality?**
```bash
# Use palette for better colors
ffmpeg -i video.mp4 -vf "palettegen" palette.png
ffmpeg -i video.mp4 -i palette.png -filter_complex "paletteuse" better.gif
```

**Not looping smoothly?**
- Record extra frames at start/end in same position
- Edit to create seamless loop

---

## 📂 File Locations

```
docs/visual-guide/
├── ROPE_MECHANICS.md          # Main visual guide
├── recording-instructions.md   # Detailed instructions
├── MAINTENANCE_CHECKLIST.md   # Full checklist
├── README.md                   # Visual guide overview
└── gifs/
    ├── basic-hook-throw.gif
    ├── pendulum-swing.gif
    ├── hook-release.gif
    ├── failed-hook.gif
    ├── platform-interaction.gif
    ├── rope-adjustment.gif
    ├── normal-movement.gif
    └── grappled-movement.gif
```

---

## 🔗 Quick Links

- [Full Recording Instructions](recording-instructions.md)
- [Maintenance Checklist](MAINTENANCE_CHECKLIST.md)
- [Visual Guide](ROPE_MECHANICS.md)
- [ffmpeg Documentation](https://ffmpeg.org/documentation.html)
- [ezgif.com](https://ezgif.com) - Online GIF tools

---

*For detailed instructions, see [recording-instructions.md](recording-instructions.md)*
