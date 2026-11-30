# Deployment — Changlong Flor Studio

1. Connect this repository and select the release branch. Use the Dockerfile and exactly one running replica: the render queue is in-process.
2. Attach a persistent volume at /data. It holds SQLite, uploads, clips, settings and speech models. Back up this volume.
3. Set protected environment variables:
   - PEAKCUT_ACCOUNTS=1
   - PEAKCUT_DATA=/data
   - PEAKCUT_HOST=0.0.0.0
   - PEAKCUT_PORT=8765
   - PORT=8765
   - PEAKCUT_PUBLIC_URL=https://YOUR_ACTUAL_DOMAIN (Railway public domain is detected if omitted)
   - CHANGLONG_ADMIN_EMAIL and CHANGLONG_ADMIN_PASSWORD (at least 12 characters; store in the hosting secret manager)
   - PEAKCUT_AI_PROVIDER, PEAKCUT_AI_MODELS, PEAKCUT_AI_KEY if using a hosted AI service, or configure from the administrator dashboard.
4. Deploy with HTTPS, port 8765 and health check /healthz. Allow sufficient disk for videos and CPU/RAM for FFmpeg and transcription. The initial speech model download is approximately 480 MB.
5. Sign in using the provisioned administrator. Remove both bootstrap variables after confirming sign-in. Public signup and external platform login are disabled. Configure SMTP if email-based password reset is needed.
6. Upload a short company-owned video with speech; check transcription, clip generation, trim, export, logo and persistence before sharing the service.

The health check confirms web/database availability, not AI credentials, model readiness or successful rendering. Hosting may incur fees. Use RUN-STUDIO.cmd for a private local workstation.
