"""Soft synthesized pad and sparse plucks, so no third-party licence is involved."""
import array, math, random, sys, wave
from pathlib import Path

SR = 32000
CHORDS = [[48, 55, 64, 71], [45, 52, 60, 67], [41, 48, 57, 64], [43, 50, 59, 62]]
BAR = 6.0


def make(seconds, out):
    buf = array.array("d", [0.0]) * int(SR * seconds)

    def add(note, start, dur, amp, attack, release, decay=0.0):
        s = int(start * SR)
        w = 2 * math.pi * 440 * 2 ** ((note - 69) / 12) / SR
        for i in range(max(min(int(dur * SR), len(buf) - s), 0)):
            t = i / SR
            env = min(t / attack, 1, max(dur - t, 0) / release) * (math.exp(-decay * t) if decay else 1)
            buf[s + i] += amp * env * (math.sin(w * i) + 0.18 * math.sin(2 * w * i))

    rng = random.Random(7)
    for k in range(int(seconds / BAR) + 1):
        chord = CHORDS[k % 4]
        for note in chord:
            add(note, k * BAR, BAR + 1.5, 0.11, 1.8, 2.2)
        for beat in (0.75, 2.25, 3.75, 4.5):
            add(rng.choice(chord[1:]) + 12, k * BAR + beat, 1.6, 0.07, 0.02, 0.4, decay=2.6)
    peak = max(map(abs, buf)) or 1
    pcm = array.array("h", (int(v / peak * 0.8 * 32767) for v in buf))
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out), "wb") as o:
        o.setnchannels(1)
        o.setsampwidth(2)
        o.setframerate(SR)
        o.writeframes(pcm.tobytes())


if __name__ == "__main__":
    make(float(sys.argv[1]), sys.argv[2])
