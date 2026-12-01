"""Free-edition preflight: local AI, catalogue and real FFmpeg audio exports."""
import json
import subprocess
import tempfile
from pathlib import Path
import urllib.request

from studio import config, ctx, music, fetch_model

assert config.env("CHANG_LONG_FREE_ONLY") == "1", "Run via RUN-FREE-STUDIO.bat."
assert fetch_model.ready("en"), "English transcription model missing."
catalog = music._catalog()
assert len(catalog) == 100, f"Expected 100 tracks, got {len(catalog)}"
assert all(t["license"] == "CC0-1.0" for t in catalog.values())
print("PASS: 100 source-linked CC0 music entries; English ASR model installed.")
request = urllib.request.Request("http://127.0.0.1:11434/api/chat",
    data=json.dumps({"model": config.AI_MODELS[0], "messages":[{"role":"user","content":"Translate 'Durable flooring' into French. Reply with only the translation."}], "stream":False}).encode(),
    headers={"Content-Type":"application/json"})
with urllib.request.urlopen(request, timeout=240) as response:
    result=json.load(response)
assert result.get("message", {}).get("content"), "Local model returned no content."
print("PASS: local Ollama inference returned text (no API key).")
def run(*args):
    subprocess.run(args, check=True, capture_output=True)
with tempfile.TemporaryDirectory() as directory, ctx.as_user("smoke-test"):
    d=Path(directory)
    for speech in (True,False):
        video=d/("voice.mp4" if speech else "silent.mp4")
        cmd=["ffmpeg","-y","-v","error","-f","lavfi","-i","color=c=gray:s=320x180:r=24:d=3"]
        if speech:
            cmd+=["-f","lavfi","-i","sine=frequency=440:duration=3","-c:a","aac"]
        run(*(cmd+["-c:v","libx264","-t","3",str(video)]))
        music.mix(video, {"track":"corporate","volume":15,"voice":100,"duck":True,"fade":True})
        dur,audio=music._audio_info(video)
        assert audio and 2.8 < dur < 3.3, f"Unexpected output {dur} / {audio}"
        print("PASS: soundtrack export with" if speech else "PASS: soundtrack export without", "original audio")
print("Preflight passed. Upload a spoken video to test the full clipping and eight-language export pipeline.")
