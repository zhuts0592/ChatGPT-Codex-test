# Pomodoro CLI

A simple terminal pomodoro timer written in Python.

## Usage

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
