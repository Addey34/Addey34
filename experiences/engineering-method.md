# Engineering method

<a href="../README.md"><img src="../assets/atlas/action-home.svg" width="82" height="32" alt="Profile" /></a> <a href="./technical-index.md"><img src="../assets/atlas/action-capabilities.svg" width="112" height="32" alt="Capabilities" /></a> <a href="./evidence-map.md"><img src="../assets/atlas/action-work.svg" width="112" height="32" alt="Case studies" /></a> <a href="./public-evidence.md"><img src="../assets/atlas/action-activity.svg" width="86" height="32" alt="Activity" /></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/atlas/chapter-rule-dark.svg" />
  <img src="../assets/atlas/chapter-rule-light.svg" alt="" width="100%" />
</picture>

**ATLAS / 03 — METHOD**

From product intent to controlled delivery.

[Three-phase workflow](#from-design-to-delivery) · [Journey](#engineering-journey) · [Product direction](#product-direction) · [Roles](#ai-assisted-development) · [Principles](#principles) · [Future direction](#future-direction)

## From design to delivery

I organize independent, AI-assisted development as an iterative engineering loop. Each work package has a defined objective, boundaries, acceptance criteria and an explicit handoff so that implementation and review can continue across agents and sessions.

<table width="100%">
  <tr><td valign="top" width="56"><img src="../assets/atlas/domain-web.svg" width="44" height="44" alt="" /></td><td><strong>01 · Direction</strong><br /><br /><strong>1. Discover</strong> — Understand the need, research the problem and compare approaches.<br /><br /><strong>2. Design</strong> — Define the architecture, data contracts, milestones and expected behaviour.<br /><br /><strong>3. Delegate</strong> — Assign scoped implementation work with constraints and expected evidence.</td></tr>
  <tr><td valign="top" width="56"><img src="../assets/atlas/domain-compute.svg" width="44" height="44" alt="" /></td><td><strong>02 · Realization</strong><br /><br /><strong>4. Implement</strong> — Integrate changes while preserving existing behaviour and interfaces.<br /><br /><strong>5. Verify</strong> — Use tests, integration checks, performance budgets and reproducible builds appropriate to the risk.<br /><br /><strong>6. Review</strong> — Inspect the actual result, record limitations and decide whether the work meets acceptance criteria.</td></tr>
  <tr><td valign="top" width="56"><img src="../assets/atlas/domain-quality.svg" width="44" height="44" alt="" /></td><td><strong>03 · Delivery</strong><br /><br /><strong>7. Release</strong> — Separate review from publication, retain explicit approval and prepare a reversible delivery.<br /><br /><strong>8. Observe</strong> — Check the delivered behaviour where the environment permits.<br /><br /><strong>9. Iterate</strong> — Preserve context and reuse useful lessons across projects.</td></tr>
</table>

## Engineering journey

My path into software started with self-directed learning: online courses, tutorials and personal web and mobile projects. By October 2026 I had around three years of self-directed practice, as recorded in my own profile review. Building complete applications gradually broadened my focus from interfaces to APIs, data, architecture and deployment. Working independently taught me to connect technical decisions with the needs of the people using the product.

Today I work across interactive 3D, browser games, visual productivity, local AI, data discovery, automation and business applications. What interests me is how these disciplines connect: an interface becomes more useful when its data, behaviour and underlying systems are designed together.

## Product direction

I start with the problem and the intended user experience, then define the constraints, module boundaries and acceptance criteria. My existing stack is a starting point, not a boundary: I choose an approach for the problem rather than forcing every product into the same framework. Product requirements, user experience, visual direction, maintainability, administration and ongoing support shape those choices.

## AI-assisted development

I use ChatGPT for research, planning and technical supervision, Claude Code and Codex for scoped repository implementation, and local models where relevant. I set priorities, evaluate reports and retain control of decisions affecting the product. This is independent, AI-assisted engineering with explicit human ownership.

I prioritize useful, maintainable outcomes, focused verification and decisions supported by evidence. Parallel work follows independent tasks, resource constraints and explicit integration boundaries. Versioned handoffs preserve context between sessions; exact revisions, regression checks and observed behaviour inform acceptance.

<table width="100%">
  <tr><th align="left">Responsibility</th><th align="left">Role</th></tr>
  <tr><td>Product direction &amp; release</td><td><strong>Me</strong> — priorities, acceptance and final decisions.</td></tr>
  <tr><td>Research &amp; technical supervision</td><td><code>ChatGPT</code></td></tr>
  <tr><td>Scoped implementation</td><td><code>Claude Code</code> <code>Codex</code></td></tr>
  <tr><td>Local tasks when relevant</td><td>Local models</td></tr>
</table>

## Cross-project thinking

A project is also a place to learn patterns that may be useful elsewhere. I look for reusable approaches to data modelling, interaction, verification and automation without treating every architectural decision as universally transferable.

- [Ludora](./evidence-map.md#ludora) — Shared services across isolated games.
- [MagNotes](./evidence-map.md#magnotes) — A common data model across multiple views.
- [SiteGuardian](./evidence-map.md#siteguardian) — State transitions and verified recovery.
- [AIGen](./evidence-map.md#aigen) — Separation of launcher, runtime and model.

Reusable approaches include verification protocols, secret scanning, encoding consistency, pinned runtime dependencies, performance and accessibility checks, data recovery and resource-aware execution. I treat possible transfers as hypotheses until qualified in the receiving project.

## Principles

<table width="100%">
  <tr><td valign="top" width="56"><img src="../assets/atlas/domain-web.svg" width="44" height="44" alt="" /></td><td><strong>Product and experience</strong><br /><br /><strong>Useful products</strong> — Measure a solution against the problem it addresses.<br /><br /><strong>Operational simplicity</strong> — Design understandable workflows and administration so that users can maintain the product without unnecessary support.</td></tr>
  <tr><td valign="top" width="56"><img src="../assets/atlas/domain-spatial.svg" width="44" height="44" alt="" /></td><td><strong>Engineering choices</strong><br /><br /><strong>Technology freedom</strong> — Choose tools according to requirements and constraints.<br /><br /><strong>Explicit boundaries</strong> — Separate responsibilities and preserve meaningful interfaces.</td></tr>
  <tr><td valign="top" width="56"><img src="../assets/atlas/domain-quality.svg" width="44" height="44" alt="" /></td><td><strong>Quality and ownership</strong><br /><br /><strong>Proportional verification</strong> — Adapt tests and review to the consequences of failure.<br /><br /><strong>Human ownership</strong> — Keep release decisions explicit and reversible.</td></tr>
  <tr><td valign="top" width="56"><img src="../assets/atlas/domain-compute.svg" width="44" height="44" alt="" /></td><td><strong>Learning and privacy</strong><br /><br /><strong>Continuous learning</strong> — Carry useful lessons forward without assuming every solution transfers.<br /><br /><strong>Privacy by design</strong> — Minimize data collection, make access boundaries explicit and consider consent and data lifecycle in product design.</td></tr>
</table>

## Future direction

My direction is to build useful products that connect information, interaction and automation, and develop a sustainable independent software practice. I aim to deepen my understanding of backend systems and architecture while improving the value, reliability and operational simplicity of what I deliver. The problems I solve guide my learning and technology choices.

---

<a href="../README.md"><img src="../assets/atlas/action-home.svg" width="82" height="32" alt="Back to profile" /></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/atlas/signature-dark.svg" />
  <img src="../assets/atlas/signature-light.svg" alt="Adrian Guichard — personal signature" width="242" />
</picture>
