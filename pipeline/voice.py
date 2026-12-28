"""Step 3 - voiceover with free Microsoft Edge neural voices, plus word timings for captions."""
from __future__ import annotations

import asyncio

import aiohttp
import edge_tts
import edge_tts.exceptions

from .common import VIDEOS, config, save_spec

TAIL_MS = 260  # breathing room after the last word of each scene
MODELS = VIDEOS.parent.parent / "models"
_KOKORO: dict = {}


def _kokoro_speak(text: str, path, voice: str, speed: float) -> list[dict]:
    """Free local voice (Kokoro, runs on this machine, no service or key). Word timings are spread over
    the spoken part of the audio by word length, with pauses after punctuation."""
    import subprocess
    import numpy as np
    import soundfile as sf
    from kokoro_onnx import Kokoro
    if "k" not in _KOKORO:
        _KOKORO["k"] = Kokoro(str(MODELS / "kokoro-v1.0.int8.onnx"), str(MODELS / "voices-v1.0.bin"))
    audio, sr = _KOKORO["k"].create(text, voice=voice, speed=speed, lang="en-us")
    wav = str(path) + ".wav"
    sf.write(wav, audio, sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "160k", str(path)], check=True)
    import os
    os.remove(wav)
    loud = np.flatnonzero(np.abs(audio) > 0.02)
    start = (loud[0] / sr * 1000) if len(loud) else 0
    stop = (loud[-1] / sr * 1000) if len(loud) else len(audio) / sr * 1000
    tokens = text.split()
    weights = [len(w.strip(".,!?;:")) + 2 + (5 if w[-1] in ".!?" else 3 if w[-1] in ",;:" else 0) for w in tokens]
    scale = (stop - start) / max(1, sum(weights))
    words, t = [], start
    for w, wt in zip(tokens, weights):
        dur = wt * scale
        speak = (len(w.strip(".,!?;:")) + 2) * scale
        words.append({"text": w, "startMs": round(t), "endMs": round(t + speak)})
        t += dur
    return words

VOICE_RMS = 10 ** (-19 / 20)  # every sentence, and every real person's clip, is brought to this level
PAUSE_MS = 150  # between two sentences


def _level(x):
    """The gain that brings the spoken parts (not the silences) to VOICE_RMS."""
    import numpy as np
    n = 1200
    rms = np.sqrt(np.array([np.mean(x[i:i + n] ** 2) for i in range(0, max(1, len(x) - n), n)]) + 1e-12)
    spoken = rms[rms > rms.max() * 0.1]
    return float(VOICE_RMS / np.sqrt(np.mean(spoken ** 2)))


# Names Heart says wrong: written name -> how to write it for her (one word each; the captions keep the written name).
SAY = {"BYD": "B-Y-D"}


def _steady(text: str, path, voice: str, speed: float) -> list[dict]:
    """The channel voice for Shorts: Heart as she is (no pitch or speed changes), every sentence equally loud."""
    import re
    import subprocess
    import numpy as np
    import soundfile as sf
    pieces, words, at, sr = [], [], 0.0, 24000
    for i, part in enumerate(_sentences(text)):
        tmp = path.with_name(f"{path.stem}-{i}.tmp.mp3")
        say = part
        for name, spoken in SAY.items():
            say = re.sub(rf"\b{name}\b", spoken, say)
        heard = [{**w, "text": t} for w, t in zip(_kokoro_speak(say, tmp, voice, speed), part.split())]
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(tmp), "-af",
                              "highpass=f=70,acompressor=threshold=-22dB:ratio=2:attack=12:release=160", "-ac", "1",
                              "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        tmp.unlink()
        x = np.frombuffer(raw, np.float32)
        a = max(0.0, heard[0]["startMs"] - 40)
        b = min(len(x) / sr * 1000, heard[-1]["endMs"] + 140)
        x = x[int(a / 1000 * sr):int(b / 1000 * sr)].copy()
        x *= _level(x)
        fade = min(len(x) // 4, int(.015 * sr))
        x[:fade] *= np.linspace(0, 1, fade)
        x[-fade:] *= np.linspace(1, 0, fade)
        gap = PAUSE_MS if i else 0
        pieces += [np.zeros(int(gap / 1000 * sr), np.float32), x]
        at += gap
        words += [{**w, "startMs": round(at + w["startMs"] - a), "endMs": round(at + w["endMs"] - a)} for w in heard]
        at += b - a
    wav = path.with_suffix(".tmp.wav")
    sf.write(wav, np.clip(np.concatenate(pieces), -0.98, 0.98), sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-b:a", "192k", str(path)], check=True)
    wav.unlink()
    return words


# How a sentence is said: (speed %, pitch Hz, silence before it in ms). A scene's "tone" names one of these, or a
# list with one per sentence. Moving up and down between sentences is what makes the voice sound alive.
TONES = {
    "hook": (12, 8, 0),       # the first line: bright and certain
    "hype": (16, 18, 40),     # it gets bigger
    "plain": (10, 0, 60),     # telling the story
    "question": (4, 12, 80),  # lifts at the end
    "serious": (2, -10, 90),  # facts that matter
    "low": (-6, -18, 120),    # close and quiet, a secret
    "punch": (-8, -6, 200),   # a short line after a silence
}
CHAIN = ("highpass=f=75,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3400:t=q:w=1.2:g=2.5,"
         "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=3dB,alimiter=limit=0.95")


def _sentences(text: str) -> list[str]:
    import re
    return [s for s in re.split(r"(?<=[.!?:])\s+(?=[A-Z\"'])", text.strip()) if s]


def _tones(scene: dict, parts: list[str], first: bool) -> list[str]:
    want = scene.get("tone")
    if isinstance(want, str):
        return [want] * len(parts)
    out = []
    for i, p in enumerate(parts):
        auto = ("hook" if first and i == 0 else "question" if p.endswith("?") else "hype" if p.endswith("!") else
                "punch" if len(p.split()) <= 3 else "serious" if i % 2 else "plain")
        out.append(want[i] if want and i < len(want) else auto)
    return out


def _fit_words(text: str, heard: list[dict]) -> list[dict]:
    """The voice reports its real word times without punctuation: put them on the script's own words."""
    import re
    key = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
    out, j = [], 0
    for tok in text.split():
        if not key(tok):
            continue
        k, got, start = key(tok), "", None
        while j < len(heard) and len(got) < len(k):
            start = heard[j]["startMs"] if start is None else start
            got += key(heard[j]["text"])
            j += 1
        last = heard[j - 1] if j else heard[0]
        out.append({"text": tok, "startMs": last["startMs"] if start is None else start, "endMs": last["endMs"]})
    return out


async def _directed(scene: dict, path, voice: str, first: bool) -> list[dict]:
    """A Microsoft voice that is directed sentence by sentence (TONES), joined without dead air."""
    import subprocess
    import numpy as np
    import soundfile as sf
    sr, pieces, words, at = 24000, [], [], 0.0
    parts = _sentences(scene["narration"])

    async def one(i: int, text: str, tone: str):
        rate, pitch, _ = TONES[tone]
        tmp = path.with_name(f"{path.stem}-{i}.tmp.mp3")
        for attempt in range(1, ATTEMPTS + 1):
            try:
                heard = await _speak(text, tmp, voice, f"{rate:+d}%", f"{pitch:+d}Hz")
                if heard:
                    return tmp, heard
            except (edge_tts.exceptions.EdgeTTSException, aiohttp.ClientError):
                pass
            await asyncio.sleep(min(8, 1.5 * attempt))
        raise RuntimeError("no audio from the voice service")

    tones = _tones(scene, parts, first)
    made = await asyncio.gather(*[one(i, p, t) for i, (p, t) in enumerate(zip(parts, tones))])
    for i, (tmp, heard) in enumerate(made):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(tmp), "-af", CHAIN, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                             capture_output=True, check=True).stdout
        tmp.unlink()
        x = np.frombuffer(raw, np.float32)
        a = max(0.0, heard[0]["startMs"] - 30)
        b = min(len(x) / sr * 1000, heard[-1]["endMs"] + 90)
        x = x[int(a / 1000 * sr):int(b / 1000 * sr)].copy()
        fade = min(len(x) // 4, int(.012 * sr))
        x[:fade] *= np.linspace(0, 1, fade)
        x[-fade:] *= np.linspace(1, 0, fade)
        gap = TONES[tones[i]][2] if i or not first else 0
        pieces += [np.zeros(int(gap / 1000 * sr), np.float32), x]
        at += gap
        words += [{**w, "startMs": round(at + w["startMs"] - a), "endMs": round(at + w["endMs"] - a)}
                  for w in _fit_words(parts[i], heard)]
        at += b - a
    wav = path.with_suffix(".tmp.wav")
    sf.write(wav, np.concatenate(pieces), sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-b:a", "192k", str(path)], check=True)
    wav.unlink()
    return words


AUDITION_VOICES = [
    "en-US-AndrewMultilingualNeural",
    "en-US-BrianMultilingualNeural",
    "en-US-AvaMultilingualNeural",
    "en-US-EmmaMultilingualNeural",
    "en-US-ChristopherNeural",
    "en-GB-RyanNeural",
]
AUDITION_TEXT = (
    "A thief can switch your phone off, and you can still find it on a map. "
    "So what is still running inside a phone that's off? Here's the part most people miss."
)


async def _audition(folder) -> list[str]:
    cfg = config()["voice"]
    made = []
    for voice in AUDITION_VOICES:
        path = folder / f"{voice}.mp3"
        for attempt in range(1, ATTEMPTS + 1):
            try:
                if await _speak(AUDITION_TEXT, path, voice, cfg["rate"], cfg.get("pitch", "+0Hz")):
                    made.append(path.name)
                    break
            except (edge_tts.exceptions.EdgeTTSException, aiohttp.ClientError):
                pass
            await asyncio.sleep(min(8, 1.5 * attempt))
    return made


def audition(folder) -> list[str]:
    """Write the same lines in several voices so you can pick one by ear."""
    folder.mkdir(parents=True, exist_ok=True)
    return asyncio.run(_audition(folder))
ATTEMPTS = 12


async def _speak(text: str, path, voice: str, rate: str, pitch: str = "+0Hz") -> list[dict]:
    words: list[dict] = []
    stream = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary").stream()
    with open(path, "wb") as audio:
        async for chunk in stream:
            if chunk["type"] == "audio":
                audio.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                start = chunk["offset"] / 10_000  # 100 ns ticks -> ms
                words.append(
                    {
                        "text": chunk["text"],
                        "startMs": round(start),
                        "endMs": round(start + chunk["duration"] / 10_000),
                    }
                )
    return words


async def _voice_all(spec: dict) -> None:
    # Every video uses the channel voice (Kokoro "Heart"); the old edge-tts voice is the fallback.
    cfg = dict(config().get("doc_voice") or config()["voice"])
    cfg.update(spec.get("voice") or {})
    folder = VIDEOS / spec["slug"]
    folder.mkdir(parents=True, exist_ok=True)
    for i, scene in enumerate(spec["scenes"]):
        if scene.get("bite"):  # the person's own voice: the clip's sound, words from media.py clip --audio
            _bite(scene)
            continue
        name = f"scene-{i + 1:02d}.mp3"
        # Resume: keep audio from an earlier run if the narration and voice have not changed.
        pitch = cfg.get("pitch", "+0Hz")
        stamp = f"{cfg.get('engine', 'edge')}|{cfg['name']}|{cfg.get('rate', cfg.get('speed'))}|{pitch}|{scene['narration']}"
        if cfg.get("engine") == "directed":
            stamp = f"directed2|{cfg['name']}|{scene.get('tone')}|{i == 0}|{scene.get('tail_ms')}|{scene['narration']}"
            if scene.get("voiced") == stamp and scene.get("words") and (folder / name).exists():
                continue
            try:
                words = await _directed(scene, folder / name, cfg["name"], i == 0)
            except RuntimeError as err:  # one voice for the whole video: start again with the local one
                print(f"  {err}; using the local voice for this video instead.")
                spec["voice"] = {"engine": "kokoro", "name": "af_heart", "speed": 1.05}
                return await _voice_all(spec)
            scene.update({"voiced": stamp, "audio": f"videos/{spec['slug']}/{name}", "words": words,
                          "durationMs": words[-1]["endMs"] + scene.get("tail_ms", 130)})
            save_spec(spec)
            continue
        if cfg.get("engine") == "kokoro":
            stamp = f"steady1|{[v for k, v in SAY.items() if k in scene['narration']] or ''}|{stamp}|{scene.get('tail_ms')}"
            if not (scene.get("voiced") == stamp and scene.get("words") and (folder / name).exists()):
                words = _steady(scene["narration"], folder / name, cfg["name"], float(cfg.get("speed", 1.05)))
                scene.update({"voiced": stamp, "audio": f"videos/{spec['slug']}/{name}", "words": words,
                              "durationMs": words[-1]["endMs"] + scene.get("tail_ms", TAIL_MS)})
                save_spec(spec)
            continue
        if scene.get("voiced") == stamp and scene.get("words") and (folder / name).exists():
            continue
        words: list[dict] = []
        # The free service randomly drops requests, so retry with a growing pause.
        for attempt in range(1, ATTEMPTS + 1):
            try:
                words = await _speak(scene["narration"], folder / name, cfg["name"], cfg["rate"], pitch)
            except (edge_tts.exceptions.EdgeTTSException, aiohttp.ClientError) as err:
                if attempt == ATTEMPTS:
                    raise SystemExit(
                        f"Voice service failed for scene {i + 1}: {err}\n"
                        f"Finished scenes are saved. Run `python run.py build {spec['slug']}` to continue."
                    )
            if words:
                break
            await asyncio.sleep(min(8, 1.5 * attempt))
        if not words:
            raise SystemExit(f"No audio came back for scene {i + 1}. Check your internet connection.")
        scene["voiced"] = stamp
        scene["audio"] = f"videos/{spec['slug']}/{name}"
        scene["words"] = words
        scene["durationMs"] = words[-1]["endMs"] + scene.get("tail_ms", TAIL_MS)
        save_spec(spec)  # so a failed run can pick up where it stopped


def _bite(scene: dict) -> None:
    import json
    import subprocess
    clip = VIDEOS.parent / scene["bite"]
    words = json.loads(clip.with_suffix(".words.json").read_text(encoding="utf-8"))
    ms = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(clip)],
                              capture_output=True, text=True, check=True).stdout.strip()) * 1000
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(clip), "-vn", "-ac", "1", "-ar", "24000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    scene["gain"] = round(min(2.5, _level(x), 0.95 / max(1e-3, float(np.abs(x).max()))), 3)  # as loud as the narrator
    scene.update({"audio": scene["bite"], "words": words, "durationMs": round(ms), "narration": scene.get("narration") or
                  " ".join(w["text"] for w in words)})


def add_voice(spec: dict) -> dict:
    asyncio.run(_voice_all(spec))
    spec["status"] = "voiced"
    save_spec(spec)
    return spec


def total_seconds(spec: dict) -> float:
    return sum(s.get("durationMs", 0) for s in spec["scenes"]) / 1000
