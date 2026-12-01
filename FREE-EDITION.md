# ChanglongFlor Studio — Free local test edition

Use Windows 10/11, Python 3.11, FFmpeg and Ollama. Run **RUN-FREE-STUDIO.bat** from the extracted repository (a short path, e.g. C:\JCLStudio). It asks before installing missing tools, pulls the local Qwen2.5 7B model and downloads the English transcription model if missing. It runs Python syntax checks, a real local model call and FFmpeg soundtrack smoke tests. Start-up opens the editor on http://127.0.0.1:8765/app. No paid AI account or cloud key is required. Close the terminal to stop.

First installation needs Internet, several GB of disk space and adequate RAM; 16 GB RAM recommended, GPU optional. Downloads may be blocked or slow on some China networks. The local English model is approximately 480 MB. The current original speech pipeline supports English and an optional Arabic model; the eight target languages are translated subtitles, not eight source speech recognizers. Use English spoken footage for the initial test. Native-script Japanese, Korean and Arabic captions require working system fonts; install Noto Sans CJK JP/KR and Noto Sans Arabic if glyphs are missing.

## Full pipeline test
1. Upload a 60–120 second English-speaking product demo or factory-tour video. Select a style, then Make clips.
2. Open a completed clip. Under Background music choose a FreePD track. Preview, set music at 15% and voice at 100%, enable ducking and fades, Apply music and render.
3. After completion select the eight Caption languages and Create language versions. Leave the original untouched.
4. Download the eight MP4s, checking translated text, native fonts, synchronization, original voice and the mixed soundtrack. Check the English export as well.
5. Export without music and compare. Try a silent video if appropriate; speech-based automatic clipping may require a manual cut for silent footage.

100 CC0 source-listed recordings are included as catalogue metadata and download links, not bundled audio files. Tracks are downloaded individually only when selected and cached locally. If a provider download is unavailable, use the source page or upload an authorized file. CC0 is stated by the archive at https://freepd.cn/music/about; retain source records. Built-in original synthesized tracks also remain available as offline fallbacks. Do not buy any bulk package.

Free-only mode pins AI to localhost Ollama and disables external social/upstream updater workers. Software is free of recurring API charges; electricity, hardware, bandwidth and optional services are not included. Keep original open-source license notices. Actual AI output and rendered quality depend on your hardware and input. This is a test edition, not a certified production release.

## Automated test
With the studio running, double-click TEST-PIPELINE.bat and enter the full path to a short English product video. The script submits a real job, attempts one FreePD download (falls back offline if unavailable), applies music and queues all eight translations. It saves original, mixed and translated MP4s in test-exports/<job-id>/ and checks that each has playable video and audio streams. Review the actual captions and audio before commercial use. This can take substantial time on CPU-only machines.
