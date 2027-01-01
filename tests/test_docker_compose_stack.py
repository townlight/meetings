from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_docker_compose_stack_declares_real_runtime_services() -> None:
    compose = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")

    for service in ("postgres:", "redis:", "ollama:", "api:", "worker:", "beat:", "frontend:"):
        assert service in compose
    assert "pgvector/pgvector:pg17" in compose
    assert "redis:7.2-alpine" in compose
    assert "ollama/ollama:latest" in compose
    assert "postgresql+psycopg2://" in compose
    for variable in (
        "TOWNLIGHT_MEETINGS_STAFF_OIDC_AUTHORIZATION_URL",
        "TOWNLIGHT_MEETINGS_STAFF_OIDC_TOKEN_URL",
        "TOWNLIGHT_MEETINGS_STAFF_OIDC_CLIENT_ID",
        "TOWNLIGHT_MEETINGS_STAFF_OIDC_CLIENT_SECRET",
        "TOWNLIGHT_MEETINGS_STAFF_OIDC_REDIRECT_URI",
        "TOWNLIGHT_MEETINGS_STAFF_OIDC_SESSION_COOKIE_SECRET",
        "TOWNLIGHT_MEETINGS_STAFF_AUTH_TOKEN_ROLES",
        "TOWNLIGHT_MEETINGS_STAFF_SSO_TRUSTED_PROXIES",
        "TOWNLIGHT_MEETINGS_CONNECTOR_SYNC_ENABLED",
        "TOWNLIGHT_MEETINGS_CONNECTOR_SYNC_PAYLOAD_DIR",
        "TOWNLIGHT_MEETINGS_CONNECTOR_SYNC_LEDGER_PATH",
        "TOWNLIGHT_MEETINGS_CONNECTOR_SYNC_INTERVAL_SECONDS",
        "TOWNLIGHT_MEETINGS_VENDOR_SYNC_DB_URL",
        "TOWNLIGHT_MEETINGS_VENDOR_NETWORK_SYNC_ENABLED",
        "TOWNLIGHT_MEETINGS_VENDOR_NETWORK_SYNC_SCHEDULE_ENABLED",
        "TOWNLIGHT_MEETINGS_VENDOR_NETWORK_SYNC_SOURCE_IDS",
        "TOWNLIGHT_MEETINGS_VENDOR_NETWORK_SYNC_REPORT_DIR",
    ):
        assert variable in compose
    assert '"psycopg2-binary>=2.9.0,<3.0.0"' in pyproject
    assert "exec uvicorn townlight_meetings.main:app" in (ROOT / "Dockerfile.backend").read_text(encoding="utf-8")
    backend_dockerfile = (ROOT / "Dockerfile.backend").read_text(encoding="utf-8")
    assert "--proxy-headers" in backend_dockerfile
    assert "--forwarded-allow-ips=\\\"${TOWNLIGHT_MEETINGS_TRUSTED_PROXIES:-172.28.0.10}\\\"" in backend_dockerfile
    assert "celery -A townlight_meetings.worker worker" in compose
    assert "celery -A townlight_meetings.worker beat" in compose
    assert "wget -qO- http://127.0.0.1/" in compose
    worker_service = compose.split("  worker:", 1)[1].split("  beat:", 1)[0]
    beat_service = compose.split("  beat:", 1)[1].split("  frontend:", 1)[0]
    api_service = compose.split("  api:", 1)[1].split("  worker:", 1)[0]
    api_depends_on = api_service.split("depends_on:", 1)[1].split("healthcheck:", 1)[0]
    worker_depends_on = worker_service.split("depends_on:", 1)[1].split("healthcheck:", 1)[0]
    assert "ollama:" not in api_depends_on
    assert "ollama:" not in worker_depends_on
    assert "./connector-imports}:/data/connector-imports:ro" in worker_service
    assert "/data/connector-imports:ro" not in beat_service
    nginx = (ROOT / "docker" / "nginx.conf").read_text(encoding="utf-8")
    assert "proxy_pass http://api:8776/;" in nginx
    assert "location /api/v1/" in nginx
    assert "location = /robots.txt" in nginx
    assert "location = /llms.txt" in nginx
    assert "location = /health" in nginx
    assert "location = /api/v1/public/openapi.json" in nginx
    assert "location = /public" in nginx
    assert "location = /public/meetings" in nginx
    assert "location /public/meetings/" in nginx
    assert "location = /public/archive/search" in nginx
    assert "location /public/" in nginx
    assert "proxy_set_header Host $http_host;" in nginx
    assert "proxy_set_header Host $host;" not in nginx
    assert "location = /staff/auth-readiness" in nginx
    assert "location = /staff/session" in nginx
    assert "try_files /index.html =404;" in nginx

    # The public data routes must be proxied to the API before the catch-all
    # /public/ static location, while /public itself stays the React page.
    def _location_block(path: str) -> str:
        marker = f"location {path} {{"
        start = nginx.index(marker)
        end = nginx.index("\n    }", start)
        return nginx[start:end]

    for public_data_location in (
        "= /public/meetings",
        "/public/meetings/",
        "= /public/archive/search",
    ):
        block = _location_block(public_data_location)
        assert "proxy_pass http://api:8776;" in block, public_data_location
    assert "try_files /index.html =404;" in _location_block("= /public")
    assert nginx.index("location = /public/meetings") < nginx.index("location /public/")

    assert "agent_access:/data/agent-access" in api_service
    assert "agent_access:/data/agent-access" not in worker_service
    assert "agent_access:/data/agent-access" not in beat_service
    assert "TOWNLIGHT_MEETINGS_AGENT_ACCESS_PATH: /data/agent-access/townlight-meetings.json" in compose
    for variable in (
        "TOWNLIGHT_MEETINGS_PUBLIC_AGENTS_ENABLED",
        "TOWNLIGHT_MEETINGS_AI_TRAINING_ALLOWED",
        "TOWNLIGHT_MEETINGS_DELEGATED_AGENTS_ENABLED",
        "TOWNLIGHT_MEETINGS_AGENT_RATE_LIMIT_PER_MINUTE",
    ):
        assert variable in compose
    assert "agent_access:" in compose.split("volumes:", 1)[1]
    assert "ipv4_address: ${TOWNLIGHT_MEETINGS_FRONTEND_IP:-172.28.0.10}" in compose
    assert "subnet: ${TOWNLIGHT_MEETINGS_DOCKER_SUBNET:-172.28.0.0/24}" in compose
    assert "ip_range: ${TOWNLIGHT_MEETINGS_DOCKER_IP_RANGE:-172.28.0.128/25}" in compose
    assert "TOWNLIGHT_MEETINGS_TRUSTED_PROXIES: ${TOWNLIGHT_MEETINGS_TRUSTED_PROXIES:-172.28.0.10}" in compose


def test_docker_env_example_is_safe_for_local_rehearsal_only() -> None:
    example = (ROOT / "docs" / "examples" / "docker.env.example").read_text(encoding="utf-8")

    assert "TOWNLIGHT_MEETINGS_POSTGRES_PASSWORD=change-this-before-shared-use" in example
    assert "TOWNLIGHT_MEETINGS_STAFF_AUTH_MODE=protected" in example
    assert "Do not commit a real .env file" in example
    for variable in (
        "TOWNLIGHT_MEETINGS_PUBLIC_AGENTS_ENABLED=true",
        "TOWNLIGHT_MEETINGS_AI_TRAINING_ALLOWED=false",
        "TOWNLIGHT_MEETINGS_DELEGATED_AGENTS_ENABLED=false",
        "TOWNLIGHT_MEETINGS_AGENT_RATE_LIMIT_PER_MINUTE=60",
        "TOWNLIGHT_MEETINGS_DOCKER_SUBNET=172.28.0.0/24",
        "TOWNLIGHT_MEETINGS_DOCKER_IP_RANGE=172.28.0.128/25",
        "TOWNLIGHT_MEETINGS_FRONTEND_IP=172.28.0.10",
        "TOWNLIGHT_MEETINGS_TRUSTED_PROXIES=172.28.0.10",
    ):
        assert variable in example
    install_docs = (ROOT / "docs" / "install-linux.md").read_text(encoding="utf-8")
    assert "meetings_agent_access" in install_docs
    assert "TOWNLIGHT_MEETINGS_AGENT_ACCESS_PATH" in install_docs


def test_celery_worker_module_has_healthcheck_task() -> None:
    from townlight_meetings.worker import healthcheck

    assert healthcheck.run() == "ok"


def test_docs_describe_compose_without_claiming_installer() -> None:
    docs = "\n".join(
        [
            (ROOT / "README.md").read_text(encoding="utf-8"),
            (ROOT / "USER-MANUAL.md").read_text(encoding="utf-8"),
            (ROOT / "docs" / "roadmap" / "mvp-plan.md").read_text(encoding="utf-8"),
        ]
    ).lower()

    assert "docker compose" in docs
    assert "postgresql 17" in docs
    assert "redis 7.2" in docs
    assert "installer" in docs
    assert "ships an installer" not in docs
    staff_shell = (ROOT / "docs" / "frontend-staff-shell.md").read_text(encoding="utf-8")
    assert "most legally sensitive staff surface" in staff_shell
    assert "immutable audit hash as proof" in staff_shell
