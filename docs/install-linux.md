# Linux server install (standalone Townlight Meetings)

This guide installs Townlight Meetings (townlight-meetings 1.0.9) on one Linux server with Docker Compose. Staff and residents use it from a browser on the town network. Nothing is installed on their PCs.

The build and run steps below were checked on Ubuntu 24.04 (64-bit x86). Other current Docker hosts should work, but were not tested here.

## What you need

- A Linux server (64-bit x86) with **Docker Engine** and the **Compose plugin** (`docker compose version` must work). `./install.sh` sets up Meetings but does not install Docker, so install Docker yourself first. On Ubuntu:

  ```bash
  sudo apt update
  sudo apt install -y docker.io docker-compose-v2 git
  sudo usermod -aG docker "$USER"
  ```

  Log out and back in (or run `newgrp docker`) so the `docker` group applies. Check with `docker compose version`.

- **Internet access while you build**: the backend image builds the pinned `townlight-core` package from its GitHub commit (`config/core-source.json`) and installs Python packages from PyPI; the frontend image runs `npm ci` and `npm run build`.
- **Disk space** for the images and data: the Ollama image alone is about 8.7 GB, plus the Postgres/pgvector, Redis, API and frontend images and your database, exports and any AI model. No minimum RAM or disk figure has been benchmarked for Meetings; size the server for your data and, if you use AI, the model you pull.
- **No GPU is needed.** AI minutes assist runs on the CPU.

## Install

1. Get the code:

   ```bash
   git clone https://github.com/townlight/meetings.git
   cd meetings
   ```

2. Run the Linux installer script (this replaces manual steps 3 and 4 below — it checks Docker and `curl`/`wget`, creates `.env` with a random Postgres password if missing, starts Compose, and waits for `/health` and `/`):

   ```bash
   ./install.sh
   # Or check prerequisites only without writing .env or starting containers:
   ./install.sh --dry-run
   ```

   If you already copied `.env` yourself, make sure `TOWNLIGHT_MEETINGS_POSTGRES_PASSWORD` is no longer `change-this-before-shared-use` — `./install.sh` preserves an existing `.env` and warns if the placeholder password is still set.

3. *(Manual alternative to `./install.sh`)* Create `.env` from the example and set a database password:

   ```bash
   cp docs/examples/docker.env.example .env
   # replace change-this-before-shared-use with a strong password, for example:
   openssl rand -hex 24
   ```

   Edit `.env` and put the generated value in `TOWNLIGHT_MEETINGS_POSTGRES_PASSWORD`. Do not commit `.env`. All settings use the current `TOWNLIGHT_MEETINGS_*` names; ignore old `CIVICCLERK_*` names that appear only in `docs/history/`.

   Postgres reads `TOWNLIGHT_MEETINGS_POSTGRES_PASSWORD` only when it first creates the `pgdata` volume. If you change it after the stack has started, also change the password inside Postgres or remove the volume (which deletes your data).

4. *(Manual alternative to `./install.sh`)* Build and start all seven services:

   ```bash
   docker compose up -d --build
   ```

   This builds the API/worker/beat image (`Dockerfile.backend`, which installs the pinned Townlight Core candidate with `scripts/install-core-candidate.py`) and the frontend image (`Dockerfile.frontend`), then starts `postgres`, `redis`, `ollama`, `api`, `worker`, `beat` and `frontend`. The first build takes several minutes and needs the network access listed above.

5. Check that it is up:

   ```bash
   docker compose ps
   curl http://127.0.0.1:8776/health
   curl -I http://127.0.0.1:8081/
   curl http://127.0.0.1:8081/api/public/meetings
   ```

   `/health` returns JSON with `"status":"ok"`, `"service":"townlight_meetings"`, `"version":"1.0.9"` and `"townlight_core":"1.3.0.dev7"`. The frontend check returns HTTP 200 and the public meetings call returns the seeded public archive (synthetic Brookfield demo data when `TOWNLIGHT_MEETINGS_DEMO_SEED=1`, the default).

   All seven services run with `restart: unless-stopped`, so after a server or Docker restart they come back by themselves once the Docker service starts at boot. Confirm Docker is enabled at boot (`sudo systemctl enable docker` on a systemd host).

## Ports

| Service | Default host port | Variable in `.env` |
|---|---|---|
| Web UI and `/api/*` proxy (nginx) | 8081 | `TOWNLIGHT_MEETINGS_WEB_PORT` |
| API (and `/health`, `/public`, `/public/meetings/*`, `/public/archive/search`) | 8776 | `TOWNLIGHT_MEETINGS_API_PORT` |

The web default is 8081, not 8080, so Meetings and Townlight Records (which uses 8080 and 8000) can run on the same server. The API port 8776 does not clash with Records' 8000. Change either port in `.env` and run `docker compose up -d` to recreate the services with the new port.

Meetings uses the Docker network `172.28.0.0/24` and gives the bundled nginx frontend the fixed address `172.28.0.10` (Records uses `172.29.0.0/24`). The API trusts `172.28.0.10` by default for `X-Forwarded-For` so each resident gets an independent public rate limit. If you put an outer HTTPS reverse proxy in front of the bundled nginx, set `TOWNLIGHT_MEETINGS_TRUSTED_PROXIES` to the bundled nginx address plus the outer proxy address as seen by the API, comma-separated (for example `172.28.0.10,172.28.0.20`). Without this, all visitors behind the outer proxy share one rate limit. If another stack on the same server already uses `172.28.0.0/24`, change `TOWNLIGHT_MEETINGS_DOCKER_SUBNET`, `TOWNLIGHT_MEETINGS_DOCKER_IP_RANGE`, `TOWNLIGHT_MEETINGS_FRONTEND_IP`, and `TOWNLIGHT_MEETINGS_TRUSTED_PROXIES` together in `.env` (for example `172.30.0.0/24`, `172.30.0.128/25`, `172.30.0.10`, `172.30.0.10`), then run `docker compose down` (without `-v`) and `docker compose up -d`. Caution: `TOWNLIGHT_MEETINGS_TRUSTED_PROXIES` also changes the client address the API sees; if you use `TOWNLIGHT_MEETINGS_STAFF_AUTH_MODE=trusted_header`, the API must see the trusted-header proxy's address (set `TOWNLIGHT_MEETINGS_STAFF_SSO_TRUSTED_PROXIES` accordingly) or staff sign-in can return `403`.

On the server, open `http://localhost:8081/`. From another PC on the town network, open `http://<server-address>:8081/` (find the address with `hostname -I`). The public portal is `http://<server-address>:8081/public`. The web port serves `/public` as the React page and proxies the public data routes (`/public/meetings`, `/public/meetings/*`, `/public/archive/search`) to the API. When an operator turns public agent access off, those proxied data routes return 403 on both ports, and `/public` returns 403 on the API port (8776); on the web port (8081), `/public` remains the static React page and its data calls show the 403 refusal.

Both ports are plain HTTP. Keep them on the internal town network; do not forward them from the internet without HTTPS in front. If the server firewall is on, allow the web port, and the API port only if a reverse proxy or staff tools on another host need it:

```bash
sudo ufw status
sudo ufw allow 8081/tcp
```

## Sign in (staff access)

The default `TOWNLIGHT_MEETINGS_STAFF_AUTH_MODE=protected` blocks anonymous staff API access with HTTP 401. It has no local password login, so with no identity provider configured a new install cannot sign staff in. Public pages (`/public` and `/api/public/*`) work without sign-in. Three existing paths are supported:

### 1. Local rehearsal mode (`open`) — trusted private network only, not production

For a first look or a one-workstation rehearsal, set `open` mode:

```bash
# in .env
TOWNLIGHT_MEETINGS_STAFF_AUTH_MODE=open
```

Then apply it:

```bash
docker compose up -d
curl http://127.0.0.1:8776/staff/session
```

`/staff/session` reports `"mode":"open"`, `"authenticated":true` and role `open_access`; `/staff/auth-readiness` reports `ready: true` but `deployment_ready: false`. Anyone who can reach the web or API port can read and change staff data. Use it only on a trusted private network for rehearsal, never for production or on an internet-facing server, and switch back to `protected`, `oidc` or `trusted_header` when you finish.

To check the write path in `open` mode:

```bash
curl -X POST http://127.0.0.1:8776/meetings \
  -H 'Content-Type: application/json' \
  -d '{"title":"Synthetic install check","meeting_type":"regular","scheduled_start":"2027-01-05T18:00:00-07:00","location":"Synthetic room"}'
curl http://127.0.0.1:8776/meetings/<returned-id>
```

### 2. OIDC (municipal identity provider)

Set `TOWNLIGHT_MEETINGS_STAFF_AUTH_MODE=oidc` and fill the `TOWNLIGHT_MEETINGS_STAFF_OIDC_*` values from `docs/examples/deployment.env.example` (provider name, issuer, audience, JWKS URL, role claims, algorithms, authorization URL, token URL, client ID, client secret, redirect URI and session cookie secret). Compose passes all of these from `.env` to the API, worker and beat.

- Register the redirect URI with your provider as `http://<server-address>:8776/staff/oidc/callback` (or the public `https://` name your reverse proxy maps to the API).
- In the provider, map staff users to at least one allowed role: `clerk_admin`, `clerk_editor`, `meeting_editor` or `city_attorney`, in the claims named by `TOWNLIGHT_MEETINGS_STAFF_OIDC_ROLE_CLAIMS` (default `roles,groups`).
- Restart with `docker compose up -d`, then check `http://127.0.0.1:8776/staff/auth-readiness` shows mode `oidc` with `ready: true`. Start sign-in at `http://<server-address>:8776/staff/login`.
- The bundled frontend nginx on 8081 forwards `/api/*`, `/robots.txt`, `/llms.txt`, `/health`, `/api/v1/public/openapi.json`, `/public/meetings`, `/public/meetings/*`, `/public/archive/search`, `/staff/auth-readiness` and `/staff/session` to the API, and serves the React app for `/public`, other `/staff/...` paths and the rest of the site. Browser OIDC login and its session cookie therefore run on the API origin (8776). If you want the React UI on a public `https://` name, put one reverse proxy in front that routes `/api/`, `/staff/login`, `/staff/oidc/callback`, `/staff/logout`, `/staff/session` and `/staff/auth-readiness` to the API and the rest to the frontend, so the cookie and `/staff/session` share one origin.

OIDC browser sign-in was not exercised against a live identity provider in this repository's Linux test; only the unconfigured-mode readiness and error responses were checked.

### 3. Trusted-header reverse proxy

This path trusts identity headers only when the request comes from a configured proxy address:

```bash
# in .env
TOWNLIGHT_MEETINGS_STAFF_AUTH_MODE=trusted_header
TOWNLIGHT_MEETINGS_STAFF_SSO_TRUSTED_PROXIES=<proxy CIDR as seen by the API container>
TOWNLIGHT_MEETINGS_STAFF_SSO_PROVIDER=City SSO proxy
TOWNLIGHT_MEETINGS_STAFF_SSO_PRINCIPAL_HEADER=X-Forwarded-Email
TOWNLIGHT_MEETINGS_STAFF_SSO_ROLES_HEADER=X-Forwarded-Roles
```

The default header names are `X-Forwarded-Email` and `X-Forwarded-Roles`; roles are comma-separated and must include one of `clerk_admin`, `clerk_editor`, `meeting_editor` or `city_attorney`. Start from `docs/examples/trusted-header-nginx.conf`, which terminates TLS and proxies the whole site to the API on `127.0.0.1:8776`. Note that the example sends `X-Staff-Email` and `X-Staff-Roles`, so either set `TOWNLIGHT_MEETINGS_STAFF_SSO_PRINCIPAL_HEADER=X-Staff-Email` and `TOWNLIGHT_MEETINGS_STAFF_SSO_ROLES_HEADER=X-Staff-Roles` or change the example's header names to the defaults. The example also expects the identity layer in front to supply `$upstream_http_x_authenticated_email` and `$upstream_http_x_authenticated_roles`; replace those with your authenticating proxy's variables/headers and make sure it strips client-supplied copies.

Because the example connects to the published `127.0.0.1:8776` port from the host, the API container sees the Docker bridge gateway address (not `127.0.0.1`) as the client address. Set `TOWNLIGHT_MEETINGS_STAFF_SSO_TRUSTED_PROXIES` to the address the API actually sees (or run nginx in the Compose network and use its container address/subnet). Requests from addresses outside the trusted proxies get HTTP 403 even if they send the headers. For a loopback-only rehearsal, `scripts/local_trusted_header_proxy.py` injects placeholder headers from `127.0.0.1`; it is for localhost rehearsal only and terminates no TLS.

## AI is optional

The core workflows (meetings, packets, notices, motions, votes, minutes drafting, public archive) do not need AI. The stack includes an `ollama` service and sets `TOWNLIGHT_CORE_LLM_PROVIDER=ollama` and `TOWNLIGHT_MEETINGS_OLLAMA_BASE_URL=http://ollama:11434`, but Compose does not pull any model. AI minutes assist returns HTTP 503 with a clear message until a model is pulled into the `ollamadata` volume.

Pull a Gemma 4 model yourself, for example:

```bash
docker compose exec ollama ollama pull gemma4:e4b
```

`gemma4:e4b` is the default-sized model Records also uses; `gemma4:e2b` is smaller. Check what is installed with `docker compose exec ollama ollama list`. Then enter the exact tag you pulled (for example `gemma4:e4b`) as the model in the AI-assist form or API request. The UI's prefilled value `ollama/gemma4` is not an Ollama tag, so change it to the pulled tag (or set `LLM_MODEL` in the API/worker environment, which overrides the request model; Compose does not pass `LLM_MODEL` through by default).

## What to back up

Data lives in Docker named volumes and survives restarts and rebuilds. The Compose project name defaults to the folder name (`meetings`), so on a clone in `~/meetings` the volumes are `meetings_pgdata` (PostgreSQL 17 database), `meetings_exports` (packet and export files, mounted at `/data/exports` in the API and worker), `meetings_agent_access` (Agent-Ready policy, hashed delegated tokens, and audit log, mounted at `/data/agent-access` in the API only via `TOWNLIGHT_MEETINGS_AGENT_ACCESS_PATH=/data/agent-access/townlight-meetings.json`), `meetings_redisdata` and `meetings_ollamadata` (pulled AI models). Check the names with `docker volume ls`. `docker compose down` keeps the volumes; `docker compose down -v` deletes them and all data. Agent-Ready policy defaults (`TOWNLIGHT_MEETINGS_PUBLIC_AGENTS_ENABLED`, `TOWNLIGHT_MEETINGS_AI_TRAINING_ALLOWED`, `TOWNLIGHT_MEETINGS_DELEGATED_AGENTS_ENABLED`, `TOWNLIGHT_MEETINGS_AGENT_RATE_LIMIT_PER_MINUTE`) can be set in `.env`; once the saved sidecar exists, the saved policy wins over environment variables.

Back up on a schedule:

- **`.env`** — the settings file, including the database password.
- **The database**:

  ```bash
  cd ~/meetings
  docker compose exec -T postgres pg_dump -U townlight_meetings townlight_meetings | gzip > backup_$(date +%Y%m%d).sql.gz
  ```

  If you changed `TOWNLIGHT_MEETINGS_POSTGRES_USER` or `TOWNLIGHT_MEETINGS_POSTGRES_DB`, use those names instead of `townlight_meetings`.

- **Exports** — the `exports` volume, not a folder in the clone:

  ```bash
  docker run --rm -v meetings_exports:/data:ro -v "$PWD":/backup alpine tar czf /backup/exports_$(date +%Y%m%d).tar.gz -C /data .
  ```

  Adjust `meetings_exports` to your project's volume name from `docker volume ls`.

- **Agent Access policy, tokens, and audit log** — the `agent_access` volume:

  ```bash
  docker run --rm -v meetings_agent_access:/data:ro -v "$PWD":/backup alpine tar czf /backup/agent_access_$(date +%Y%m%d).tar.gz -C /data .
  ```

  Adjust `meetings_agent_access` to your project's volume name from `docker volume ls`.

Restore into a running stack (stop the writers first):

```bash
docker compose stop api worker beat
gunzip -c backup_YYYYMMDD.sql.gz | docker compose exec -T postgres psql -U townlight_meetings townlight_meetings
docker run --rm -v meetings_exports:/data -v "$PWD":/backup alpine tar xzf /backup/exports_YYYYMMDD.tar.gz -C /data
docker run --rm -v meetings_agent_access:/data -v "$PWD":/backup alpine tar xzf /backup/agent_access_YYYYMMDD.tar.gz -C /data
docker compose up -d
```

Restore `.env` alongside the database. The database dump should go into an empty database (or replace a consistent one); restoring over an existing database is not a merge.

## Updating

There is no automatic updater. To update to newer source:

1. Back up first (see above).
2. Pull the latest code and rebuild:

   ```bash
   cd ~/meetings
   git pull
   docker compose up -d --build
   ```

   Compose rebuilds the backend and frontend images, recreates the changed containers and keeps the existing volumes, so your database, exports, Agent Access policy/tokens/audit, and pulled models stay. On a new database the app creates its tables on startup; Compose does not run schema migrations automatically, so check `CHANGELOG.md` and back up before updating a stack that already holds data.

## Stopping, starting and checking

Run these from the `meetings` folder:

```bash
docker compose ps           # list the 7 services and their state
docker compose ps -a        # also show stopped services
docker compose logs api     # API log (add -f to follow)
docker compose logs frontend
docker compose stop         # stop everything; data is kept
docker compose up -d        # start everything again
docker compose restart api  # restart just the API
```

After a server reboot, all seven services start again by themselves, provided Docker starts at boot.

## Troubleshooting

- **`permission denied` talking to the Docker socket** — your user is not in the `docker` group yet. Log out and back in (or run `newgrp docker`).
- **Port already in use on `docker compose up -d`** — another service uses 8081 or 8776. Change `TOWNLIGHT_MEETINGS_WEB_PORT` or `TOWNLIGHT_MEETINGS_API_PORT` in `.env`, or stop the other service, then run `docker compose up -d`.
- **Image build fails downloading Townlight Core** — the build fetches the exact commit in `config/core-source.json` from `https://github.com/townlight/core.git` and needs `git`, network access and `build`. Check GitHub reachability from the server and read the build log (`docker compose build api`).
- **Staff pages load but API calls return 401** — the stack is in the default `protected` mode with no identity provider configured. Choose a sign-in path above; `open` is for trusted private-network rehearsal only.
- **`/staff/login` returns HTTP 400** — OIDC browser sign-in is available only when `TOWNLIGHT_MEETINGS_STAFF_AUTH_MODE=oidc`. With mode `oidc` but missing settings it returns HTTP 503 listing the missing items; check `/staff/auth-readiness` and `.env`.
- **Trusted-header requests return HTTP 403** — the request did not come from an address in `TOWNLIGHT_MEETINGS_STAFF_SSO_TRUSTED_PROXIES`. Use the address the API container sees (Docker bridge gateway for a host proxy) or put the proxy on the Compose network.
- **AI minutes assist returns HTTP 503** — no model is pulled, or the model name does not match `docker compose exec ollama ollama list`. Pull a tag (for example `gemma4:e4b`) and use that exact tag in the request; core workflows still work without AI.
- **A container is not running after reboot** — check `docker compose ps -a` and `docker compose logs <service>`. All services set `restart: unless-stopped`; if you stopped one manually with `docker compose stop`, it stays stopped until `docker compose up -d`.
- **Demo public meeting ID changes after an API restart** — with some stores in memory and others in Postgres, the startup demo seed can regenerate the seeded public archive record ID on each API start. Meetings you create persist.
- **Staff PCs cannot open the page** — check `docker compose ps` shows `frontend` healthy, the firewall allows 8081, and use the server's network address from `hostname -I`, not `localhost`.
