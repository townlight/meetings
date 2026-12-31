# Townlight Meetings Agent API & Discovery Guide

Townlight Meetings implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md).

- **Tagged Windows release `townlight-windows-v1.13.0.3` (`1.13.0.3`):** Level 1. `install-manifest.json` describes the signed `Townlight-Windows-x64-1.13.0.3.msi`, its `SHA256SUMS-Windows-1.13.0.3.txt`, silent installation, headless bootstrap, and the `/health` probe. The Windows 1.13.0.3 MSI ships Townlight Meetings 1.0.9 with Townlight Core 1.3.0.dev4.
- **Unreleased `main` (Townlight Meetings 1.0.9 + Townlight Core 1.3.0.dev5):** Level 3. Adds runtime discovery endpoints (`/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), operator-managed public-agent policy and rate limits, scoped delegated Bearer tokens, the `POST /api/v1/agent/mcp` JSON-RPC endpoint, and the persisted agent audit log.

> **Operator control surface status on unreleased `main`:** The Level 3 operator controls are exposed as authenticated staff API routes (`/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `/api/v1/agent/audit`) secured by the existing Townlight Meetings staff session (bearer, trusted-header, OIDC with CSRF check, or local open mode). In authenticated staff modes, only staff with the `clerk_admin` role can change policy or manage tokens. A dedicated Agent Access UI panel or CLI command is pending; the API routes are the complete control surface today.

## Default Operator Policy

| Control | Default | Environment Variable | Invalid/Typo Behavior |
| :--- | :--- | :--- | :--- |
| Public live-agent read access (`ai-input`) | **ON** (`true`) | `TOWNLIGHT_MEETINGS_PUBLIC_AGENTS_ENABLED` | Fails closed to `false` (warning logged) |
| AI model training crawlers (`ai-train`) | **OFF** (`false`) | `TOWNLIGHT_MEETINGS_AI_TRAINING_ALLOWED` | Fails closed to `false` (warning logged) |
| Delegated operator agents (Bearer + MCP) | **OFF** (`false`) | `TOWNLIGHT_MEETINGS_DELEGATED_AGENTS_ENABLED` | Fails closed to `false` (warning logged) |
| Public/MCP rate limit (per client IP or token/min) | `60` (`1..=600`) | `TOWNLIGHT_MEETINGS_AGENT_RATE_LIMIT_PER_MINUTE` | Falls back to `60` (warning logged) |
| Agent Access sidecar path | Platform default (see below) | `TOWNLIGHT_MEETINGS_AGENT_ACCESS_PATH` | Overrides profile/testing defaults |

The sidecar path resolves in this order: `TOWNLIGHT_MEETINGS_AGENT_ACCESS_PATH`, `TOWNLIGHT_PROFILE_ROOT/agent-access/townlight-meetings.json`, a per-process temporary file when `TOWNLIGHT_MEETINGS_TESTING=1`, `%LOCALAPPDATA%\CivicSuite\agent-access\townlight-meetings.json` on Windows, and `~/.local/state/townlight/agent-access/townlight-meetings.json` on Linux/macOS. A corrupt sidecar is quarantined (`*.corrupt.<timestamp>`) and fails closed (`public_agents_enabled=false`, `delegated_agents_enabled=false`, `ai_training_allowed=false`).

## Runtime Discovery Endpoints (unreleased `main`)

| Method & Path | Purpose |
| :--- | :--- |
| `GET/HEAD /health` | JSON liveness probe (`{"status":"ok","service":"townlight_meetings","version":"1.0.9","townlight_core":"1.3.0.dev5"}`); always available |
| `GET/HEAD /robots.txt` | Crawler rules with `Content-Signal` matching active policy and `Allow` before `Disallow`; always available |
| `GET/HEAD /llms.txt` | Plain-Markdown overview, public routes, operator controls, and human-only gates (`403 public_agents_disabled` when off) |
| `GET/HEAD /api/v1/public/openapi.json` | Filtered OpenAPI 3.1 schema containing only public GET routes (`/health`, `/public`, `/public/meetings`, `/public/meetings/{record_id}`, `/public/meetings/{record_id}/{document_kind}.txt`, `/public/archive/search`), with security schemes and requirements stripped (`403` when off) |
| `GET /public` | Resident public portal HTML, enforced by the public-agent policy switch and rate limit. On the bundled Docker web port (8081), `/public` is served as the static React page and the public data routes below are proxied to the API; on the API port (8776), `/public` itself returns `403` when off. |
| `GET /public/meetings` | Public meeting calendar JSON, enforced by the public-agent policy switch and rate limit |
| `GET /public/meetings/{record_id}` | Public meeting detail JSON, enforced by the public-agent policy switch and rate limit |
| `GET /public/meetings/{record_id}/{document_kind}.txt` | Public agenda, packet, or adopted-minutes text download (`agenda.txt`, `packet.txt`, `minutes.txt`), enforced by the public-agent policy switch and rate limit |
| `GET /public/archive/search` | Public archive search JSON, enforced by the public-agent policy switch and rate limit |

Resident comment intake and listing (`POST/GET /public/meetings/{record_id}/comments`) and staff comment review (`GET /public-comments/review-queue`) are intentionally outside the public agent allowlist. Residents post comments without a staff login; delegated agent Bearer tokens are rejected on those routes with `403`.

> **OFF switch also affects human visitors on shared public routes:** Because `/public`, `/public/meetings`, `/public/meetings/{record_id}`, document `.txt` downloads, and `/public/archive/search` are the same public routes served to residents and live agents, setting `public_agents_enabled=false` returns `403 public_agents_disabled` to human browsers on those routes too until it is turned back on. In the bundled Docker stack, nginx on the web port (8081) serves `/public` as the static React page, but proxies `/public/meetings`, `/public/meetings/*`, and `/public/archive/search` to the API, so those data routes return `403` when off; on the API port (8776), `/public` itself also returns `403`. `/health`, the resident comment API (`POST/GET /public/meetings/{record_id}/comments`), and staff workflows that do not call those shared public read routes keep working. Staff archive search (`/public/archive/search`) and the staff screen's public records list call blocked public routes and also return `403` until public agent access is turned back on. In Docker, the sidecar and policy live in the saved `agent_access` volume (`/data/agent-access/townlight-meetings.json`), so operator settings and tokens survive container rebuilds.

Exceeding the per-minute sliding-window limit returns HTTP `429 Too Many Requests` with a `Retry-After` header and `{"error":{"code":"public_rate_limited",...}}`. `/health` is exempt from the public rate limit. Behind the bundled Docker nginx, the API trusts `172.28.0.10` for `X-Forwarded-For` by default; set `TOWNLIGHT_MEETINGS_TRUSTED_PROXIES` (comma-separated addresses) when an outer HTTPS proxy is in front so per-visitor limits stay separate.

## Level 3 Delegated Agent Access (Operator-Controlled, Default Off)

1. An authenticated human staff operator enables delegated access with `PUT /api/v1/agent/policy` (`{"delegated_agents_enabled": true}`).
2. The operator mints a scoped token with `POST /api/v1/agent/tokens` (`{"name": "..." , "scopes": ["read"]}`, optional `ttl_seconds`). The plaintext `tl_agent_<id>.<secret>` token is returned once; only its SHA-256 hash is persisted.
3. The agent calls `POST /api/v1/agent/mcp` with `Authorization: Bearer tl_agent_...` using JSON-RPC 2.0 (`initialize`, `notifications/initialized`, `ping`, `tools/list`, `tools/call`).

Available MCP tools (all require the `read` scope):

| Tool | Description |
| :--- | :--- |
| `meetings_health` | Return Townlight Meetings health status and version. |
| `meetings_public_calendar` | Return the published public meeting calendar. |

Every authenticated MCP tool call (except `ping`) is recorded in the bounded persisted audit log (`GET /api/v1/agent/audit`) with `token_id`, `token_name`, `method`, `path_or_tool`, `outcome`, and `status_code`. `ping` calls update in-memory counters only and never evict tool-read audit entries. Revoking a token with `DELETE /api/v1/agent/tokens/{id}` immediately rejects further calls with `401 agent_token_revoked`.

## Human-Only Gates

The following routes are blocked for delegated `tl_agent_...` Bearer tokens with `403` (`This operation requires a human operator session.`), even when delegated access is enabled:

- Meeting creation, agenda, packet, notice, motion, vote, minutes, and publication actions (`/meetings/*`, `/motions/*`, `/votes/*`, `/imports/*`, `/agenda-items/*`, `/agenda-intake/*`, `/meeting-bodies/*`, `/packet-assemblies/*`, `/notice-checklists/*`, `/vendor-live-sync/*`, `/minutes/*`, `/integrations/*`)
- Resident comment intake and review (`/public/meetings/{record_id}/comments`, `/public-comments/*`)
- Agent Access policy, token, and audit administration (`/api/v1/agent/policy`, `/api/v1/agent/tokens`, `/api/v1/agent/audit`)
- Staff sign-in, user, role, and administration routes (`/staff/*`, `/admin/*`, `/openapi.json`, `/docs`, `/redoc`)

Discovery/health paths (`/health`, `/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), public read-only routes (including `/public/archive/search`, where an agent Bearer token is treated as an anonymous public reader), and the MCP endpoint `/api/v1/agent/mcp` remain reachable with an agent Bearer token.

## Verifying Locally

```bash
python <forkcommons-.github>/tools/forkcommons-agent-check/agent_check.py verify-manifest install-manifest.json
python <forkcommons-.github>/tools/forkcommons-agent-check/agent_check.py verify-live http://127.0.0.1:8000 --require-level 2 --public-openapi-path /api/v1/public/openapi.json
```
