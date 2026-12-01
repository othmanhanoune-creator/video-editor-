# ChanglongFlor Studio

Internal company video production tool. The original video pipeline and AI provider configuration are retained. The customized editor adds eight selectable subtitle languages and a background music library.

## Run locally (Windows, Linux or macOS)

Install Python 3.11 and FFmpeg, including ffprobe. Clone this repository, or extract its source ZIP into a short directory. From the project root:

```sh
python -m pip install -r requirements.txt
python -m studio.server
```

Open http://127.0.0.1:8765/app. Use the existing AI provider and model: click **AI** at the bottom of the sidebar, select the provider, enter the API key, use Find models, then Save and test. The key is kept server-side, in the data directory. No Ollama setup is required.

Alternatively copy .env.example to .env in the repository root and set:

```ini
PEAKCUT_AI_PROVIDER=gemini
PEAKCUT_AI_MODELS=gemini-2.5-flash
PEAKCUT_AI_KEY=REPLACE_WITH_YOUR_OWN_KEY
```

The provider/model shown are examples, not requirements. Keep the existing working provider and model. For an OpenAI-compatible custom endpoint also set PEAKCUT_AI_BASE_URL. Settings already saved from the dashboard override these environment defaults. Never commit the real .env or any API key. The PEAKCUT_ variable names are intentionally retained for compatibility.

## Server deployment (Docker)

Use a persistent Linux server with Docker Compose. The included Dockerfile provides FFmpeg and Noto fonts for Japanese, Korean and Arabic. Use the existing docker-compose.yml, not a static/serverless hosting service. This application needs persistent storage and long-running video workers.

1. Clone the repository and copy .env.example to .env.
2. Fill in the AI settings, PEAKCUT_DOMAIN (your own domain), POSTGRES_PASSWORD (your own strong password), PEAKCUT_ACCOUNTS=1 and COMPOSE_PROFILES=own-https for a dedicated server. Point DNS at the server first.
3. Run docker compose up -d --build. Inspect startup with docker compose logs -f app.
4. Open https://your-domain/app, sign up and grant your own account admin rights with docker compose exec app python -m studio.admin grant you@example.com (replace the address).
5. Sign in as admin and verify the AI connection using the AI page.

Keep the data and pgdata volumes. A first run downloads the original speech model if needed. Restrict public access to authorized staff; open registration can expose the shared AI key's usage budget. See DEPLOY.md for reverse-proxy and storage configuration.

## New clip tools

- Open a completed clip and select any combination of English, Japanese, Korean, Spanish, Portuguese, French, Arabic and German subtitle exports. Original speech remains unchanged. The existing speech-recognition input languages are unchanged.
- Select background music, preview the track, set independent music and original audio volumes, enable ducking and fades, and render again.
- The library includes 100 source-listed CC0 catalogue entries from FreePD.cn, fetched individually when used and cached on the server. Commercial-use rights must be confirmed for custom uploaded music. Source licensing and download availability are provider-dependent.
- New language versions inherit saved background music.

No additional paid music service is required. Existing AI-provider charges and limits still apply. Automatic upstream updates are disabled by default; update this repository explicitly via git pull and restart/rebuild.

## License

This customized application is based on the original open-source PeakCut project. Original copyright notices, license terms and third-party license notices remain applicable; see the repository LICENSE and bundled licenses.
