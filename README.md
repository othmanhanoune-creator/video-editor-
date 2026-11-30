# Changlong Flor Studio

Internal production workspace for company-owned product, factory, showroom and exhibition footage. Upload video, select a caption style, generate clips, review and export. Newly rendered clips carry the Changlong mark. Public-stream discovery, channel recording, campaigns and external publishing are disabled.

## Local workstation

Install Python 3.11 and FFmpeg. On Windows, extract the repository to a short path and double-click RUN-STUDIO.cmd. The first launch installs dependencies and downloads the speech model (approximately 480 MB). Open http://127.0.0.1:8765/app and configure the AI service from the AI page. The local service binds to loopback only.

## Company server

Use the Dockerfile or Railway configuration. A persistent disk, a single continuously running instance, and protected environment variables are required; see [deployment instructions](DEPLOY.md). Never commit company footage, model credentials or staff passwords.

## License

The underlying open-source software remains under its original MIT license; see [LICENSE](LICENSE) and [TRADEMARKS.md](TRADEMARKS.md). Third-party model, font and dependency licenses remain applicable.
