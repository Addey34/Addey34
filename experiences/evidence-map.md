# Selected work

<a href="../README.md"><img src="../assets/atlas/action-home.svg" width="82" height="32" alt="Profile" /></a> <a href="./technical-index.md"><img src="../assets/atlas/action-capabilities.svg" width="112" height="32" alt="Capabilities" /></a> <a href="./engineering-method.md"><img src="../assets/atlas/action-method.svg" width="86" height="32" alt="Method" /></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/atlas/chapter-rule-dark.svg" />
  <img src="../assets/atlas/chapter-rule-light.svg" alt="" width="100%" />
</picture>

**ATLAS / 02 — CASE STUDIES**

Problems, architectural choices and documented results.

Six perspectives on my AI-assisted engineering practice. Each case presents the documented outcome, problem, architecture and supporting evidence.

## Projects

<table width="100%">
  <tr><td width="56"><img src="../assets/atlas/domain-spatial.svg" width="44" height="44" alt="" /></td><td><strong><a href="#galaxy-3d">Galaxy 3D</a></strong><br />Interactive scientific visualization</td></tr>
  <tr><td width="56"><img src="../assets/atlas/domain-spatial.svg" width="44" height="44" alt="" /></td><td><strong><a href="#ludora">Ludora</a></strong><br />Browser game platform</td></tr>
  <tr><td width="56"><img src="../assets/atlas/domain-web.svg" width="44" height="44" alt="" /></td><td><strong><a href="#magnotes">MagNotes</a></strong><br />Visual productivity application</td></tr>
  <tr><td width="56"><img src="../assets/atlas/domain-compute.svg" width="44" height="44" alt="" /></td><td><strong><a href="#aigen">AIGen</a></strong><br />Product in development</td></tr>
  <tr><td width="56"><img src="../assets/atlas/domain-quality.svg" width="44" height="44" alt="" /></td><td><strong><a href="#siteguardian">SiteGuardian</a></strong><br />Earlier controlled pilot</td></tr>
  <tr><td width="56"><img src="../assets/atlas/domain-web.svg" width="44" height="44" alt="" /></td><td><strong><a href="#portfolio">Portfolio 2.0</a></strong><br />Interactive engineering portfolio</td></tr>
</table>

### Galaxy 3D

**Interactive scientific visualization**

<a href="https://galaxy.adrianguichard.dev"><img src="../assets/atlas/action-live.svg" width="70" height="32" alt="Galaxy 3D — Live experience" /></a> <a href="https://github.com/Addey34/galaxy-3d"><img src="../assets/atlas/action-source.svg" width="84" height="32" alt="Galaxy 3D — Source" /></a>

> **Documented result**
>
> Explore the solar system progressively from broad views toward planetary surfaces. Astronomical sources and comparisons with JPL Horizons are documented. The 4 December 2026 release extends Ganymede imagery to a 16,384-pixel sampling grid, with explicit provenance and effective-resolution limits.

**Problem.** Make astronomical distances and scientific data navigable without losing visual clarity.

**Engineering approach.** Use ephemerides, a real-scale exploration mode and a compressed educational scale. Adapt rendering detail to the view.

**System flow**

`Astronomical data` → `Scale and navigation` → `Adaptive rendering`

<details>
<summary><strong>Technical evidence and related capabilities</strong></summary>

**Scientific imagery pipeline.** Ganymede's USGS mosaic is delivered through NASA Trek tiles. The registry distinguishes candidate acquisition-date envelopes from exact mosaic dates and sampling resolution from observed detail. The increased sampling does not create new observations. [Tileset registry](https://github.com/Addey34/galaxy-3d/blob/a60f524edb8f37f83726cc08e109f6809c348ad9/src/registry/products/tilesets/ganymede-voyager-galileossi-global-1km.json) · [Provenance logic](https://github.com/Addey34/galaxy-3d/blob/a60f524edb8f37f83726cc08e109f6809c348ad9/src/core/imageryProvenance.ts) · [Release evidence](https://github.com/Addey34/galaxy-3d/pull/612)

**Public educational exhibit.** A bounded power-law mapping compares compressed and proportional astronomical distances using three reference bodies. It is a scale illustration, not an orbital simulation. [Scale model](https://github.com/Addey34/my-portfolio-ag-2.0/blob/d85a151c13e6d5d64c7978ce051d0867877d611a/src/visual/galaxyScaleModel.ts)

**Related capabilities:** [Interactive rendering](./technical-index.md#interactive-rendering) · [Immersive experiences](./technical-index.md#immersive-experiences) · [Scientific data integration](./technical-index.md#scientific-data-integration) · [Browser quality and accessibility](./technical-index.md#browser-quality-and-accessibility).

[Technical manifest](https://github.com/Addey34/galaxy-3d/blob/a60f524edb8f37f83726cc08e109f6809c348ad9/package.json)

</details>

[Back to projects](#projects)

---

### Ludora

**Browser game platform**

<a href="https://ludora.adrianguichard.dev"><img src="../assets/atlas/action-live.svg" width="70" height="32" alt="Ludora — Live experience" /></a> <a href="https://github.com/Addey34/ludora-showcase"><img src="../assets/atlas/action-showcase.svg" width="98" height="32" alt="Ludora — Technical showcase" /></a>

> **Documented result**
>
> Room creation and launch were tested, with complete matches validated on a sample of games.

**Problem.** Bring distinct games together without reproducing the platform infrastructure for each one.

**Engineering approach.** Isolate games in a multi-page architecture while sharing profiles, scores, progression and multiplayer services through common layers.

**System flow**

`Isolated games` → `Shared progression` → `Nakama rooms`

<details>
<summary><strong>Technical evidence and related capabilities</strong></summary>

**Public educational exhibit.** A local two-client simulation demonstrates authoritative state, version checks, rejected commands and convergence under simulated latency, with an injectable clock. It does not connect to live game servers. [Synchronization model](https://github.com/Addey34/my-portfolio-ag-2.0/blob/d85a151c13e6d5d64c7978ce051d0867877d611a/src/visual/ludoraSyncModel.ts)

**Related capabilities:** [Game interaction](./technical-index.md#game-interaction) · [Connected game systems](./technical-index.md#connected-game-systems) · [Typed application development](./technical-index.md#typed-application-development).

[Pinned showcase](https://github.com/Addey34/ludora-showcase/blob/dc90b61aba3f3e2c2648d130568158e2f2f8c8f4/README.md)

</details>

[Back to projects](#projects)

---

### MagNotes

**Visual productivity application**

<a href="https://magnotes.adrianguichard.dev"><img src="../assets/atlas/action-live.svg" width="70" height="32" alt="MagNotes — Live experience" /></a> <a href="https://github.com/Addey34/magnotes-frontend"><img src="../assets/atlas/action-source.svg" width="84" height="32" alt="MagNotes — Public frontend" /></a>

> **Documented result**
>
> The portfolio records browser tests, an accessibility audit and a successful production check on 14 October 2026 for the containerized application.

**Problem.** Organize notes without losing the spatial relationships that give ideas context.

**Engineering approach.** Use one data model across the freeform canvas, Kanban, calendar and timeline. Connect a React interface to a Node and MongoDB backend.

**System flow**

`Notes and links` → `Shared data model` → `Multiple views`

<details>
<summary><strong>Technical evidence and related capabilities</strong></summary>

**Public educational exhibit.** One fictional note model feeds graph, Kanban and timeline projections. Editing the shared state changes the projections without maintaining separate view stores. [Knowledge model](https://github.com/Addey34/my-portfolio-ag-2.0/blob/d85a151c13e6d5d64c7978ce051d0867877d611a/src/visual/magnotesKnowledgeModel.ts)

**Related capabilities:** [Typed application development](./technical-index.md#typed-application-development) · [Responsive interfaces](./technical-index.md#responsive-interfaces) · [Browser quality and accessibility](./technical-index.md#browser-quality-and-accessibility) · [Persistence and data modelling](./technical-index.md#persistence-and-data-modelling).

[Technical manifest](https://github.com/Addey34/magnotes-frontend/blob/b1857ad201a9c4af705d11434eba618810e58921/package.json)

</details>

[Back to projects](#projects)

---

### AIGen

**Product in development**

<a href="https://app.adrianguichard.dev/"><img src="../assets/atlas/action-interface.svg" width="104" height="32" alt="AIGen — Public interface" /></a>

> **Documented result**
>
> A documented test on 22 November 2026 generated a real 512 × 512 image using CPU in a clean Windows 11 VM. A second local test on 23 November checked original PNG download and reopening.

**Problem.** Make local AI computation accessible from a web interface while managing dependencies and hardware-specific runtimes.

**Engineering approach.** Separate the launcher, compatible runtime and third-party models. Coordinate persistent jobs through FastAPI and a paired local agent, with signed runtime manifests and file integrity checks.

**System flow**

`Browser` → `Persistent jobs` → `Local agent` → `Runtime and models`

<details>
<summary><strong>Technical evidence and related capabilities</strong></summary>

**Validation scope.** The dated tests cover the specified local environment. The portfolio exhibit is a separate simulation of job transitions.

**Related capabilities:** [API and service integration](./technical-index.md#api-and-service-integration) · [Model integration](./technical-index.md#model-integration) · [Local runtime exploration](./technical-index.md#local-runtime-exploration).

[Educational model source](https://github.com/Addey34/my-portfolio-ag-2.0/blob/d85a151c13e6d5d64c7978ce051d0867877d611a/src/visual/aigenExecutionModel.ts)

</details>

[Back to projects](#projects)

---

### SiteGuardian

**Earlier controlled pilot**

<a href="https://siteguardian.adrianguichard.dev/"><img src="../assets/atlas/action-demo.svg" width="78" height="32" alt="SiteGuardian — Fictional demo" /></a>

> **Documented result**
>
> The portfolio documents failure, recovery and regression on 1 September 2026, followed by 260 passing tests and successful frontend and API builds on 2 September 2026.

**Problem.** Turn website anomalies into verifiable recovery rather than isolated alerts.

**Engineering approach.** Model acknowledgement, resolution and regression separately. Require a fresh healthy check of the affected page before closing its incident.

**System flow**

`Observation` → `Incident` → `Fresh check` → `Recovery or regression`

<details>
<summary><strong>Technical evidence and related capabilities</strong></summary>

**Validation scope.** The earlier pilot and dated tests are historical evidence. The public demonstration and resilience exhibit use fictional observations to illustrate incident state transitions.

**Related capabilities:** [API and service integration](./technical-index.md#api-and-service-integration) · [Persistence and data modelling](./technical-index.md#persistence-and-data-modelling) · [Browser automation](./technical-index.md#browser-automation) · [Continuous verification](./technical-index.md#continuous-verification).

[Educational model source](https://github.com/Addey34/my-portfolio-ag-2.0/blob/d85a151c13e6d5d64c7978ce051d0867877d611a/src/visual/siteguardianResilienceModel.ts)

</details>

[Back to projects](#projects)

---

### Portfolio

**Interactive engineering portfolio**

<a href="https://www.adrianguichard.dev/"><img src="../assets/atlas/action-live.svg" width="70" height="32" alt="Portfolio — Live portfolio" /></a> <a href="https://github.com/Addey34/my-portfolio-ag-2.0"><img src="../assets/atlas/action-source.svg" width="84" height="32" alt="Portfolio — Source" /></a>

> **Documented result**
>
> The 4 December 2026 release combines a curated interactive 3D experience, a versioned Blender asset pipeline and educational exhibits. Release qualification records reproducible model exports, verified build artifacts and browser checks.

**Problem.** Present technical work through interactive experiences rather than a static list of projects.

**Engineering approach.** Combine a structured project catalogue with art direction, scripted 3D asset production and interactive technical models. Keep content accessible independently of WebGL and separate illustrative simulations from product execution.

**System flow**

`Project catalogue` + `Blender assets` → `Interactive presentation` → `Browser verification`

<details>
<summary><strong>Technical evidence and related capabilities</strong></summary>

**Rendering implementation.** A texture preparation cache tracks both texture and source versions; the reflection loader reads a prefiltered atlas when available and permits procedural fallback. [Texture cache](https://github.com/Addey34/my-portfolio-ag-2.0/blob/d85a151c13e6d5d64c7978ce051d0867877d611a/src/visual/TextureWarmupCache.ts) · [Reflection loader](https://github.com/Addey34/my-portfolio-ag-2.0/blob/d85a151c13e6d5d64c7978ce051d0867877d611a/src/visual/studioReflection.ts)

**Asset and interaction pipeline.** Scripted Blender construction produces articulated scene objects; the Vite build emits compressed GLB assets under content-derived paths. Browser scenarios cover interactive exhibits and correspondence, including reduced-motion and no-WebGL fallback paths. Mobile qualification is emulation-based, with portrait transitions and short landscape layouts remaining review areas. [Blender construction](https://github.com/Addey34/my-portfolio-ag-2.0/blob/d85a151c13e6d5d64c7978ce051d0867877d611a/tools/build_contact_letter.py) · [Model transport](https://github.com/Addey34/my-portfolio-ag-2.0/blob/d85a151c13e6d5d64c7978ce051d0867877d611a/tools/modelAssets.ts) · [Browser scenarios](https://github.com/Addey34/my-portfolio-ag-2.0/blob/d85a151c13e6d5d64c7978ce051d0867877d611a/e2e/frontend-mastery.spec.ts) · [Release evidence](https://github.com/Addey34/my-portfolio-ag-2.0/pull/79)

**Related capabilities:** [Typed application development](./technical-index.md#typed-application-development) · [Creative interaction](./technical-index.md#creative-interaction) · [Interactive rendering](./technical-index.md#interactive-rendering) · [Browser quality and accessibility](./technical-index.md#browser-quality-and-accessibility).

[Technical manifest](https://github.com/Addey34/my-portfolio-ag-2.0/blob/d85a151c13e6d5d64c7978ce051d0867877d611a/package.json)

</details>

[Back to projects](#projects)

## Additional work and explorations

Beyond the six selected cases, my work spans business applications, specialist tools, research and earlier projects. This overview groups non-public work by purpose and distinguishes implementation, research and historical experience.

<details>
<summary><strong>Product and business applications</strong></summary>

| Work area | Engineering experience | Scope |
| --- | --- | --- |
| Custom commerce | Product catalogues, administration, customization, checkout, shipping and transactional email | Implemented integrations with scoped provider validation |
| Business workflow tools | Structured intake, qualification, decision support and document workflows | Local tooling and earlier experiments |
| Large-file transfer | Resumable transfer, streaming, storage and access control | Restricted service / engineering work |
| Mathematical interfaces | Interactive calculations, reactive UI and functional validation | Application experience |
| Nutrition tools | Structured food data and nutrition calculations | Earlier application work; data provenance not independently verified |

</details>

<details>
<summary><strong>Data, automation and local compute</strong></summary>

| Work area | Engineering experience | Scope |
| --- | --- | --- |
| Content discovery | Intersource data, retrieval, ranking and offline evaluation | Experimental laboratory |
| Browser workflows | Repeatable interaction, validation and simulated flows | Experimental, simulation-based validation |
| Multimedia pipelines | Local audio/video processing, transcription, synthesis and scene detection | Partial qualification |
| Multi-source comparison | Extraction, offer normalization and comparison interfaces | Project exploration |
| Economy analysis | Data collection, analysis and backtesting | Personal analytical work |
| Visual perception | Image observation and experimental vision tooling | Experimental |

</details>

<details>
<summary><strong>Earlier web, mobile and software projects</strong></summary>

Earlier work spans web sites, server-side web features, archived commerce experiments, staff-management applications, Android/mobile learning projects and a previous portfolio. These broadened my experience with frameworks outside my main stack, data modelling, payment workflows, content-driven sites and application architecture. These are earlier learning and engineering projects.

</details>

[Technical landscape and technologies](./technical-index.md#technology-inventory) · [Engineering journey](./engineering-method.md#engineering-journey)

## Source notes

Project descriptions and historical results are based on the [public portfolio catalogue](https://github.com/Addey34/my-portfolio-ag-2.0/blob/d85a151c13e6d5d64c7978ce051d0867877d611a/src/content/projects.ts). Newer release-specific evidence is linked within the relevant cases. Educational exhibit sources are separate from product implementations.

---

<a href="../README.md"><img src="../assets/atlas/action-home.svg" width="82" height="32" alt="Back to profile" /></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/atlas/signature-dark.svg" />
  <img src="../assets/atlas/signature-light.svg" alt="Adrian Guichard — personal signature" width="242" />
</picture>
