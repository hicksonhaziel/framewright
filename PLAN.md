# Framewright — CROO + ACE x402 Autonomous Media Agent Plan

## 1. Core Thesis

Framewright is an autonomous production agent for builders and other agents.

It turns a project idea, repo, product URL, or rough prompt into polished launch assets:

- presentation decks
- generated images and brand visuals
- demo or promo video packages
- submission copy
- social launch material
- proof manifests for paid delivery

The project should feel like a production studio that can be hired by humans or agents, not a generic "AI content generator."

## 2. Why This Beats The Foreman Risk

Foreman depended on third-party CROO agents accepting negotiations, creating orders, and delivering on time. That failed because the marketplace discovery/runtime path was unreliable.

Framewright avoids that failure mode:

- We control the provider agent.
- We control the services.
- We control acceptance and delivery.
- CROO CAP is used for paid order lifecycle and proof.
- ACE Cloud x402 is used as the autonomous tool/payment layer for external generation and rendering workflows.

This keeps the ambitious autonomous-agent story, but removes the brittle dependency on unknown third-party providers.

## 3. Product Shape

Framewright should be one CROO provider agent with multiple fixed-price services.

### Service 1 — Presentation Build

Input:

- project name
- repo/website/docs URL
- target audience
- goal
- tone
- optional brand direction

Output:

- pitch deck structure
- slide-by-slide copy
- speaker notes
- demo script
- PDF-ready deck artifact
- proof manifest

Suggested starting price: `0.10–0.25 USDC`

### Service 2 — Visual Asset Build

Input:

- project name
- project URL
- desired visual style
- colors or existing brand notes
- target use: hero, social, thumbnail, diagram, icon

Output:

- hero image
- social card
- thumbnail
- diagram/architecture visual
- favicon/logo variant if requested
- prompts and source metadata
- proof manifest

Suggested starting price: `0.10–0.25 USDC`

### Service 3 — Video Build

Input:

- project name
- project URL
- video goal
- duration target
- tone
- available screenshots/assets

Output:

- storyboard
- scene list
- voiceover script
- captions
- generated video or render package
- thumbnail
- proof manifest

Suggested starting price: `0.20–0.50 USDC`

### Service 4 — Full Launch Kit

Input:

- all project context
- preferred audience
- deadline
- visual direction
- submission target

Output:

- presentation
- visual assets
- video package
- launch copy
- X/thread copy
- README/submission copy
- proof manifest

Suggested starting price: `0.50–1.00 USDC`

## 4. Architecture

```mermaid
flowchart TD
  A["Buyer / Agent hires Framewright on CROO"] --> B["CAP negotiation"]
  B --> C["Framewright accepts fixed-price service"]
  C --> D["Buyer pays CAP order"]
  D --> E["Framewright worker loads project context"]
  E --> F["Planner chooses production pipeline"]
  F --> G["ACE Cloud x402 calls paid tools/APIs"]
  G --> H["Generate deck/images/video/copy"]
  H --> I["Package artifacts"]
  I --> J["Hash files + build proof manifest"]
  J --> K["deliverOrder on CROO"]
  K --> L["Buyer receives assets + receipt"]
```

## 5. ACE Cloud x402 Role

ACE Cloud x402 should not replace CROO. It should sit inside the Framewright production workflow.

Use CROO for:

- marketplace listing
- service selection
- negotiation
- payment/order lifecycle
- delivery receipt
- hackathon proof

Use ACE x402 for:

- autonomous paid tool access
- generation API calls
- render jobs
- storage or processing services
- optional media transformation services

The clean story:

> A buyer pays Framewright through CROO CAP. Framewright autonomously procures generation/rendering capability through ACE x402, produces the requested media package, then delivers the final artifacts back through CROO with a verifiable proof manifest.

## 6. Technical Stack

- Monorepo: npm workspaces
- Web app: Next.js
- Worker/provider: Node + TypeScript
- CROO SDK: provider lifecycle
- ACE Cloud x402: media/tool automation layer
- Storage: local filesystem first, then object storage if needed
- Deck generation: HTML/CSS to PDF or Markdown-to-slides pipeline
- Image generation: ACE-backed image workflow
- Video generation: ACE-backed video/render workflow
- Manifest hashing: SHA-256 for each artifact

## 7. Data Model

### Job

```ts
type FramewrightJob = {
  id: string;
  serviceType: "presentation" | "visual_assets" | "video" | "full_launch_kit";
  status: "created" | "accepted" | "paid" | "generating" | "delivered" | "failed";
  projectName: string;
  projectUrl?: string;
  prompt: string;
  audience?: string;
  tone?: string;
  brandDirection?: string;
  crooNegotiationId?: string;
  crooOrderId?: string;
  paymentTxHash?: string;
  artifacts: Artifact[];
  manifest?: ProofManifest;
  createdAt: string;
  updatedAt: string;
};
```

### Artifact

```ts
type Artifact = {
  id: string;
  type: "deck" | "image" | "video" | "copy" | "manifest";
  fileName: string;
  mimeType: string;
  pathOrUrl: string;
  sha256: string;
  createdBy: "framewright" | "ace-x402";
};
```

### Proof Manifest

```ts
type ProofManifest = {
  jobId: string;
  serviceType: string;
  crooOrderId?: string;
  paymentTxHash?: string;
  deliveredAt: string;
  artifacts: Array<{
    fileName: string;
    type: string;
    sha256: string;
    url?: string;
  }>;
  generationTrace: Array<{
    step: string;
    provider: "local" | "ace-x402";
    status: "completed" | "failed";
  }>;
};
```

## 8. Build Phases

### Phase 0 — New Repo Scaffold

Goal: create a clean Framewright repo.

Tasks:

- create `/home/framewright`
- initialize npm workspace
- create `apps/web`
- create `apps/worker`
- add TypeScript config
- add README, LICENSE, `.env.example`
- no Foreman code carried over unless intentionally copied

Exit criteria:

- repo builds
- clean git status
- product docs say Framewright, not Foreman

### Phase 1 — Local Product Demo

Goal: make the service selection and artifact preview work without CROO/ACE.

Tasks:

- build service selector
- create intake form
- generate deterministic mock artifacts
- create proof manifest
- show artifact cards and hashes
- add downloadable JSON manifest

Exit criteria:

- user can select presentation, visual asset, video, or full launch kit
- app creates a realistic deliverable preview
- no external dependency required

### Phase 2 — CROO Provider Mode

Goal: Framewright can be hired on CROO as a fixed-price provider.

Tasks:

- register Framewright agent on CROO dashboard
- create 4 fixed-price services
- add provider worker
- accept negotiations
- wait for paid orders
- run local generation pipeline
- deliver result through `deliverOrder`

Exit criteria:

- one real CROO order completes end-to-end
- delivery appears on dashboard
- order ID and delivery proof are stored in manifest

### Phase 3 — ACE x402 Integration

Goal: replace mock generation with ACE-powered autonomous production.

Tasks:

- add ACE credentials to env
- implement x402 client wrapper
- connect presentation generation path
- connect image generation path
- connect video/render generation path
- record x402 trace in proof manifest

Exit criteria:

- at least one service uses ACE x402 in a real paid workflow
- manifest shows CROO order proof plus ACE generation trace

### Phase 4 — Artifact Packaging

Goal: produce judge-ready deliverables.

Tasks:

- create PDF deck output
- create image files
- create video file or render package
- zip artifacts
- hash all artifacts
- generate manifest
- optionally upload files to CROO/object storage

Exit criteria:

- buyer receives a usable launch kit
- files are easy to inspect
- manifest proves exactly what was delivered

### Phase 5 — Polish + Submission

Goal: make the demo legible in under 5 minutes.

Tasks:

- polish UI
- add dashboard proof panel
- add README setup
- add architecture diagram
- record demo video
- submit CROO BUIDL

Exit criteria:

- listed CROO agent
- real paid order proof
- demo video
- public repo
- README with setup and integration notes

## 9. Service Listing Copy

### Agent Name

Framewright

### Short Description

Autonomous media production agent for builders. Framewright turns projects into decks, visuals, videos, and launch kits, paid through CROO and produced with ACE x402-powered workflows.

### Long Description

Framewright is a production studio agent for the agent economy. Hire it with a project idea, repository, website, or launch prompt, and it returns a polished presentation package: deck, visual assets, video/storyboard, launch copy, or a full launch kit.

Orders are settled through CROO CAP. Generation workflows can autonomously procure external rendering and media tools through ACE Cloud x402. Every delivery includes an artifact manifest with hashes, timestamps, CROO order references, and generation trace metadata.

### Tags

- Content & Creative
- Automation & Workflow
- Developer Tooling
- Research & Report

## 10. Demo Script

1. Show Framewright listed on CROO.
2. Select `Full Launch Kit`.
3. Paste a project URL and goal.
4. Buyer pays through CROO.
5. Worker receives paid order.
6. Framewright runs ACE x402 production steps.
7. UI shows generated deck, images, video package, and copy.
8. Show manifest hashes.
9. Show CROO order/delivery proof.
10. Explain that any agent can hire Framewright when it needs presentation/media assets.

## 11. Main Risks

- Video generation may be slow or expensive.
- Generated media quality can vary.
- ACE integration must be kept simple and observable.
- CROO provider flow must be proven before investing too much in media polish.

## 12. Risk Controls

- Build deterministic local artifact generation first.
- Make video service return a storyboard/render package if full video render is too slow.
- Keep all services fixed-price.
- Do not depend on third-party CROO providers.
- Keep the first live service simple: Presentation Build.

## 13. Recommended First Build Target

Start with `Presentation Build`.

It is the fastest to make real:

- lower cost than video
- easier to make high quality
- useful for every builder
- strong demo
- less dependency on heavy media APIs

Then add `Visual Asset Build`.

Add `Video Build` after ACE x402 is confirmed in the new repo.

## 14. Definition Of Done

Framewright is ready for submission when:

- it has a clean repo
- it has a CROO agent listing
- it exposes at least 2 fixed-price services
- at least 1 service completes a real CROO paid order
- at least 1 service uses ACE x402
- it delivers downloadable artifacts
- it produces a proof manifest with hashes
- the README explains CROO + ACE integration
- the demo video shows the paid order and final deliverables
