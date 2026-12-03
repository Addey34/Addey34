# Technical landscape

<a href="../README.md"><img src="../assets/atlas/action-home.svg" width="82" height="32" alt="Profile" /></a> <a href="./evidence-map.md"><img src="../assets/atlas/action-work.svg" width="112" height="32" alt="Case studies" /></a> <a href="./engineering-method.md"><img src="../assets/atlas/action-method.svg" width="86" height="32" alt="Method" /></a> <a href="./public-evidence.md"><img src="../assets/atlas/action-activity.svg" width="86" height="32" alt="Activity" /></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/atlas/chapter-rule-dark.svg" />
  <img src="../assets/atlas/chapter-rule-light.svg" alt="" width="100%" />
</picture>

**ATLAS / 01 — CAPABILITIES**

Web, data, spatial computing and applied AI.

Eight engineering domains connect practical capabilities, technologies and selected evidence. The inventory distinguishes applied project experience, research and earlier work.

[Detailed technology inventory](#technology-inventory) · [Current research](#current-research) · [Selected public sources](#selected-public-sources)

<table width="100%">
  <tr><td valign="top" width="56"><img src="../assets/atlas/domain-web.svg" width="44" height="44" alt="" /></td><td><strong>Web products and backend</strong><br /><a href="#web-and-product-engineering">Web and product engineering</a><br /><a href="#backend-and-data-systems">Backend and data systems</a></td></tr>
  <tr><td valign="top" width="56"><img src="../assets/atlas/domain-spatial.svg" width="44" height="44" alt="" /></td><td><strong>Spatial and real-time systems</strong><br /><a href="#real-time-3d-and-scientific-visualization">Real-time 3D and scientific visualization</a><br /><a href="#games-and-connected-experiences">Games and connected experiences</a></td></tr>
  <tr><td valign="top" width="56"><img src="../assets/atlas/domain-compute.svg" width="44" height="44" alt="" /></td><td><strong>Compute and automation</strong><br /><a href="#local-ai-and-media-pipelines">Local AI and media pipelines</a><br /><a href="#data-discovery-and-automation">Data discovery and automation</a></td></tr>
  <tr><td valign="top" width="56"><img src="../assets/atlas/domain-quality.svg" width="44" height="44" alt="" /></td><td><strong>Reliability and orchestration</strong><br /><a href="#infrastructure-and-software-quality">Infrastructure and software quality</a><br /><a href="#ai-assisted-engineering">AI-assisted engineering</a></td></tr>
</table>

## Web and product engineering

### Typed application development

Build modular browser applications with native web technologies, typed components, state and build tooling. Work with progressive web applications and multilingual interfaces.

**Tools**
`TypeScript` `JavaScript` `Vite` `HTML/CSS` `PWA` `i18n`
**Related work:** [MagNotes](./evidence-map.md#magnotes) · [Portfolio](./evidence-map.md#portfolio) · [Ludora](./evidence-map.md#ludora).

### Responsive interfaces

Design responsive interfaces, rich editing, state and navigation workflows with native web technologies and component frameworks. Include keyboard interaction, accessibility checks and product administration.

**Tools**
`HTML/CSS` `React` `React Router` `Vue 3` `Pinia` `Tailwind CSS` `TipTap`
**Related work:** [MagNotes](./evidence-map.md#magnotes).

### Creative interaction

Compose scroll-driven experiences and motion with attention to the user's reading and navigation.

**Tools**
`GSAP` `Lenis`
**Related work:** [Portfolio](./evidence-map.md#portfolio).

## Backend and data systems

### API and service integration

Connect applications to backend services through HTTP APIs and explicit data contracts.

**Tools**
`Node.js` `Express` `Python` `FastAPI` `Starlette` `REST`
**Related work:** [AIGen](./evidence-map.md#aigen) · [SiteGuardian](./evidence-map.md#siteguardian).

### Data validation

Define structured inputs and outputs, validating data at application boundaries. Apply explicit contracts, idempotency, atomic operations, concurrency boundaries, locks, quotas and bounded retries where appropriate.

**Tools**
`Pydantic` `Zod` `JSON Schema`

### Persistence and data modelling

Choose document, relational or embedded storage according to application and data needs. Work with versioned migrations, data integrity and recovery procedures.

**Tools**
`MongoDB` `Mongoose` `PostgreSQL` `SQLite` `SQL` `CSV/JSON`
**Related work:** [MagNotes](./evidence-map.md#magnotes) · [SiteGuardian](./evidence-map.md#siteguardian).

### Resumable data and file workflows

Design resumable transfers and uploads, HTTP Range handling, disk and object storage, durable work queues and recovery checkpoints across different systems.

**Tools and patterns**
`tus` `HTTP Range` `file streaming` `object storage` `SQLite`

## Real-time 3D and scientific visualization

### Interactive rendering

Create interactive browser scenes, shader-driven materials and procedural geometry. Address level of detail, mesh compression, asset preparation, progressive texture loading, GPU memory and rendering budgets.

**Tools**
`Three.js` `WebGL` `GLSL` `Blender/Python` `glTF/GLB` `meshoptimizer` `xatlas`
**Related work:** [Galaxy 3D](./evidence-map.md#galaxy-3d) · [Portfolio](./evidence-map.md#portfolio).

### Immersive experiences

Explore browser-based immersive interaction and spatial presentation through WebXR. Physical-headset validation remains outside the verified scope.

**Tools**
`WebXR`
**Related work:** [Galaxy 3D](./evidence-map.md#galaxy-3d).

### Scientific data integration

Integrate astronomical calculations, orbital propagation, scientific datasets and geospatial information into interactive visualizations. Keep data provenance and rendering scale distinct. Work with celestial mechanics, reference frames, star coordinates, geodesy, planetary tiles, relief, imagery, 3D buildings and weather datasets; coverage and source rights vary.

**Tools**
`Astronomy Engine` `satellite.js / SGP4` `JPL Horizons` `SPICE / spiceypy` `NASA/PDS` `IAU` `USGS` `CelesTrak` `NumPy` `SciPy` `Pillow` `mathjs`
**Related work:** [Galaxy 3D](./evidence-map.md#galaxy-3d).

## Games and connected experiences

### Game interaction

Create browser-based game interfaces and reusable interaction systems.

**Tools**
`Canvas` `TypeScript`
**Related work:** [Ludora](./evidence-map.md#ludora).

### Connected game systems

Build connected game systems with multiplayer services, shared progression, bots, deterministic logic and versioned state. Selected game implementations include authoritative state and private per-seat snapshots.

**Tools**
`Nakama` `WebSocket` `ws` `PostgreSQL`
**Related work:** [Ludora](./evidence-map.md#ludora).

## Local AI and media pipelines

### Model integration

Integrate local model inference into application workflows and service interfaces. Address runtime distribution, hardware compatibility, 4-bit quantization, reduced precision, VRAM/RAM constraints and CPU/GPU execution. Work with signed catalogues and artifacts and Windows/Linux installation checks.

**Tools**
`Python` `PyTorch` `Diffusers` `Transformers` `tokenizers` `Accelerate` `PEFT` `bitsandbytes` `xformers` `CUDA` `FastAPI`
**Related work:** [AIGen](./evidence-map.md#aigen).

### Local runtime exploration

Explore local model formats, alternate inference runtimes and hosted compute as research and integration options.

**Local exploration and environment**
`Ollama` `llama.cpp` `GGUF` `ONNX Runtime` `DirectML` · RunPod remains an inactive hosted-compute option.
**Related work:** [AIGen](./evidence-map.md#aigen).

### Media processing

Combine audiovisual processing, transcription, speech synthesis, scene detection and editing interchange in local media workflows. Editing automation and some multimodal integrations remain experimental.

**Tools**
`FFmpeg` `NVENC` `WhisperX` `OpenTimelineIO` `PySceneDetect` `Qwen3-VL` `Kokoro TTS`

## Data discovery and automation

### Browser automation

Build repeatable browser workflows for collection, interaction and verification.

**Tools**
`Playwright`
**Related work:** [SiteGuardian](./evidence-map.md#siteguardian).

### Structured collection

Collect and organize data for downstream analysis and retrieval. Explore normalization, provenance, cross-source identity, deduplication, incremental acquisition, catalogue revisions, withdrawal, expiry and recovery checkpoints.

**Tools**
`Python` `Node.js` `SQLite`

### Visual perception

Explore image-based observation and text extraction for automation workflows.

**Tools**
`OCR` `OpenCV` `YOLO`

**Scope:** experimental computer vision.

### Information retrieval and recommendation

Research lexical retrieval, contextual ranking, diversification and offline evaluation using synthetic corpora, holdouts, ablations and blind annotation. Semantic retrieval and rank fusion are evaluated within laboratory workflows.

**Experimental tools and patterns**
`TF-IDF` `lexical hashing` `MMR` `RRF` `RSS/HN/Crossref fixtures`

**Semantic research:** E5 integration explored; inference remains to be demonstrated.

### Business workflow and decision support

Develop structured intake, qualification, decision-support dashboards, commerce catalogues, administration, promotions, imports and browser-assisted workflows. Integrate external services with explicit configuration, validation and activation controls.

**Tools and patterns**
`React` `Express` `MongoDB Atlas` `Cloudflare R2` `S3 SDK` `Stripe` `Sendcloud` `Brevo`

<details>
<summary><strong>Commerce integrations and validation scope</strong></summary>

| Service | Implemented and verified |
| --- | --- |
| Stripe | Checkout and webhook integration; sandbox flows qualified, live account and webhook configuration verified. |
| Sendcloud | Shipping options, pricing and relay-point integration; real provider API checked in read-only mode. |
| Brevo | Transactional email integration, verified sending domain and confirmed message reception. |

**Activation boundary:** live payment transactions, paid shipping labels and carrier tracking webhooks have not been qualified end to end. Marketing campaigns have been implemented with simulated sending; live campaign delivery requires separate activation and validation.

</details>

## Infrastructure and software quality

### Service operation

Work with containerized services, reverse proxies, cloud and edge hosting, object storage and system scripting.

**Tools**
`Docker` `Docker Compose` `Caddy` `systemd` `Oracle Cloud` `Cloudflare Pages/Workers/R2` `Google Cloud Run` `MongoDB Atlas` `Linux` `Windows` `WSL` `PowerShell`

### Continuous verification

Organize repeatable builds, unit and integration tests, revision-specific qualification, release gates and rollback planning.

**Tools**
`GitHub Actions` `CircleCI` `Vitest` `Jest` `pytest` `Testing Library` `Supertest` `happy-dom` `mongodb-memory-server`
**Related work:** [SiteGuardian](./evidence-map.md#siteguardian).

### Browser quality and accessibility

Use browser tests, performance checks and accessibility checks to evaluate interactive behavior.

**Tools**
`Playwright` `axe-core` `Lighthouse` · `BrowserStack`

Coverage is defined by each project's browser and device test matrix.
**Related work:** [Galaxy 3D](./evidence-map.md#galaxy-3d) · [MagNotes](./evidence-map.md#magnotes) · [Portfolio](./evidence-map.md#portfolio).

### Secret scanning

Include automated secret scanning in repository quality controls.

**Tools**
`Gitleaks`

### Security and data integrity

Work with authentication, session boundaries, content security, signed artifacts, recovery and privacy-aware data lifecycles as applicable to each product.

**Tools and patterns**
`JWT` `OAuth 2.0` `bcrypt/bcryptjs` `scrypt` `helmet` `CSP` `sanitize-html` `rate limits` `integrity checks` `encrypted backups`

Apply revocation, per-device sessions, cross-tab coordination, injection prevention, data minimization, consent, withdrawal and opposition, export and deletion where relevant. These are engineering practices; independent security audits and legal certification are separate matters.

**Related work:** [MagNotes](./evidence-map.md#magnotes) · [AIGen](./evidence-map.md#aigen).

## AI-assisted engineering

### Agent coordination

Coordinate specialized AI tools for research, implementation and technical supervision through work-package contracts, acceptance criteria and explicit handoffs.

**Tools**
`Claude Code` `ChatGPT` `Codex` `MCP client`

### Versioned delivery

Coordinate changes through version control, isolated branches and worktrees, separating implementation, verification and release approval.

**Tools**
`Git` `GitHub` `GitHub CLI` `worktrees`

## Previous projects and additional experience

Historical and additional experience outside the main stack includes `Angular`, `Next.js`, `Astro`, `React Native`, `Java`, `C#`, `Android/Java`, `Spring Boot`, `Prisma`, `Redis / Upstash`, `Firebase`, `Nginx` and `Contentful`. The depth and current status differ between projects.

[Earlier work and explorations](./evidence-map.md#additional-work-and-explorations)

## Technology inventory

<details>
<summary><strong>Development tools and build ecosystem</strong></summary>

`pnpm` `npm` `uv` `Git` `GitHub CLI` `ESLint` `Prettier` `Biome` `Ruff` `esbuild` `knip` `sharp` `lightningcss` `Handlebars`

</details>

<details>
<summary><strong>Generative model families and media techniques encountered</strong></summary>

| Area | Model families and techniques |
| --- | --- |
| Images | Stable Diffusion 1.5 / XL / 3 / 3.5, FLUX.1 / FLUX.2 klein / FLUX Kontext, PixArt-Σ, Sana, Z-Image |
| Conditioning and adaptation | ControlNet, IP-Adapter, LoRA |
| Video | SVD, AnimateDiff, LTX |
| Enhancement and segmentation | Real-ESRGAN, BiRefNet |
| Audio and speech | Whisper, Chatterbox, Stable Audio |

Third-party models and techniques encountered through integration or research. Runtime support depends on hardware and feature scope; this is a technology inventory rather than a compatibility matrix.

</details>

<details>
<summary><strong>Additional experimental techniques</strong></summary>

`LSTM` `behaviour trees` `GOAP` · computer vision and local language/vision research.

</details>

## Current research

Current research focuses on information retrieval, recommender systems and reusable decision-support workflows, with laboratory evaluation of retrieval, ranking, diversity and semantic integration.

The objective is to translate those experiments into reliable, useful systems through progressive validation.

[How I work](./engineering-method.md#from-design-to-delivery)

## Selected public sources

<details>
<summary>Project manifests and technical sources</summary>

### Galaxy 3D

[Live](https://galaxy.adrianguichard.dev) · [Pinned evidence](https://github.com/Addey34/galaxy-3d/blob/0cf95996bce17ada5025bf68056944a1ae502b61/package.json)

- **Runtime declarations:** Astronomy Engine · satellite.js · Three.js.
- **Development declarations:** axe-core · Playwright · ESLint · meshoptimizer · Prettier · TypeScript · Vite · Vitest · xatlas · Zod.

### Ludora

[Live](https://ludora.adrianguichard.dev) · [Pinned evidence](https://github.com/Addey34/ludora-showcase/blob/dc90b61aba3f3e2c2648d130568158e2f2f8c8f4/README.md)

- **Public showcase:** TypeScript · Vite · Canvas / browser rendering · Nakama.

### MagNotes

[Live](https://magnotes.adrianguichard.dev) · [Pinned evidence](https://github.com/Addey34/magnotes-frontend/blob/b1857ad201a9c4af705d11434eba618810e58921/package.json)

- **Runtime declarations:** Axios · jwt-decode · React · SortableJS.
- **Development declarations:** axe-core · Playwright · ESLint · Jest · Prettier · TypeScript · Vite.

### Portfolio 2.0

[Live](https://adrianguichard.dev) · [Pinned evidence](https://github.com/Addey34/my-portfolio-ag-2.0/blob/0dcc0ae3ab6b17833e0c6c0543395793cb77b00e/package.json)

- **Runtime declarations:** GSAP · Lenis · Three.js.
- **Development declarations:** Playwright · ESLint · Prettier · TypeScript · Vite · Vitest.

</details>

---

<a href="../README.md"><img src="../assets/atlas/action-home.svg" width="82" height="32" alt="Back to profile" /></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/atlas/signature-dark.svg" />
  <img src="../assets/atlas/signature-light.svg" alt="Adrian Guichard — personal signature" width="242" />
</picture>
