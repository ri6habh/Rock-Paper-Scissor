# ✊✋✌️ Rock Paper Scissors

A timed Rock Paper Scissors game with a lavender-and-maroon card UI, built
with Python and tkinter. You get 10 seconds per round — click Rock, Paper
or Scissors before the clock runs out, or the computer takes the round.

![screenshot](screenshot.png)

## Features

- 10-second shot clock, with a red warning in the last 3 seconds
- Click one of three hand cards; the computer picks randomly
- Live score pills for player and computer
- Card hover effects, and a full-window green/red flash on win/lose
- Single file, no third-party dependencies — Python standard library only

## Requirements

- Python 3.6+ with tkinter (bundled with the python.org installers)

On Debian/Ubuntu install tkinter with: `sudo apt install python3-tk`

## Run

```bash
python rps.py
```

## How to play

1. The round timer starts at 10 seconds.
2. Click ✊ Rock, ✋ Paper or ✌️ Scissors before it runs out.
3. The computer picks immediately and the round is resolved:
   Rock beats Scissors · Paper beats Rock · Scissors beats Paper.
4. If the timer hits zero, you lose the round automatically.
5. Press **Play Again** to start the next round.

## Notes

The card symbols are Unicode emoji. They display out of the box on
Windows and macOS; on minimal Linux systems you may need an
emoji-capable font installed (for example `fonts-noto-color-emoji`)
for the hands to appear.

## License

MIT — see [LICENSE](LICENSE).
