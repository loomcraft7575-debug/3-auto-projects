---
trigger: always_on
description: Permanent Zero-Local-Bandwidth Rule for Egypt Home Internet Quota Protection
---

# Zero-Local-Bandwidth Rule (STRICT — EGYPT DATA QUOTA PROTECTION)

1. **NEVER render, download, or upload `.mp4`, `.mp3`, `.wav`, or large media binaries on the local Windows machine (`C:\Users\Ahmed\...`).** The owner is in Egypt on a metered internet data quota.
2. **100% Cloud Video Rendering:** All FFmpeg video rendering, TTS voice synthesis, and multi-language dubbing MUST run exclusively inside **GitHub Actions (`ubuntu-latest`)** via `.github/workflows/youtube_cloud_zero_bandwidth.yml` and publish directly from GitHub's cloud server to GitHub Releases.
3. **100% Cloud-to-Cloud YouTube Publishing:** All YouTube uploads MUST pass the public GitHub Release `.mp4` URL directly to **Zapier Cloud (`YouTubeV4CLIAPI: upload_video`)** (or cloud server-to-server OAuth) so video bytes travel strictly `GitHub Server -> Zapier Server -> YouTube Server` (`0.00 MB` of local bandwidth).
4. **Local Git Sync Protection:** `scripts/github_cloud_sync.py` must always exclude `.mp4`, `.mp3`, `.wav`, `slides`, `Ready_To_Upload`, and heavy binaries so local syncs transfer only kilobytes of plain text code.
