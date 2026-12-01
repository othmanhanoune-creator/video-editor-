"""Local instrumental beds and user-owned soundtrack files; no external music service."""
import array
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import uuid
import wave
from pathlib import Path

from . import config, ctx
from .media import NO_WINDOW

MAX_MB = 30
MAX_TRACKS = 100
BUILTINS = {
    "corporate": ("Corporate & professional", 104, (48, 55, 60, 64), (45, 52, 57, 60), (41, 48, 53, 57), (43, 50, 55, 59)),
    "cinematic": ("Cinematic", 76, (45, 52, 57, 60), (41, 48, 53, 57), (48, 55, 60, 64), (43, 50, 55, 62)),
    "ambient": ("Luxury & ambient", 68, (48, 55, 62, 64), (45, 52, 59, 60), (41, 48, 55, 57), (43, 50, 57, 59)),
    "upbeat": ("Energetic", 120, (48, 55, 60, 64), (43, 50, 55, 59), (45, 52, 57, 60), (41, 48, 53, 57)),
}
FORMATS = {".mp3": "mp3", ".wav": "wav", ".m4a": "mov", ".aac": "aac", ".ogg": "ogg", ".flac": "flac"}
_LOCK = threading.RLock()


def _user_dir():
    d = config.USERS_DIR / ctx.uid() / "music"
    d.mkdir(parents=True, exist_ok=True)
    return d


def tracks():
    out = [{"id": k, "name": v[0], "category": k, "source": "Original synthesized instrumental"}
           for k, v in BUILTINS.items()]
    for f in sorted(_user_dir().glob("*.json")):
        try:
            info = json.loads(f.read_text(encoding="utf-8"))
            if re.fullmatch(r"u-[0-9a-f]{32}", f.stem) and f.with_suffix(".mp3").is_file():
                out.append({"id": f.stem, "name": str(info["name"])[:100], "category": "custom",
                            "source": "Uploaded by you"})
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return out


def _synth(path, key):
    """Create a quiet, original, seamless four-chord instrumental loop from oscillators."""
    _, bpm, *chords = BUILTINS[key]
    rate, beat = 22050, 60 / bpm
    samples_per_bar = round(4 * beat * rate)
    samples = array.array("h")
    tau = 2 * math.pi
    for chord in chords:
        freqs = [440 * 2 ** ((m - 69) / 12) for m in chord]
        for i in range(samples_per_bar):
            t = i / rate
            pos = t / beat
            phase = pos % 1
            step = int(pos * 2) % len(freqs)
            pulse = (pos * 2) % 1
            envelope = min(1, pulse * 20) * math.exp(-3.5 * pulse)
            pad_env = min(1, t * 5, max(0, (samples_per_bar / rate - t) * 5))
            pad = sum(math.sin(tau * f * t) + .16 * math.sin(tau * f * 2 * t) for f in freqs) * .045 * pad_env
            pluck = (math.sin(tau * freqs[step] * 2 * t) + .22 * math.sin(tau * freqs[step] * 4 * t)) * envelope
            bass = math.sin(tau * freqs[0] / 2 * t) * (.45 + .55 * math.exp(-3 * phase))
            kick = math.sin(tau * (55 * phase * beat + 28 * (1 - math.exp(-20 * phase * beat)) / 20)) * math.exp(-18 * phase * beat)
            if key == "ambient":
                value = pad * 1.3 + pluck * .055 + bass * .035
            elif key == "cinematic":
                value = pad * 1.4 + pluck * .065 + bass * .075 + kick * .045
            elif key == "upbeat":
                value = pad * .75 + pluck * .12 + bass * .095 + kick * .12
            else:
                value = pad + pluck * .095 + bass * .07 + kick * .055
            edge = min(1, i / 180, (samples_per_bar - 1 - i) / 180)
            samples.append(round(max(-.95, min(.95, value * edge)) * 32767))
    if sys.byteorder != "little":
        samples.byteswap()
    with wave.open(str(path), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(rate)
        f.writeframes(samples.tobytes())


def track_path(track_id, create=True):
    if track_id in BUILTINS:
        d = config.DATA_DIR / "music-builtin-v1"
        d.mkdir(parents=True, exist_ok=True)
        p = d / (track_id + ".wav")
        if create and not p.is_file():
            with _LOCK:
                if not p.is_file():
                    tmp = p.with_suffix(".tmp")
                    try:
                        _synth(tmp, track_id)
                        tmp.replace(p)
                    finally:
                        tmp.unlink(missing_ok=True)
        return p
    if not isinstance(track_id, str) or not re.fullmatch(r"u-[0-9a-f]{32}", track_id):
        raise ValueError("Unknown music track.")
    p = _user_dir() / (track_id + ".mp3")
    if not p.is_file():
        raise ValueError("That music track is not in your library.")
    return p


def add_upload(file, filename):
    ext = Path(filename or "").suffix.lower()
    if ext not in FORMATS:
        raise ValueError("Choose MP3, WAV, M4A, AAC, OGG or FLAC audio.")
    with _LOCK:
        d = _user_dir()
        if len(list(d.glob("u-*.mp3"))) >= MAX_TRACKS:
            raise ValueError("Music library is full (100 custom tracks).")
        ident = "u-" + uuid.uuid4().hex
        out = d / (ident + ".mp3")
        with tempfile.TemporaryDirectory(dir=config.TMP_DIR) as work:
            src, dest = Path(work) / ("input" + ext), Path(work) / "track.mp3"
            size = 0
            with src.open("wb") as f:
                while True:
                    chunk = file.read(1024 * 1024)
                    if not chunk:
                        break
                    size += len(chunk)
                    if size > MAX_MB * 1024 * 1024:
                        raise ValueError("Music files must be at most 30 MB.")
                    f.write(chunk)
            if not size:
                raise ValueError("The music file is empty.")
            p = subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-protocol_whitelist", "file,pipe",
                                "-f", FORMATS[ext], "-i", str(src), "-map", "0:a:0", "-vn", "-sn", "-dn",
                                "-t", "600", "-ac", "2", "-ar", "44100", "-c:a", "libmp3lame", "-b:a", "160k",
                                str(dest)], capture_output=True, timeout=90, creationflags=NO_WINDOW)
            if p.returncode or not dest.is_file() or dest.stat().st_size < 512:
                raise ValueError("Could not decode that audio file.")
            name = Path(filename).stem[:100] or "Custom track"
            meta = {"name": name}
            try:
                shutil.move(str(dest), str(out))
                out.with_suffix(".json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
            except Exception:
                out.unlink(missing_ok=True)
                out.with_suffix(".json").unlink(missing_ok=True)
                raise
        return {"id": ident, "name": name, "category": "custom", "source": "Uploaded by you"}


def clean(settings):
    if not isinstance(settings, dict):
        raise ValueError("Invalid music settings.")
    track = settings.get("track", "")
    if not isinstance(track, str):
        raise ValueError("Invalid music track.")
    if track:
        track_path(track, create=False)
    def percent(k, default):
        v = settings.get(k, default)
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or not 0 <= v <= 100:
            raise ValueError("Volume must be from 0 to 100.")
        return round(v)
    for k in ("duck", "fade"):
        if k in settings and not isinstance(settings[k], bool):
            raise ValueError("Invalid music option.")
    return {"track": track, "volume": percent("volume", 15), "voice": percent("voice", 100),
            "duck": settings.get("duck", True), "fade": settings.get("fade", True)}


def _audio_info(path):
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type",
                        "-of", "json", str(path)], capture_output=True, text=True, timeout=20, creationflags=NO_WINDOW)
    if p.returncode:
        raise RuntimeError("Could not inspect the clip audio.")
    info = json.loads(p.stdout)
    duration = float(info["format"]["duration"])
    return duration, any(s.get("codec_type") == "audio" for s in info.get("streams", []))


def mix(video, settings):
    """Mix after video encode; stream-copy the picture, keep timing, write atomically."""
    if not settings:
        return
    s = clean(settings)
    track = s["track"] if s["volume"] else ""
    if not track and s["voice"] == 100:
        return
    duration, has_voice = _audio_info(video)
    if not math.isfinite(duration) or duration <= 0:
        raise RuntimeError("Invalid clip duration.")
    if not track and not has_voice:
        return
    dur = f"{duration:.4f}"
    args = ["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(video)]
    normalize = "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
    voice = f"[0:a:0]{normalize},volume={s['voice']/100},apad,atrim=duration={dur}"
    if track:
        args += ["-stream_loop", "-1", "-i", str(track_path(track))]
        bg = f"[1:a:0]{normalize},atrim=duration={dur},asetpts=PTS-STARTPTS,volume={s['volume']/100}"
        if s["fade"]:
            fade = min(.75, duration / 3)
            bg += f",afade=t=in:st=0:d={fade:.4f},afade=t=out:st={duration-fade:.4f}:d={fade:.4f}"
        if has_voice and s["voice"] > 0:
            if s["duck"]:
                graph = voice + ",asplit=2[v][side];" + bg + "[bg];[bg][side]sidechaincompress=threshold=0.025:ratio=8:attack=20:release=350[duck];[v][duck]amix=inputs=2:duration=first:normalize=0"
            else:
                graph = voice + "[v];" + bg + "[bg];[v][bg]amix=inputs=2:duration=first:normalize=0"
        else:
            graph = bg
    else:
        graph = voice
    graph += ",alimiter=limit=0.95:level=0:latency=1[a]"
    out = video.with_name(video.stem + ".mix.mp4")
    try:
        p = subprocess.run(args + ["-filter_complex", graph, "-map", "0:v:0", "-map", "[a]", "-map_metadata", "0",
                                   "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", dur, "-movflags", "+faststart",
                                   str(out)], capture_output=True, timeout=120, creationflags=NO_WINDOW)
        if p.returncode or not out.is_file():
            raise RuntimeError("Could not mix background music: " + p.stderr.decode("utf-8", "replace")[-300:])
        out.replace(video)
    finally:
        out.unlink(missing_ok=True)
