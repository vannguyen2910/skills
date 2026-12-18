"""Soft synthesized pad and sparse plucks, so no third-party licence is involved."""
import array, math, random, sys, wave
from pathlib import Path

SR = 32000
CHORDS = [[48, 55, 64, 71], [45, 52, 60, 67], [41, 48, 57, 64], [43, 50, 59, 62]]
BAR = 6.0


def make(seconds, out, style="calm"):
    if style not in ("calm", "upbeat"):
        raise ValueError(f"music phải là calm hoặc upbeat, không phải {style!r}")
    buf = array.array("d", [0.0]) * int(SR * seconds)

    def add(note, start, dur, amp, attack, release, decay=0.0):
        s = int(start * SR)
        w = 2 * math.pi * 440 * 2 ** ((note - 69) / 12) / SR
        for i in range(max(min(int(dur * SR), len(buf) - s), 0)):
            t = i / SR
            env = min(t / attack, 1, max(dur - t, 0) / release) * (math.exp(-decay * t) if decay else 1)
            buf[s + i] += amp * env * (math.sin(w * i) + 0.18 * math.sin(2 * w * i))

    if style == "upbeat":
        upbeat(buf, add, seconds)
        return write(buf, out)

    rng = random.Random(7)
    for k in range(int(seconds / BAR) + 1):
        chord = CHORDS[k % 4]
        for note in chord:
            add(note, k * BAR, BAR + 1.5, 0.11, 1.8, 2.2)
        for beat in (0.75, 2.25, 3.75, 4.5):
            add(rng.choice(chord[1:]) + 12, k * BAR + beat, 1.6, 0.07, 0.02, 0.4, decay=2.6)
    write(buf, out)


def upbeat(buf, add, seconds):
    """112 BPM: kick, hi-hat, bass and bright eighth-note plucks over C-G-Am-F."""
    rng = random.Random(11)
    beat = 60 / 112

    def hit(start, dur, amp, sample):
        s = int(start * SR)
        for i in range(max(min(int(dur * SR), len(buf) - s), 0)):
            buf[s + i] += amp * sample(i / SR) * (1 - i / (dur * SR)) ** 2

    for k in range(int(seconds / (4 * beat)) + 1):
        t0 = k * 4 * beat
        root, *rest = [[48, 64, 67, 72], [43, 62, 67, 71], [45, 64, 69, 72], [41, 65, 69, 72]][k % 4]
        for note in rest:
            add(note, t0, 4 * beat, 0.035, 0.05, 0.3)
        for b in range(4):
            add(root - 12 if b % 2 == 0 else root, t0 + b * beat, beat * 0.9, 0.16, 0.01, 0.1, decay=2.0)
            if b % 2 == 0:
                hit(t0 + b * beat, 0.18, 0.45, lambda t: math.sin(2 * math.pi * (110 * t - 180 * t * t)))
            for half in (0, 0.5):
                at = t0 + (b + half) * beat
                hit(at, 0.04, 0.05, lambda t: rng.uniform(-1, 1))
                add(rng.choice(rest) + rng.choice((0, 12)), at, beat * 0.6, 0.07, 0.005, 0.1, decay=5.0)


def write(buf, out):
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
