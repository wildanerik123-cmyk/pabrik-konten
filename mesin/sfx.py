"""Menyiapkan folder sfx/: efek dari proyek HyperFrames (Pixabay Content License, tidak disimpan di repo ini) + sfx_sendiri/. Hening di awal dipotong supaya pas dengan gambar."""
import shutil, subprocess, tempfile, urllib.request
from pathlib import Path
import numpy as np, soundfile as sf
B = Path(__file__).resolve().parent.parent; D = B / "sfx"; D.mkdir(exist_ok=True); T = Path(tempfile.mkdtemp()); URL = "https://raw.githubusercontent.com/heygen-com/hyperframes/main/skills/media-use/audio/assets/sfx/"
ff = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True, stdin=subprocess.DEVNULL)
for n in "chime click click-soft error glitch-1 glitch-2 glitch-3 impact-bass-1 impact-bass-2 key-press notification ping pop riser sparkle typing whoosh whoosh-cinematic whoosh-short".split():
    if (D / f"{n}.mp3").exists(): continue
    urllib.request.urlretrieve(URL + n + ".mp3", T / "a.mp3"); ff("-i", T / "a.mp3", "-ar", 44100, T / "x.wav"); x, sr = sf.read(T / "x.wav", always_2d=True); a = np.abs(x).max(1); pk = a.max()
    if n == "riser": i = int(np.convolve(a, np.ones(2205)/2205, "same").argmax()); x = x[max(0, i - int(1.6*sr)):i + int(.4*sr)]; x[:4410] *= np.linspace(0, 1, 4410)[:, None]
    else: x = x[max(0, int(np.argmax(a > pk*.04)) - int(.01*sr)):]
    sf.write(T / "y.wav", x*(.7/pk if pk < .5 else 1), sr); ff("-i", T / "y.wav", "-b:a", "192k", D / f"{n}.mp3")
for f in (B / "sfx_sendiri").glob("*.mp3"): shutil.copy(f, D / f.name)
print("sfx:", len(list(D.glob("*.mp3"))))
