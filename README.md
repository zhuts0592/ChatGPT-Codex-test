# Pomodoro Timer

This repo now provides two versions:

- **CLI version**: `pomodoro.py`
- **GUI version (desktop)**: `pomodoro_gui.py` (Tkinter desktop app)

## 1) GUI version (desktop app)

### Run

```bash
python3 pomodoro_gui.py
```

On Windows, use:

```bat
python pomodoro_gui.py
```

### Features

- Set focus minutes, break minutes, and cycles
- Start / Pause / Reset buttons
- Countdown display in `MM:SS`
- Bell + completion popup when finished

## 2) CLI version

### Run with defaults

```bash
python3 pomodoro.py
```

Default behavior: 4 cycles of 25 minutes focus + 5 minutes break.

### Useful options

- `-f, --focus` focus duration (default: 25)
- `-b, --break` break duration (default: 5)
- `-c, --cycles` number of cycles (default: 4)
- `--seconds` interpret durations as seconds (for quick testing)

Example quick run:

```bash
python3 pomodoro.py --focus 3 --break 1 --cycles 2 --seconds
```

## 3) If you want an iPhone-accessible Web version

### Where to put files in this repo

Create a `web/` folder at repository root and put front-end files there, for example:

```text
ChatGPT-Codex-test/
  web/
    index.html
    style.css
    app.js
```

This keeps the project organized:
- `pomodoro.py` / `pomodoro_gui.py` for Python local use
- `web/*` for browser use

### Can iPhone open it from GitHub?

- **Only putting code on GitHub is not enough** for normal users to “use” it as an app.
- iPhone can open repository pages, but that is source browsing, not app hosting.
- To run in Safari, publish the web folder with **GitHub Pages**.

### GitHub Pages quick setup

1. Push your repo to GitHub.
2. In GitHub repo: **Settings → Pages**.
3. Under **Build and deployment**:
   - Source: **Deploy from a branch**
   - Branch: `main` (or your default branch)
   - Folder: `/root` (if web files at root) or `/docs`.
4. If you keep files under `web/`, easiest options are:
   - move/copy web files to `/docs`, or
   - use GitHub Actions workflow to deploy `web/` as Pages artifact.
5. After deployment, you get a URL like:
   - `https://<your-username>.github.io/<repo-name>/`
6. Open that URL on iPhone Safari.

### Tip

After opening in Safari, tap **Share → Add to Home Screen** to use it like an app icon.
