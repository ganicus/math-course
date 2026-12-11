"""Render a chromatic scale from A4 to A5 into scale.wav, using only the standard library.

Run after semitone_freq passes its tests:
    python make_scale.py
"""
import math
import struct
import wave

from logs import db_to_amplitude, semitone_freq

RATE = 44100
NOTE_SECONDS = 0.35
VOLUME = db_to_amplitude(-12)  # -12 dB is about a quarter of full scale

frames = bytearray()
names = ["A", "A#", "B", "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A"]
for k in range(13):
    f = semitone_freq(k)
    print(f"{names[k]:>2}  k={k:2d}  {f:8.2f} Hz")
    n = int(RATE * NOTE_SECONDS)
    for i in range(n):
        env = min(1, i / 400, (n - i) / 2000)  # short fade in and out, so no clicks
        sample = VOLUME * env * math.sin(2 * math.pi * f * i / RATE)
        frames += struct.pack("<h", int(sample * 32767))

with wave.open("scale.wav", "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(RATE)
    w.writeframes(bytes(frames))
print("Wrote scale.wav")
