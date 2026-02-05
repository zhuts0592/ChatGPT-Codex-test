# Pomodoro Timer

This repo now provides two versions:

- **CLI version**: `pomodoro.py`
- **GUI version (recommended)**: `pomodoro_gui.py` (Tkinter desktop app)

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
