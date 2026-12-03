"""7-Day Desk-Break Plan: 5 min/day, no kit, timed moves.

Writes the fixed entry text to /output/entry.txt. Deterministic: fixed
string, standard library only, no network, clock or randomness.
Entry is 981 characters (gate: 1-1000).
"""

import os
from pathlib import Path

LINES = [
    "7-Day Desk-Break Plan (5 min/day, no kit)",
    "Stop if it hurts.",
    "D1 10:30 Posture: sit tall, feet flat. Chin tucks x8 (2s hold), shoulder rolls x8 each way, squeeze shoulder blades 5s x6. Gaze 6m away, 20s.",
    "D2 14:00 Eyes/neck: far gaze 20s x3. Ear-to-shoulder stretch 20s/side, neck half-circles x4. Box breathing (in-hold-out-hold, 4 counts) x4.",
    "D3 11:00 Chest/shoulders: hands clasped behind back, opener 30s x2. Cross-body arm stretch 20s/side. Back-to-wall arm slides x8.",
    "D4 15:00 Back/hips: stand, hands on desk, flat-back hinge 30s x2. Figure-4 hip stretch 30s/side, hold desk. Calf raises x15.",
    "D5 10:30 Wrists/eyes: prayer stretch 20s, reverse prayer 20s, finger spreads x10, wrist circles x8 each way. Far gaze 20s, slow blinks x10.",
    "D6 14:30 Wake-up: march on spot 60s, sit-to-stands x10, side bends 20s/side, torso twists x10. Six slow breaths.",
    "D7 11:30 Reset: repeat your 2 favourite moves, 2 min each. Sit tall, feet flat, shoulders down, 1 min slow breathing. Repeat weekly.",
]

TEXT = "\n".join(LINES)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
