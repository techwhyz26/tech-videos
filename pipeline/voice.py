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
        if cfg.get("engine") == "kokoro":
            if not (scene.get("voiced") == stamp and scene.get("words") and (folder / name).exists()):
                words = _kokoro_speak(scene["narration"], folder / name, cfg["name"], float(cfg.get("speed", 1.05)))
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
    scene.update({"audio": scene["bite"], "words": words, "durationMs": round(ms), "narration": scene.get("narration") or
                  " ".join(w["text"] for w in words)})


def add_voice(spec: dict) -> dict:
    asyncio.run(_voice_all(spec))
    spec["status"] = "voiced"
    save_spec(spec)
    return spec


def total_seconds(spec: dict) -> float:
    return sum(s.get("durationMs", 0) for s in spec["scenes"]) / 1000
