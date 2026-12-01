"""Run against the local studio; keeps test jobs and exports for inspection."""
import json
import subprocess
import sys
import time
from pathlib import Path
import httpx

BASE = "http://127.0.0.1:8765"
LANGS = ("en","ja","ko","es","pt","fr","ar","de")
client = httpx.Client(base_url=BASE, timeout=180, trust_env=False, headers={"Origin":BASE})
def api(method,path,**kw):
    r=client.request(method,path,**kw)
    if r.is_error:
        raise RuntimeError(f"{method} {path}: {r.status_code} {r.text[:500]}")
    return r.json()
def wait(jid, ids=None):
    deadline=time.monotonic()+3600
    last=None
    while time.monotonic()<deadline:
        j=api("GET",f"/api/jobs/{jid}")
        clips={c["id"]:c for c in j.get("clips",[])}
        status=(j.get("status"),j.get("stage"),tuple((k,c["status"]) for k,c in clips.items()))
        if status!=last:
            print(status,flush=True); last=status
        if ids:
            if all(clips.get(k,{}).get("status") in ("done","error","dropped") for k in ids):
                errors=[(k,clips[k].get("error")) for k in ids if clips[k]["status"]!="done"]
                if errors: raise RuntimeError(f"Render failures: {errors}")
                return j
        elif j.get("status") in ("done","error"):
            if j["status"]=="error": raise RuntimeError(j.get("error") or "Video processing failed.")
            if not any(c["status"]=="done" for c in clips.values()): raise RuntimeError("No clips produced. Try clearer English speech.")
            return j
        time.sleep(3)
    raise TimeoutError("Processing did not finish within one hour. Inspect the dashboard.")
def download(jid, c, path):
    with client.stream("GET",f"/media/{jid}/{c['file']}") as response:
        response.raise_for_status()
        with path.open("wb") as f:
            for chunk in response.iter_bytes(): f.write(chunk)
    probe=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_type","-of","json",str(path)],capture_output=True,text=True,check=True)
    data=json.loads(probe.stdout)
    assert {"video","audio"}.issubset({x["codec_type"] for x in data["streams"]}), f"{path.name}: missing stream"
    assert float(data["format"]["duration"])>0
    print("PASS export:",path.name)
def main():
    print("Keep RUN-FREE-STUDIO.bat running. This test creates a new job in your local data.")
    api("GET","/healthz")
    ai=api("GET","/api/ai")
    if ai.get("provider")!="ollama": raise RuntimeError("Free-only test requires local Ollama.")
    raw=sys.argv[1] if len(sys.argv)>1 else input("Path to a 60-120 second English-speaking video: ").strip().strip('"')
    src=Path(raw)
    if not src.is_file(): raise FileNotFoundError(src)
    options={"max_clips":1,"min_len":15,"max_len":45,"lang":"en","captions":True}
    with src.open("rb") as f:
        j=api("POST","/api/upload",files={"file":(src.name,f,"video/mp4")},data={"options":json.dumps(options)})
    jid=j["id"]
    j=wait(jid)
    c=next(c for c in j["clips"] if c["status"]=="done")
    cid=c["id"]
    out=Path("test-exports")/jid
    out.mkdir(parents=True,exist_ok=True)
    download(jid,c,out/"original.mp4")
    music=api("GET","/api/music")["tracks"]
    catalog=[t for t in music if t.get("license")=="CC0-1.0"]
    assert len(catalog)==100
    print("FreePD music entries:",len(catalog))
    track=next((t for t in catalog if "Advertime" in t["name"]),catalog[0])
    print("Downloading/validating provider track:",track["name"])
    audio=client.get(f"/api/music/{track['id']}/audio")
    if audio.is_error:
        print("Provider unavailable:",audio.status_code,"; using original offline fallback.")
        track={"id":"corporate","name":"Original offline fallback"}
    settings={"track":track["id"],"volume":15,"voice":100,"duck":True,"fade":True}
    api("POST",f"/api/jobs/{jid}/clips/{cid}/render",json={"music":settings})
    j=wait(jid,[cid]); c=next(x for x in j["clips"] if x["id"]==cid)
    download(jid,c,out/"original_with_music.mp4")
    ids={}
    for lang in LANGS:
        x=api("POST",f"/api/jobs/{jid}/clips/{cid}/copy",json={"cap_lang":lang})
        ids[lang]=x["clip"]
    j=wait(jid,list(ids.values()))
    for lang,clipid in ids.items():
        v=next(x for x in j["clips"] if x["id"]==clipid)
        assert v.get("cap_lang")==lang and v.get("music")==settings
        download(jid,v,out/f"clip_{lang}.mp4")
    (out/"test-report.json").write_text(json.dumps({"job":jid,"track":track["name"],"language_exports":list(ids),"source":src.name},indent=2),encoding="utf-8")
    print("All eight files rendered. Review subtitles and music by ear; automatic checks do not prove translation accuracy.")
    print(out.resolve())
if __name__=="__main__": main()
