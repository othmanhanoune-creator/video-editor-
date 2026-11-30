# Changlong Flor Studio

Internal video production workspace. Upload company-owned product, installation, factory and showroom footage, select production moments, edit captions and export branded MP4 clips.

## Run locally

Requires Python 3.10+ and FFmpeg.

```sh
pip install -r requirements.txt
python -m studio.server
```

Open http://127.0.0.1:8765. Configure your AI provider and key in the AI page. English speech recognition downloads once; other speech models are in Settings.

## Internal edition

- File uploads, transcription, editing, caption styles, trimming and export.
- Changlong Flor watermark on newly rendered and re-rendered clips.
- Streamer discovery, external link import and social publishing are disabled.
- Local mode remains the default. For shared use, deploy only behind company VPN or equivalent access controls; do not expose the studio publicly.
- Self-registration is disabled by default. To provision authorized staff in a private deployment, temporarily set `CHANGLONG_ALLOW_SIGNUP=1`, create staff accounts, and set it back to `0`. Social OAuth sign-in is disabled.
- Existing data and `PEAKCUT_*` settings remain compatible.
- Original social-workflow tests require adaptation for this internal edition.

## Licensing

Derived from PeakCut, MIT licensed. Original copyright and permission notices are retained in [LICENSE](LICENSE). See [TRADEMARKS.md](TRADEMARKS.md) for upstream trademark terms. Speech models, fonts and dependencies retain their original licenses.
