# MOTH

<p align="center"><img src="assets/moth-mark.png" width="128" alt="MOTH app icon"></p>

MOTH is a Windows desktop AI assistant built from **OpenUltron** and **OpenJarvis** implementations. It runs from a source checkout today; a signed standalone installer is not available yet. On the maintainer workstation, the checkout is at `C:\AI-Apps\MOTH`. Runtime settings, credentials, databases, and logs are kept separately under `%LOCALAPPDATA%\MOTH` by default.

## Install and launch

Requirements: Windows 10/11, Python 3.11–3.13, `uv`, Node.js 22.22+, npm 11.19+ (below 12), and a microphone for voice. Install Ollama separately only if you want local inference. The installer does not install or alter Ollama or download models.

1. Clone or download this repository to a writable folder, then double-click [`Install MOTH.cmd`](Install%20MOTH.cmd). It installs the desktop, voice, browser, Gmail, Telegram, Google/cloud model, and web-search dependencies.
2. Double-click [`Start MOTH.cmd`](Start%20MOTH.cmd). MOTH opens the local HUD and starts the tray icon and floating orb.
3. Say **“MOTH”** to activate the desktop listener, or click the orb/HUD to speak.

MOTH uses ports on loopback only. Its settings and key file are under `%LOCALAPPDATA%\MOTH`; set `MOTH_HOME` to change that location.

## Models and services

- **Local/offline:** MOTH supports Ollama and uses `qwen3:4b-instruct` and `gemma3:4b` on the maintainer workstation. The launcher only selects model names; it does not change or download models. Edit `OMNIROUTE_LOCAL_FALLBACK` and `MOTH_VISION_MODEL` in `Start MOTH.cmd` if your Ollama inventory differs. Set `OLLAMA_HOST` if Ollama is not at `localhost:11434`.
- **Cloud routing:** install OmniRoute with `npm install -g omniroute`, launch it once, and configure the `ultron-free` model combo. Add provider keys to OmniRoute if desired. Cloud model availability and free-tier limits are controlled by those providers.
- **MOTH key file:** optional provider, Telegram, Gmail, and calendar credentials go in `%LOCALAPPDATA%\MOTH\cloud-keys.env`. Gmail and Calendar also depend on their external account settings; Telegram requires a bot token. Do not share this file.

If OmniRoute is not installed or running, MOTH can still serve its local interface and use Ollama when a local model is available. Voice recognition downloads its Whisper model the first time it runs; the first launch therefore needs network access unless the model is already cached.

## Capabilities retained from OpenUltron and OpenJarvis

MOTH carries OpenUltron’s voice assistant, floating orb and HUD, PC and browser controls, screen understanding, action approvals and history, Gmail, Calendar, and Telegram integrations, and the OpenJarvis framework for agents, research and coding workflows, memory, skills, tools, scheduled and continuous agents, model routing, learning, and traces. Features that call third-party services require their corresponding credentials and services. Some agents and optional channels require extra Python packages beyond the Windows desktop install.

The OpenJarvis-based evaluation backends are already present under MOTH’s `ultron` package. MOTH also includes the latest OpenJarvis Ollama host normalization utility, reused by its Ollama engine, embeddings, model download, initialization, and local router paths.

## Development and CI

Install the development extras with the commands in [`CONTRIBUTING.md`](CONTRIBUTING.md). GitHub Actions runs offline Python feature suites, frontend tests, lint and format checks, a frontend production build, and a Python wheel/source build. OpenUltron workflows that could auto-publish or create releases are archived and inactive in this checkout.

MOTH is an alpha source build. It is not signed, and this repository does not yet publish a Windows installer or standalone executable. See [`SECURITY.md`](SECURITY.md) for vulnerability reporting guidance.

## Upstream source comparison

Repositories inspected on 2026-12-13:

- OpenUltron: `codeWithNitish01/OpenUltron`, commit `9012aef2c76dca707d1dc0cb2ef7dbfc441c50cb` (primary source).
- OpenJarvis: `open-jarvis/OpenJarvis`, commit `f433fa85515901390ea22cc4846a4bdedcffefe4`.

The source trees share 956 matching relative Python paths. OpenUltron already had the OpenJarvis agent, tool, memory, skill, connector, channel, scheduling, eval, learning, security, and workflow code, plus its desktop voice assistant. The latest OpenJarvis tree adds Ollama host normalization and renamed Jarvis evaluation backends; the equivalent Ultron evaluation backends were already present, while the host normalization implementation is reused directly in MOTH.

## Attribution and license

MOTH is a derivative work of OpenUltron and OpenJarvis. Original upstream notices and the Apache License 2.0 are retained in [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE). Original source paths and package names remain where needed for compatibility; MOTH’s application title, HUD identity, orb palette, wake word, settings, and runtime data directory are branded separately. See the upstream [OpenUltron repository](https://github.com/codeWithNitish01/OpenUltron) and [OpenJarvis repository](https://github.com/open-jarvis/OpenJarvis) for their respective project histories and credits.
