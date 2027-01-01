## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

For an existing city, make and verify a backup, close Townlight, run the signed Windows 1.13.0.3 MSI, then reopen Townlight under the same Windows account and existing profile. Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data. See the [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

## Windows 1.9.2.1 historical shared Windows release

The Windows 1.9.2.1 Suite release let named staff use Meetings from a Windows workstation through the city host, prepare and correct council packet revisions, and submit only separately approved revisions for portal delivery. This is a Suite integration, not a standalone Meetings release.

[Release and downloads](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.9.2.1) · [Acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.2.1/ACCEPTANCE-Windows-1.9.2.1.md).

Acceptance used synthetic data and a test portal on the physical Windows host with a clean Windows Sandbox guest on the same PC. It does not establish recovery under another Windows account, on a production portal or in city network operation, new hardware or broadcast acceptance, or PDF/UA and full assistive-technology review. Direct upgrades to Windows 1.9.2.1 were outside that test.

In Meetings, select the saved meeting and use **Packet order** to arrange the agenda. Save the packet before choosing **Deliver saved packet files** for local staff delivery. Select **Open Station** to record the meeting. [Windows staff workflows](https://townlight.github.io/manuals/windows-staff-workflows.html).

Townlight for Windows 1.13.0.3 (signed public beta)

Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

- <a href="https://townlight.github.io/manuals/meetings.html#townlight-meetings-manual" id="toc-townlight-meetings-manual">Townlight Meetings Manual</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#contents" id="toc-contents">Contents</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#using-this-manual" id="toc-using-this-manual">Using this manual</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#beta-identity" id="toc-beta-identity">Beta identity</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#first-run" id="toc-first-run">First run</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#daily-workflow" id="toc-daily-workflow">Daily workflow</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#connected-workflows" id="toc-connected-workflows">Connected workflows</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#architecture" id="toc-architecture">Architecture</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#transcript-corrections-and-action-items" id="toc-transcript-corrections-and-action-items">Transcript corrections and action items</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#technical-specifications" id="toc-technical-specifications">Technical specifications</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#configuration-and-administration" id="toc-configuration-and-administration">Configuration and administration</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#api-and-integration-examples" id="toc-api-and-integration-examples">API and integration examples</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#mcp-and-automation-boundary" id="toc-mcp-and-automation-boundary">MCP and automation boundary</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#security-and-permissions" id="toc-security-and-permissions">Security and permissions</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#backup-recovery-and-maintenance" id="toc-backup-recovery-and-maintenance">Backup recovery and maintenance</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#troubleshooting" id="toc-troubleshooting">Troubleshooting</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#verified-workflows-and-limits" id="toc-verified-workflows-and-limits">Verified workflows and limits</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#terms-of-service-and-license" id="toc-terms-of-service-and-license">Terms of service and license</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#glossary" id="toc-glossary">Glossary</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#alphabetical-subject-index" id="toc-alphabetical-subject-index">Alphabetical subject index</a>
  - <a href="https://townlight.github.io/manuals/meetings.html#source-and-document-control" id="toc-source-and-document-control">Source and document control</a>

# Townlight Meetings Manual

## Earlier release: shared meeting imports · Windows 1.8.1.1

Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

[All 31 sources, formats and handoffs](https://townlight.github.io/manuals/meeting-imports.html) · [Installed acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.8.1.1/ACCEPTANCE-Windows-1.8.1.1.md).

The release acceptance summary and corresponding-source archive identify the exact packaged component sources, artifact hashes and installed evidence for Windows 1.13.0.3.


**Townlight Beta 1** · Windows 1.13.0.3 documentation

## Contents

- [Using this manual](https://townlight.github.io/manuals/meetings.html#using-this-manual)
- [Beta identity](https://townlight.github.io/manuals/meetings.html#beta-identity)
- [First run](https://townlight.github.io/manuals/meetings.html#first-run)
- [Daily workflow](https://townlight.github.io/manuals/meetings.html#daily-workflow)
- [Connected workflows](https://townlight.github.io/manuals/meetings.html#connected-workflows)
- [Architecture](https://townlight.github.io/manuals/meetings.html#architecture)
- [Transcript corrections and action items](https://townlight.github.io/manuals/meetings.html#transcript-corrections-and-action-items)
- [Technical specifications](https://townlight.github.io/manuals/meetings.html#technical-specifications)
- [Configuration and administration](https://townlight.github.io/manuals/meetings.html#configuration-and-administration)
- [API and integration examples](https://townlight.github.io/manuals/meetings.html#api-and-integration-examples)
- [MCP and automation boundary](https://townlight.github.io/manuals/meetings.html#mcp-and-automation-boundary)
- [Security and permissions](https://townlight.github.io/manuals/meetings.html#security-and-permissions)
- [Backup recovery and maintenance](https://townlight.github.io/manuals/meetings.html#backup-recovery-and-maintenance)
- [Troubleshooting](https://townlight.github.io/manuals/meetings.html#troubleshooting)
- [Verified workflows and limits](https://townlight.github.io/manuals/meetings.html#verified-workflows-and-limits)
- [Terms of service and license](https://townlight.github.io/manuals/meetings.html#terms-of-service-and-license)
- [Glossary](https://townlight.github.io/manuals/meetings.html#glossary)
- [Alphabetical subject index](https://townlight.github.io/manuals/meetings.html#alphabetical-subject-index)
- [Source and document control](https://townlight.github.io/manuals/meetings.html#source-and-document-control)

## Using this manual

Townlight Meetings helps clerks, meeting coordinators and authorized reviewers. Meetings supports clerk preparation and the retained proceedings of a meeting: agenda items, packets, motions, votes, supplied transcript material, minutes decisions and archives. It supplies canonical meeting and agenda context to Station.

Staff should begin with First run and Daily workflow. Administrators should also read Architecture, Technical specifications, Configuration, Security and Recovery. Developers should use the exact API/data dictionary and examples. The table of contents and alphabetical subject index link to the relevant sections in the HTML edition; the PDF preserves headings and searchable text. An editable Word edition is included with the same documentation companion.

## Beta identity

| Identity | Value |
|----|----|
| Public documentation identity | Townlight Beta 1 |
| Windows MSI version | 1.13.0.3 |
| Product component | townlight-meetings 1.0.9 |
| Current standalone release | townlight-meetings 1.0.9 (Linux server install) |
| Principal import package | townlight_meetings |
| Native desktop source version | 1.13.0-3 |
| Published MSI and acceptance | [Windows acceptance summary](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md) |
| Corresponding-source SHA256 | [Corresponding source archive and checksums](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) |
| Current owned software license | Code: Apache-2.0; documents: CC BY 4.0 |
| Supported acceptance profile | Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data. |

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

## Agent-Ready discovery and operator controls

Townlight Meetings implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md). The signed Windows 1.13.0.3 MSI (Townlight Meetings 1.0.9 with Townlight Core 1.3.0.dev4) is Level 1: `install-manifest.json` describes the verified download, checksums, silent install, headless bootstrap, and `/health`. Unreleased `main` (Townlight Meetings 1.0.9 with Townlight Core 1.3.0.dev6) adds Level 2 discovery and Level 3 operator-controlled delegated access. See [docs/AGENT-API.md](docs/AGENT-API.md) for the full endpoint, policy, MCP, and human-only gate reference.

### For non-technical staff

Nothing changes in the clerk workflow. Public read-only pages — the public portal, public meeting calendar, public meeting details, agenda/packet/minutes text downloads, and public archive search — are readable by automated assistants by default, while AI training crawlers are off. Residents post comments without a staff login, and delegated agent tokens cannot post or review comments. Every staff action (creating meetings, editing agendas or packets, recording motions and votes, adopting minutes, publishing records, and administering agent access) requires an authenticated human operator session; a delegated agent token can never perform them. An operator can turn public agent access off; because those public pages are shared with residents, turning it off also returns a refusal to human browsers on the public portal (`/public`), public read pages, and staff archive search until it is turned back on. In the bundled Docker stack, the web port (8081) serves `/public` as the React page, but proxies `/public/meetings`, `/public/meetings/*`, and `/public/archive/search` to the API, so those data routes return 403 when off; on the API port (8776), `/public` itself also returns 403. The resident comment API (`POST/GET /public/meetings/{record_id}/comments`) and staff workflows that do not call those shared public read routes keep working. The staff screen's public records list also calls a blocked public route.

### For technical teams

- **Discovery (unreleased `main`):** `GET /robots.txt` (with `Content-Signal` reflecting live policy), `GET /llms.txt`, and `GET /api/v1/public/openapi.json` (public GET routes only, security schemes stripped).
- **Public policy switch and rate limit:** `TOWNLIGHT_MEETINGS_PUBLIC_AGENTS_ENABLED` (default on), `TOWNLIGHT_MEETINGS_AI_TRAINING_ALLOWED` (default off), `TOWNLIGHT_MEETINGS_DELEGATED_AGENTS_ENABLED` (default off), and `TOWNLIGHT_MEETINGS_AGENT_RATE_LIMIT_PER_MINUTE` (default 60). Invalid values fail closed.
- **Operator controls:** authenticated staff API routes at `/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, and `/api/v1/agent/audit`, secured by the existing staff session (bearer, trusted-header, OIDC with CSRF check, or local open mode). In authenticated staff modes, only staff with the `clerk_admin` role can change policy or manage tokens. A dedicated Agent Access UI panel or CLI command is pending; the API routes are the complete control surface today.
- **Delegated agents:** scoped `tl_agent_...` Bearer tokens (hashed at rest, revocable) call `POST /api/v1/agent/mcp` (JSON-RPC 2.0) with the `meetings_health` and `meetings_public_calendar` tools. Every authenticated tool call is recorded in the bounded persisted audit log; `ping` calls are counted in memory only.

### Architecture

```mermaid
flowchart LR
  Human["Human staff session"] -->|"Bearer / trusted header / OIDC / open mode"| Operator["Operator API /api/v1/agent/*"]
  Operator -->|"policy + tokens + audit"| Store["AgentAccessStore sidecar"]
  Agent["Delegated agent (tl_agent_...)"] -->|"POST /api/v1/agent/mcp"| MCP["MCP JSON-RPC endpoint"]
  MCP --> Store
  MCP --> Tools["meetings_health, meetings_public_calendar"]
  Public["Public reader / live agent"] -->|"policy + rate limit"| Discovery["robots.txt, llms.txt, public OpenAPI"]
  Public --> PublicRoutes["/public, /public/meetings, document .txt, /public/archive/search"]
  Agent -.->|"403 human-only gate"| Blocked["Staff routes, resident comments, agent admin"]
  PublicRoutes --> Archive["PublicArchiveStore"]
```

## First run

### Fresh installation

For a new city, install the signed Townlight Windows 1.13.0.3 MSI and complete first-run under the intended named Windows account with an empty database and a new profile. Current release acceptance: [Acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

1.  Download the signed MSI, matching source companion and checksums from the [public Windows release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).
2.  Verify the MSI hash and Authenticode publisher before installation. See the [Windows acceptance summary](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md) for the tested setup.
3.  Launch Townlight under the intended Windows account and choose storage folders. On the setup screen, choose the profile labeled **Townlight Inspections candidate** (it installs all 23 modules): Core, Records, Meetings, Code, Access, Notice, Zoning, Planning, Permitting, Inspections, Boards & Commissions, Contracts, Procurement, Data, Budget, Grants, 311, Communications, Parks, Utilities, Library, Elections and Safety.
4.  Enter the city profile, time zone and contacts. Create the first named local administrator, sign in and choose protected backup storage. **Continue without local AI** is valid for the deterministic workflows.
5.  Select **Run Health Check**, then choose **Finish setup**; in System Health, if **Prepare Records** appears, choose it and follow its prompts, otherwise skip it.
6.  Create named staff through Settings. Import authorized sources using each product’s source library. All examples in this package are synthetic; they are not municipal authority.
7.  Set up Station during first run with the profile labeled Townlight Inspections candidate or with Meetings and Records selected. On an existing installation, open Settings → Modules → Townlight Station → Set up meeting recording. Configure vision explicitly only if automatic photo drafting is selected.

On a Linux server, clone the repository and run `./install.sh` from its root instead; see [docs/install-linux.md](docs/install-linux.md).

## Daily workflow

<span id="workflow-1"></span>

### 1. Create the meeting

Enter its title, date/time including the intended time zone, location and meeting type. Save and reopen it before adding downstream evidence.

<span id="workflow-2"></span>

### 2. Prepare the agenda and packet

Create agenda items, assign them to the actual meeting and record review. Assemble a packet from the selected items and source documents. Check the saved assembly’s packet identifier before using it for an archive or delivery.

<span id="workflow-3"></span>

### 3. Record notice work

Use the existing notice checklist, template and posting-proof controls where applicable. A calculated checklist is evidence for clerk review; staff verify the jurisdiction’s notice requirements and actual posting.

<span id="workflow-4"></span>

### 4. Record proceedings

Capture the actual motion, seconder and votes. Record corrections as corrections, preserving the earlier event. Retain supplied transcript text with its source label.

<span id="workflow-5"></span>

### 5. Review minutes

Draft from identified source material. Check the citations and wording. Record the explicit minutes decision; a draft or a motion is not adopted minutes.

<span id="workflow-6"></span>

### 6. Record legislation evidence

When an ordinance or resolution is adopted, record the actual Code connection decision. Code staff separately perform codification; meeting adoption does not silently rewrite the code.

<span id="workflow-7"></span>

### 7. Archive and hand off

Choose the appropriate visibility and saved packet/minutes. Inspect the resulting proceedings and permitted archive. Use Station’s operator for capture and Records for a separate response/release.

### Working safely

Use your own named account and save before leaving a screen. A saved draft is durable; unsaved form text may not be. If a write has an unknown result, reopen its record before repeating it.

Read source jurisdiction, dates, citation, version and visibility. A copied source hash identifies exact bytes, not their legal applicability. If a source changes or permission is removed, resolve the source problem rather than substituting stale cached content.

Keep originals and derivatives separate. Review the intended audience before export. A public summary excludes private fields only through the applicable copy contract and your review. A renamed private packet is still private content.

Drafting, review, approval, attachment, export, fulfillment and publication are separate operations. A Townlight workpaper does not itself adopt law, issue a permit, impose a fine or release a records response. The responsible staff member records the applicable decision.

## Connected workflows

Provides evidence to Records, Code, Zoning and Planning, and meeting identity to Station. Code adoption and codification remain separate. Supporting Notice and Access do not replace clerk review.

### Windows 1.9.2.1 shared staff release

The signed Windows 1.9.2.1 release lets named clerk staff use Meetings from a Windows workstation connected to the city host. Workstation packet files are copied to and verified by that host. A corrected packet is a new reviewed revision; publication requires separate approval of the exact revision. This shared-host workflow is included in the public Windows 1.9.2.1 release and remains a Suite integration, not a standalone Meetings release. Read the [Windows 1.9.2.1 staff workflow guide](https://townlight.github.io/manuals/windows-staff-workflows.html) and [shared staff guide at the signed source commit](https://github.com/townlight/townlight/blob/1bc45be5a14aa969e53b87b1cef1f278dadc79a4/docs/installer/windows-shared-staff.md). Acceptance used a clean Windows Sandbox guest on the same physical host.

| Direction | Material |
|----|----|
| Input | A meeting schedule, staff agenda material, source documents, recorded clerk decisions and supplied transcript text. |
| Output | Versioned meeting evidence, packets, proceedings, reviewed minutes and permitted archive documents. Station receives the selected meeting and agenda snapshot. |

### Product boundary

Supplied transcript handling is not automatic audio transcription. Station adds capture; it does not imply a Meetings livestream hosting service. Vendor sync code and adapters are not proof that every vendor is configured or live.

## Architecture

<figure>
<img src="https://townlight.github.io/assets/meetings-architecture.svg" alt="Townlight Meetings architecture and evidence flow" />
<figcaption aria-hidden="true">Townlight Meetings architecture and evidence flow</figcaption>
</figure>

The drawing shows the principal staff/evidence path. Native commands carry trusted identity to Python business services; PostgreSQL and retained original files hold durable state. A downstream copy does not silently transfer decision authority. Station has its own configured authority/media boundary, database and mutable files. The connected-workflow text supplies the drawing’s reading order and accessibility alternative.

## Transcript corrections and action items

### Preserve supplied transcript history

1.  Save the actual meeting first. Retain the supplied text’s source label and confirm that the material belongs to that meeting. Supplied text is not automatic audio transcription.
2.  Use the transcript capture operation. The installed route is `POST /desktop/v1/meetings/meetings/{meeting_id}/transcripts`. It requires `source_label` and `transcript_text`; the server attributes the signed-in actor.
3.  Read the meeting’s proceedings and retain the returned transcript `id`. If text needs correction, submit a **new capture** for the same meeting with `correction_of_id` set to that original ID. Do not replace the original row or silently edit its audit history.
4.  Read proceedings again and confirm both entries, their source labels, actor/time and correction link. A correction referencing an entry from another meeting is refused. Reconcile the corrected text before using it in reviewed minutes.

For an already saved synthetic meeting, an initial request body is:

``` json
{"source_label":"Synthetic clerk text v1","transcript_text":"The synthetic meeting opened at 18:00."}
```

A subsequent correction body is:

``` json
{"source_label":"Synthetic clerk correction v2","transcript_text":"The synthetic meeting opened at 18:05.","correction_of_id":"11111111-1111-4111-8111-111111111111"}
```

Replace the example UUID with the ID returned by the first capture. An HTTP client must use the existing authenticated native proof as described in the technical reference. Readback uses `GET /desktop/v1/meetings/meetings/{meeting_id}/proceedings`; its `transcripts` collection preserves the append-only entries. Correcting a transcript does not automatically revise adopted minutes or publish the material.

### Retain action items with the proceedings

Use `POST /desktop/v1/meetings/meetings/{meeting_id}/action-items` with a description, optional assignee and optional saved source motion ID. For example:

``` json
{"description":"Prepare the synthetic follow-up report","assigned_to":"Synthetic staff","source_motion_id":null}
```

If linking a motion, obtain its actual saved identity and keep the item in its meeting context. Inspect the returned identity and the `action_items` collection in proceedings. This captures a retained action item; it does not send an email, enforce a task deadline or turn a note into adopted legislation. Where a native screen does not expose this field, technical staff use the existing authenticated API rather than an invented button.

Source contracts: the Meetings transcripts and motion/vote components and the shared runtime meetings bridge. The exact motion repository and all mounted route models are retained in the source inventory/API companion.

## Technical specifications

### Runtime and storage

The 1.9.1.1 physical Station camera and microphone test applies only to that historical release. Current Windows 1.13.0.3 acceptance is documented in the release summary. Its native shell uses **Rust 2021, Tauri 2 and Microsoft WebView2**; browser assets are JavaScript built with **Vite 8.4.2**. This describes the native desktop frontend; Station has a separate React operator, specified below or in its product manual. Canonical business workflows use bundled **CPython 3.13.5, FastAPI, Pydantic, SQLAlchemy and Alembic**, with **PostgreSQL 17 / PostGIS** and managed original files. Bundled dependency versions are recorded with the release evidence. Package minimum Python requirements can differ from the bundled executable; the metadata reference preserves both. No stack rewrite is implied by the beta label.

The native transport is fixed to loopback `127.0.0.1:15480`; PostgreSQL uses the configured local runtime port (default `15432`). Optional local model service defaults to `127.0.0.1:15434`. Those are deployment defaults, not internet endpoints. The runtime has health, module and readiness endpoints; readiness is stronger than process existence. The task queue is the existing local Core task infrastructure, not an assertion that a separate Redis service is required for this desktop composition.

The default native profile is `%LOCALAPPDATA%\CivicSuite`; the historical directory name remains part of compatibility. Do not rename it to Townlight. A configured `TOWNLIGHT_PROFILE_ROOT` must be absolute. Local configuration and secrets live under that profile; protected managed files and database state must be backed up coherently. Source/runtime identity is distinct from a product’s display label.

### Data and consistency

Meetings and stages; agenda items and assignments; packet snapshots and deliveries; notices and posting proof; motions and corrections; votes; transcript records; minutes drafts and decisions; archives.

Versioned saves use expected prior revision identifiers where defined. Reopen and reconcile on conflict. Exact exports and handoffs use source IDs, current visibility, revision and SHA256. Review belongs to the saved revision and does not transfer silently to edited text. Database changes use the owning product’s migrations; a request or readiness check is not an authorization to mutate schema.

### Capacity and platform statements

This beta has synthetic single-profile workflow evidence. It does not have a published benchmark for concurrent staff capacity, minimum RAM/CPU, large-source limits or a field SLA. Do not turn a developer machine’s specification into a supported minimum. The release download lists the exact MSI size; allow additional disk for extracted runtime, database, originals, exports, media and backups. Select equipment/storage after sizing those actual workloads.

The exact [runtime payload lock](https://townlight.github.io/reference/runtime-payload-lock.json) records pinned files, sizes and hashes. The [component metadata](https://townlight.github.io/reference/component-metadata.json) records shipped dependency declarations. These references are more precise than a manually copied dependency list. Third-party and historical license notices must accompany their matching payloads.

## Configuration and administration

### Native deployment configuration

Use Setup, Settings and System Health for supported staff operation. Administrators provision folders, backup storage, named accounts and the city profile. Select the profile labeled **Townlight Inspections candidate** (it installs all 23 modules) for the bounded desktop composition, including Access and Notice. Station remains a separate service boundary. Do not use a standalone product’s demo server as a substitute for the installed workspace.

Technical deployments use `TOWNLIGHT_PRODUCT_PROFILE`, `TOWNLIGHT_PROFILE_ROOT`, `DATABASE_URL`, `TOWNLIGHT_RUNTIME_PORT`, `PORTAL_MODE` and the runtime-managed secret files. Treat database URLs and native session proofs as secrets. The installed native domain runtime explicitly refuses non-loopback binding. `PORTAL_MODE=private` is the accepted posture; changing it does not by itself commission an internet portal, authentication provider or reverse proxy.

The isolated documentation exporter sets a fictional profile and unusable synthetic database origin only to read schemas; those values are not deployment configuration. Keep deployment values in the intended process/account scope. An already-running process does not automatically inherit later environment edits.

## API and integration examples

### Native command example

The following JavaScript belongs in the existing trusted Townlight frontend/development environment with `invoke` imported from `@tauri-apps/api/core`. It is not a command for an arbitrary web page or an instruction for nontechnical staff. IDs must come from records created in an isolated synthetic exercise.

``` javascript
import { invoke } from '@tauri-apps/api/core';
const result = await invoke('meetings_domain_request', {request: {operation: 'get-proceedings', id: meetingId}});
console.log(result);
```

### Trusted local HTTP example

An administrator/developer can inspect an already-configured isolated runtime from a trusted local process. This PowerShell example reads the signed-in synthetic profile’s existing proof into memory; it does not create a user, seed a session, reveal the proof in output or bypass a permission check. Do not use real city data in development examples. A read response does not prove approval or publication.

``` powershell
$profilePath = Join-Path $env:LOCALAPPDATA 'CivicSuite'
$sessionPath = Join-Path $profilePath 'config\local-session.json'
$session = Get-Content -LiteralPath $sessionPath -Raw | ConvertFrom-Json
$headers = @{ 'X-Townlight-Session' = $session.session_hash }
Invoke-RestMethod -Uri 'http://127.0.0.1:15480/desktop/v1/meetings/station/catalog' -Headers $headers
Remove-Variable session, headers
```

### A synthetic write with subsequent readback

This example demonstrates the existing Meetings HTTP contract in an isolated exercise. It is intentionally fictional. It does not start a service. Its authentication setup is included so it can be run independently under the signed-in synthetic account. If a write times out, inspect current records before repeating it.

``` powershell
$profilePath = Join-Path $env:LOCALAPPDATA 'CivicSuite'
$sessionPath = Join-Path $profilePath 'config/local-session.json'
$session = Get-Content -LiteralPath $sessionPath -Raw | ConvertFrom-Json
$headers = @{ 'X-Townlight-Session' = $session.session_hash }
$body = @{
  title = 'Synthetic documentation exercise'
  scheduled_start = '2026-11-05T18:00:00-07:00'
  location = 'Synthetic room'
  meeting_type = 'regular'
} | ConvertTo-Json
$meeting = Invoke-RestMethod -Method Post `
  -Uri 'http://127.0.0.1:15480/desktop/v1/meetings/meetings' `
  -Headers $headers -ContentType 'application/json' -Body $body
Invoke-RestMethod `
  -Uri ('http://127.0.0.1:15480/desktop/v1/meetings/meetings/' + $meeting.id) `
  -Headers $headers
Remove-Variable session, headers
```

This write requires Meetings to be enabled and the signed-in staff role to permit it. It is a cross-suite integration example; for this product’s request models, use the complete technical reference below.

### Complete technical contract

Read the [Meetings API reference](https://townlight.github.io/api/meetings.html) for every documented operation, request field, constraint, response declaration and source supplement. Download the [OpenAPI JSON](https://townlight.github.io/api/meetings-openapi.json) for tools. For Station this is the suite-side schema only; its separate service contract is documented in the API supplement. The [reference directory](https://townlight.github.io/reference/index.html) includes configuration/source inventories, dependency declarations, native command contracts, MCP signatures and candidate evidence.

## MCP and automation boundary

No direct product MCP server is exposed by the accepted Townlight desktop or Station boundary. Do not configure an invented `townlight mcp` command or assume an AI client has staff permissions. The integration surfaces for this beta are native IPC, the documented HTTP APIs, source bundle imports, exact exports and the existing Station CLI.

The bundled transcription code includes a **optional transcription adapter** as a separate source capability. It offers job-based `transcribe_media`, `get_transcript`, `list_jobs`, `get_job_status` and `export_transcript`, and additional tools declared in that adapter. It uses stdio first and optional Streamable HTTP, with the MCP SDK as an optional extra. It is not automatically launched, authenticated as Townlight staff or accepted as a Townlight product MCP deployment. This documentation does not add such a service.

For a transcription client already provisioned separately, an illustrative tool call is:

``` json
{"name":"get_job_status","arguments":{"job_id":"synthetic-existing-job-id"}}
```

Use a job ID returned by that transcription service. This example does not create a Townlight record or bypass its review/Records handoff. The exact optional adapter tool signatures are supplied in the [MCP source reference](https://townlight.github.io/reference/mcp.html). This optional transcription adapter does not turn Station meeting capture into live speech recognition.

## Security and permissions

Use your own named account and save before leaving a screen. A saved draft is durable; unsaved form text may not be. If a write has an unknown result, reopen its record before repeating it.

Read source jurisdiction, dates, citation, version and visibility. A copied source hash identifies exact bytes, not their legal applicability. If a source changes or permission is removed, resolve the source problem rather than substituting stale cached content.

Keep originals and derivatives separate. Review the intended audience before export. A public summary excludes private fields only through the applicable copy contract and your review. A renamed private packet is still private content.

Drafting, review, approval, attachment, export, fulfillment and publication are separate operations. A Townlight workpaper does not itself adopt law, issue a permit, impose a fine or release a records response. The responsible staff member records the applicable decision.

The native session is validated and mapped to a persisted SQL identity. An editable actor/reviewer label is not authentication. Product/module permissions and source visibility apply at the server boundary. Revoked/unavailable authority fails closed for new Station operations; a previous permission result is not a perpetual authorization.

Use protected local folders, account permissions and credential storage. Never include the native session file, database passwords, provider keys or unredacted support bundles in a public issue or generated public documentation. A local public view is not automatically a secured internet deployment. Keep network exposure and real equipment acceptance specific to the chosen beta site.

## Backup recovery and maintenance

Save work and use Core’s canonical **Backup Now** before maintenance. That operation stops writers. Preserve the coherent profile/database/document backup and its receipt, then use **Start** to resume. A source export is not a full backup.

Use **Restore Latest Backup** through the supported controls. If the result says **Restore needs service start**, use **Start**, then **Check**, and reopen a known record. Do not repeat restore merely because services need to start. The [Windows 1.6.0.1 Beta 1 fresh-install acceptance](https://github.com/townlight/townlight/releases/tag/townlight-beta-1) verified that a fulfilled request survived restore and a post-backup marker did not.

Keep Station’s dedicated database and media evidence together in its own backup. Core’s native-profile backup must not be assumed to include an external Station data directory. Stop writers during a coordinated backup. Preserve failed media attempts and logs.

On failure, record the time, selected composition, component/installer versions and exact message. Check System Health for stopped, starting, ready or failed dependencies. Use the existing Retry control after readiness; do not create duplicate business records to refresh a stale view. Share only a redacted diagnostic bundle. Preserve secrets, original evidence, recovery material and unrelated installations.

## Troubleshooting

| Symptom | Likely meaning | Next action |
|----|----|----|
| Workspace absent | Wrong product composition or unavailable canonical runtime. | Check selected composition; activate through Prepare Records; wait for readiness. |
| Cannot sign in / 401 | Missing or expired named account session. | Sign in normally; reopen a Station launch ticket if applicable. |
| Permission denied / 403 | Account, module, source or browser-origin permission. | Ask the authorized administrator to inspect the intended permission; do not invent role headers. |
| Save conflict / 409 | The saved revision, expected source hash or lifecycle changed. | Keep edits, reopen current state and reconcile deliberately. |
| Invalid input / 422 | Required field, format, geometry, source envelope or state is invalid. | Read the field detail and correct the input/source; preserve originals. |
| Service unavailable / 503 | Database, schema, connected source or configuration unavailable. | Inspect System Health and the named dependency. Preserve work; retry only after readiness. |
| Export refused | Missing exact review, approval, audience or source authorization. | Read the refusal and complete the owning product’s explicit decision. |
| Restore needs service start | The snapshot was restored but services have not resumed. | Use Start, then Check and verify a saved record; do not blindly repeat restore. |

## Verified workflows and limits

### Earlier release: Windows 1.6.0.1 Beta 1

The table lists selected synthetic workflows recorded in the original [Windows 1.6.0.1 Beta 1](https://github.com/townlight/townlight/releases/tag/townlight-beta-1) Sandbox run. Station’s later delivery had [separate Windows 1.6.0.1 acceptance](https://github.com/townlight/townlight/releases/tag/townlight-beta-1-station-delivery). The [Windows 1.8.0.1 acceptance summary](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.8.0.1/ACCEPTANCE-Windows-1.8.0.1.md) recorded the workflows and upgrade path exercised on the previous 1.8.0.1 MSI.

| Product | Recorded result | Precisely exercised |
|----|----|----|
| Meetings | PASS | Meeting/agenda, packet assembly, motion/vote, supplied transcript, reviewed/adopted minutes, restricted local archive and proceedings readback; Code decision integration. |

The workflow results above are historical Windows Sandbox evidence for their original MSI. Windows 1.8.1.1 had separate signed-MSI evidence for fresh setup, shared imports and documented handoffs. The three staff workspaces and upgrade from 1.7.2.1 were exercised on 1.8.0.1. [Current acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Acceptance covered the stated synthetic Windows workflows. City deployment, equipment commissioning, and upgrades from versions older than 1.7.2.1 required separate validation.

## Terms of service and license

### Scope and status

These terms describe the Townlight Beta 1 software and this documentation package. This public Windows beta is for evaluation. No uptime commitment, support response time, indemnity, data-processing agreement or paid service is created by these documents. A separate signed agreement, if any, governs services it actually provides.

### Software license and rights

Current Townlight-owned distributions identified in this release use **Apache-2.0** for code and **CC BY 4.0** for documents. The full license is supplied with this documentation and with the source companion. The license governs rights to run, copy, modify and convey the covered software; these operational terms do not add restrictions to those rights. Historical grants and dependency licenses retain their own terms. CivicCast remains a separate product and is not relicensed by this documentation work.

When conveying covered software, retain applicable notices and provide the corresponding source and installation/build information required by the license. When you distribute the software, follow the notice and attribution requirements in section 4 of the Apache License 2.0: retain the license, copyright and NOTICE notices, and state significant changes. The companion archive identifies the source for this release; a link to a different public branch is not a substitute for the matching source. Read the supplied license for the complete conditions. See the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).

### Data ownership and access

Importing a document does not transfer its ownership or grant permission to publish it. The operating organization controls its accounts, access decisions, lawful source use, retention and review/release policy. Keep resident information, credentials, private notes and restricted evidence in their authorized locations. Documentation examples contain fictional data. No real city account, credential or record is required to exercise these examples in an isolated test environment.

### Local operation and external processors

The accepted beta workflow is local and uses named staff accounts. Station has separate storage and credentials. Configure backup destinations and optional model/network providers deliberately. A configured external provider may receive submitted prompts, images or audio according to that configuration and provider’s terms; this documentation does not promise that every optional configuration is offline. An email outbox or local public view does not establish external delivery or an internet deployment. This static documentation site has no analytics, account collection or remote font dependency.

### Staff decisions and source applicability

Staff verify the jurisdiction, source currency, permissions, citations and proposed audience. Model output and generated guidance require review. No draft is automatically an official legal interpretation, zoning determination, permit approval, fee assessment, enforcement notice or records-release decision. Official permit fee authority remains with the adopted source and responsible organization; imported amounts do not become a new authoritative calculation.

### Beta operation and recovery

For an existing city, make and verify a backup, close Townlight, run the signed Windows 1.13.0.3 MSI, then reopen Townlight under the same Windows account and existing profile. Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data. See the [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

### Warranty and liability

The covered software’s warranty and liability conditions are those in sections 7 and 8 of the supplied Apache License 2.0 and any applicable separate written undertaking. This documentation creates no additional warranty or limitation beyond those terms. Third-party software is subject to its retained license notices. Nothing here removes rights that applicable law makes nonwaivable.

### Support and incident reporting

Use the project’s existing SUPPORT and SECURITY guidance for its matching repository. Report reproducible behavior with the version, operation and redacted logs. Do not put credentials, resident records or unredacted evidence in a public issue. Coordinate sensitive reports through the channel designated in SECURITY. No new support address or service commitment is invented here.

### Ending a beta exercise and document changes

When an organization ends testing, it controls retention/export and removes access according to its policy. Uninstall may retain data; back up and inspect the selected removal options. Ending an exercise does not revoke rights already granted by the license. Later software/documentation versions must identify their changed release and scope; historical receipts retain their original identities. These terms do not claim that a city has accepted a contract merely by reading a manual.

## Glossary

| Term | Meaning |
|----|----|
| Approval | An explicit authorized decision on the saved text/artifact. It is separate from saving or attachment. |
| Canonical record | The owning product’s retained identity and saved version, rather than an editable copied label. |
| Composition | The selected set of desktop modules; the profile labeled Townlight Inspections candidate (it installs all 23 modules) is the profile Windows 1.13.0.3 installs. |
| Corresponding source | The source/build material matching the delivered covered program, subject to its license. |
| Derivative / Records copy | A separately prepared document with its own intended audience and hash. |
| Hash / SHA256 | A fingerprint of exact bytes. It detects change; it does not establish legal authority. |
| Idempotency | Repeating the same identified request has the same intended effect; changing its payload can be refused. |
| IPC | The native desktop command boundary between its browser interface and Rust host. |
| MCP | Model Context Protocol; no direct Townlight product server is enabled by this beta. |
| Original | Retained source bytes. A reviewed derivative does not replace them. |
| Provenance | Source, version, date, actor and relationship information retained with evidence. |
| Revision | An immutable saved version. Later edits do not inherit an earlier review automatically. |
| Snapshot | A fixed audience-specific copy tied to a source/reviewed revision. |
| Station | Townlight’s separate media boundary using a pinned CivicCast-derived engine; standalone CivicCast remains separate. |

## Alphabetical subject index

- **Accounts and authentication** — [Security and permissions](https://townlight.github.io/manuals/meetings.html#security-and-permissions).
- **License and source** — [Terms of service and license](https://townlight.github.io/manuals/meetings.html#terms-of-service-and-license).
- **API contracts** — [API and integration examples](https://townlight.github.io/manuals/meetings.html#api-and-integration-examples).
- **Architecture** — [Architecture](https://townlight.github.io/manuals/meetings.html#architecture).
- **Backup** — [Backup recovery and maintenance](https://townlight.github.io/manuals/meetings.html#backup-recovery-and-maintenance).
- **Beta version** — [Beta identity](https://townlight.github.io/manuals/meetings.html#beta-identity).
- **Configuration** — [Configuration and administration](https://townlight.github.io/manuals/meetings.html#configuration-and-administration).
- **Evidence and acceptance** — [Verified workflows and limits](https://townlight.github.io/manuals/meetings.html#verified-workflows-and-limits).
- **Fees and official decisions** — [Terms of service and license](https://townlight.github.io/manuals/meetings.html#terms-of-service-and-license).
- **First run** — [First run](https://townlight.github.io/manuals/meetings.html#first-run).
- **Handoffs and audience** — [Connected workflows](https://townlight.github.io/manuals/meetings.html#connected-workflows).
- **MCP** — [MCP and automation boundary](https://townlight.github.io/manuals/meetings.html#mcp-and-automation-boundary).
- **Originals and provenance** — [Security and permissions](https://townlight.github.io/manuals/meetings.html#security-and-permissions).
- **Recovery** — [Backup recovery and maintenance](https://townlight.github.io/manuals/meetings.html#backup-recovery-and-maintenance).
- **Staff procedures** — [Daily workflow](https://townlight.github.io/manuals/meetings.html#daily-workflow).
- **Station configuration** — [Configuration and administration](https://townlight.github.io/manuals/meetings.html#configuration-and-administration).
- **Technical stack** — [Technical specifications](https://townlight.github.io/manuals/meetings.html#technical-specifications).
- **Troubleshooting** — [Troubleshooting](https://townlight.github.io/manuals/meetings.html#troubleshooting).

### Operating subject links

- **Preserve supplied transcript history** — [Preserve supplied transcript history](https://townlight.github.io/manuals/meetings.html#preserve-supplied-transcript-history).
- **Retain action items with the proceedings** — [Retain action items with the proceedings](https://townlight.github.io/manuals/meetings.html#retain-action-items-with-the-proceedings).
- **Transcript corrections and action items** — [Transcript corrections and action items](https://townlight.github.io/manuals/meetings.html#transcript-corrections-and-action-items).

## Source and document control

This edition is authored from the immutable corresponding-source companion, the generated installed-domain schema and the retained workflow receipts. The current software versions and signed artifacts are unchanged.

### Workflow subject index

- **Archive and hand off** — [Daily workflow, step 7](https://townlight.github.io/manuals/meetings.html#workflow-7).

- **Create the meeting** — [Daily workflow, step 1](https://townlight.github.io/manuals/meetings.html#workflow-1).

- **Prepare the agenda and packet** — [Daily workflow, step 2](https://townlight.github.io/manuals/meetings.html#workflow-2).

- **Record legislation evidence** — [Daily workflow, step 6](https://townlight.github.io/manuals/meetings.html#workflow-6).

- **Record notice work** — [Daily workflow, step 3](https://townlight.github.io/manuals/meetings.html#workflow-3).

- **Record proceedings** — [Daily workflow, step 4](https://townlight.github.io/manuals/meetings.html#workflow-4).

- **Review minutes** — [Daily workflow, step 5](https://townlight.github.io/manuals/meetings.html#workflow-5).

- [Source inventory and file hashes](https://townlight.github.io/reference/source-inventory.json)

- [All component metadata](https://townlight.github.io/reference/component-metadata.json)

- [Installed domain OpenAPI](https://townlight.github.io/reference/desktop-domain-openapi.json)

- [Workflow matrix](https://townlight.github.io/reference/workflow-matrix.json)

- [Full Apache-2.0 license text](https://www.apache.org/licenses/LICENSE-2.0)

<div class="section" aria-label="Resident portal">

The resident portal is deployed separately. See the [Townlight Portal Guide](https://townlight.github.io/manuals/portal.html) for its workflow and acceptance limits.

</div>
