"""Agent-Ready Standard v1.0 regression tests for Townlight Meetings."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient
from townlight_core.agent_ready import load_policy_from_env

from townlight_meetings import __version__
from townlight_meetings.agent_ready import (
    PUBLIC_ROUTES,
    require_agent_operator,
    resolve_agent_access_path,
)
from townlight_meetings.main import app, public_archive, public_comments

REPO_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(autouse=True)
def _reset_agent_policy() -> Any:
    store = app.state.agent_access_store

    def _reset() -> None:
        store.update_policy(
            public_agents_enabled=True,
            ai_training_allowed=False,
            delegated_agents_enabled=False,
            rate_limit_per_minute=60,
        )

    _reset()
    yield
    _reset()


@pytest.fixture(autouse=True)
def _restore_public_archive() -> Any:
    records = dict(public_archive._records)
    by_meeting = dict(public_archive._records_by_meeting)
    comments = dict(public_comments._comments)
    comments_by_record = {
        key: list(value) for key, value in public_comments._comments_by_record.items()
    }
    yield
    public_archive._records.clear()
    public_archive._records.update(records)
    public_archive._records_by_meeting.clear()
    public_archive._records_by_meeting.update(by_meeting)
    public_comments._comments.clear()
    public_comments._comments.update(comments)
    public_comments._comments_by_record.clear()
    public_comments._comments_by_record.update(comments_by_record)


def _client(ip: str = "198.51.100.10") -> TestClient:
    return TestClient(app, client=(ip, 50000))


def _publish_public_record(*, comment_enabled: bool = True) -> str:
    record = public_archive.publish(
        meeting_id="meeting-agent-ready-test",
        title="Agent-Ready Test Meeting",
        visibility="public",
        posted_agenda="Agenda text for agent-ready test.",
        posted_packet="Packet text for agent-ready test.",
        approved_minutes="Minutes text for agent-ready test.",
        public_comment_enabled=comment_enabled,
    )
    return record.id


def test_discovery_endpoints_and_public_openapi(tmp_path: Path) -> None:
    client = _client("198.51.100.11")
    health = client.get("/health")
    assert health.status_code == 200
    assert health.json()["status"] == "ok"
    assert health.json()["version"] == __version__

    robots = client.get("/robots.txt")
    assert robots.status_code == 200
    robots_text = robots.text
    assert "Content-Signal: search=yes, ai-input=yes, ai-train=no" in robots_text
    assert robots_text.index("Allow:") < robots_text.index("Disallow:")

    llms = client.get("/llms.txt")
    assert llms.status_code == 200
    assert "Townlight Meetings" in llms.text
    assert __version__ in llms.text
    for route in PUBLIC_ROUTES:
        assert route in llms.text

    public_openapi = client.get("/api/v1/public/openapi.json")
    assert public_openapi.status_code == 200
    schema = public_openapi.json()
    expected_public_paths = {
        "/health",
        "/public",
        "/public/meetings",
        "/public/meetings/{record_id}",
        "/public/meetings/{record_id}/{document_kind}.txt",
        "/public/archive/search",
    }
    assert set(schema["paths"]) == expected_public_paths
    assert set(PUBLIC_ROUTES) == expected_public_paths
    assert "securitySchemes" not in schema.get("components", {})
    for item in schema["paths"].values():
        for operation in item.values():
            assert "security" not in operation
    assert "/public/meetings/{record_id}/comments" not in schema["paths"]
    assert "/api/v1/agent/policy" not in schema["paths"]

    full_paths = app.openapi()["paths"]
    for route in PUBLIC_ROUTES:
        assert route in full_paths, f"runtime app missing public route {route}"

    static_llms = (REPO_ROOT / "docs" / "llms.txt").read_text(encoding="utf-8")
    static_api = (REPO_ROOT / "docs" / "AGENT-API.md").read_text(encoding="utf-8")
    for route in PUBLIC_ROUTES:
        assert route in static_llms
        assert route in static_api


def test_public_agents_off_switch_and_resident_comments_still_work() -> None:
    record_id = _publish_public_record(comment_enabled=True)
    client = _client("198.51.100.12")
    assert client.get("/public/meetings").status_code == 200
    assert client.get(f"/public/meetings/{record_id}").status_code == 200
    assert client.get("/public/archive/search?q=Agent-Ready").status_code == 200

    policy = client.put("/api/v1/agent/policy", json={"public_agents_enabled": False})
    assert policy.status_code == 200
    assert policy.json()["public_agents_enabled"] is False

    robots = client.get("/robots.txt")
    assert robots.status_code == 200
    assert "Content-Signal: search=no, ai-input=no, ai-train=no" in robots.text
    assert "Disallow: /" in robots.text

    for path in (
        "/llms.txt",
        "/api/v1/public/openapi.json",
        "/public",
        "/public/meetings",
        f"/public/meetings/{record_id}",
        f"/public/meetings/{record_id}/agenda.txt",
        "/public/archive/search?q=Agent-Ready",
    ):
        response = client.get(path)
        assert response.status_code == 403, path
        assert response.json()["error"]["code"] == "public_agents_disabled"

    assert client.get("/health").status_code == 200

    # Resident comment intake/listing is outside the public agent allowlist so
    # disabling public agents never blocks resident comments.
    comment = client.post(
        f"/public/meetings/{record_id}/comments",
        json={"commenter_name": "Resident", "comment": "Please keep this meeting public."},
    )
    assert comment.status_code == 201, comment.text
    listed = client.get(f"/public/meetings/{record_id}/comments")
    assert listed.status_code == 200
    assert listed.json()["total_count"] == 1


def test_public_rate_limit_and_health_exemption() -> None:
    client = _client("198.51.100.13")
    policy = client.put("/api/v1/agent/policy", json={"rate_limit_per_minute": 1})
    assert policy.status_code == 200
    first = client.get("/public/meetings")
    assert first.status_code == 200
    second = client.get("/public/meetings")
    assert second.status_code == 429
    assert int(second.headers["retry-after"]) >= 1
    assert second.json()["error"]["code"] == "public_rate_limited"
    assert client.get("/health").status_code == 200


def test_delegated_mcp_lifecycle_audit_and_revocation() -> None:
    record_id = _publish_public_record()
    client = _client("198.51.100.14")
    minted = client.post(
        "/api/v1/agent/tokens",
        json={"name": "meetings-test-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201, minted.text
    token = minted.json()["bearer_token"]
    token_id = minted.json()["token"]["id"]
    headers = {"Authorization": f"Bearer {token}"}

    disabled = client.post(
        "/api/v1/agent/mcp",
        headers=headers,
        json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"},
    )
    assert disabled.status_code == 403
    assert disabled.json()["error"]["code"] == "delegated_agents_disabled"

    assert client.put("/api/v1/agent/policy", json={"delegated_agents_enabled": True}).status_code == 200

    init = client.post(
        "/api/v1/agent/mcp",
        headers=headers,
        json={"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
    )
    assert init.status_code == 200
    assert init.json()["result"]["serverInfo"]["name"] == "Townlight Meetings"

    notified = client.post(
        "/api/v1/agent/mcp",
        headers=headers,
        json={"jsonrpc": "2.0", "method": "notifications/initialized"},
    )
    assert notified.status_code == 202

    tools = client.post(
        "/api/v1/agent/mcp",
        headers=headers,
        json={"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
    )
    tool_names = {tool["name"] for tool in tools.json()["result"]["tools"]}
    assert {"meetings_health", "meetings_public_calendar"} <= tool_names

    call_health = client.post(
        "/api/v1/agent/mcp",
        headers=headers,
        json={
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "meetings_health", "arguments": {}},
        },
    )
    assert call_health.status_code == 200
    health_payload = json.loads(call_health.json()["result"]["content"][0]["text"])
    assert health_payload["status"] == "ok"
    assert health_payload["version"] == __version__

    call_calendar = client.post(
        "/api/v1/agent/mcp",
        headers=headers,
        json={
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {"name": "meetings_public_calendar", "arguments": {}},
        },
    )
    assert call_calendar.status_code == 200
    calendar_payload = json.loads(call_calendar.json()["result"]["content"][0]["text"])
    assert any(meeting["id"] == record_id for meeting in calendar_payload["meetings"])

    for _ in range(5):
        ping = client.post(
            "/api/v1/agent/mcp",
            headers=headers,
            json={"jsonrpc": "2.0", "id": 5, "method": "ping"},
        )
        assert ping.status_code == 200

    audit = client.get("/api/v1/agent/audit")
    assert audit.status_code == 200
    audit_payload = audit.json()
    assert audit_payload["ping_count"] >= 5
    entries = audit_payload["entries"]
    assert any(entry["path_or_tool"] == "mcp:tool:meetings_health" for entry in entries)
    assert any(entry["path_or_tool"] == "mcp:tool:meetings_public_calendar" for entry in entries)
    for entry in entries:
        assert {"token_id", "token_name", "method", "path_or_tool", "outcome", "status_code"} <= set(entry)

    tokens = client.get("/api/v1/agent/tokens")
    assert tokens.status_code == 200
    assert token not in tokens.text

    revoked = client.delete(f"/api/v1/agent/tokens/{token_id}")
    assert revoked.status_code == 200
    after_revoke = client.post(
        "/api/v1/agent/mcp",
        headers=headers,
        json={"jsonrpc": "2.0", "id": 6, "method": "tools/list"},
    )
    assert after_revoke.status_code == 401
    assert after_revoke.json()["error"]["code"] == "agent_token_revoked"


def test_human_only_gate_blocks_agent_tokens_on_staff_and_comment_routes() -> None:
    record_id = _publish_public_record(comment_enabled=True)
    client = _client("198.51.100.15")
    minted = client.post(
        "/api/v1/agent/tokens",
        json={"name": "human-gate-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201
    agent_headers = {"Authorization": f"Bearer {minted.json()['bearer_token']}"}

    for method, path in (
        ("GET", "/meetings"),
        ("GET", "/agenda-items"),
        ("GET", "/public-comments/review-queue"),
        ("POST", f"/public/meetings/{record_id}/comments"),
        ("GET", "/openapi.json"),
        ("GET", "/docs"),
    ):
        response = client.request(
            method,
            path,
            headers=agent_headers,
            json={"commenter_name": "Agent", "comment": "Should be blocked."} if method == "POST" else None,
        )
        assert response.status_code == 403, f"{method} {path} returned {response.status_code}"
        assert response.json()["detail"] == "This operation requires a human operator session."

    # Discovery and public read routes remain reachable with an agent Bearer token.
    for path in ("/health", "/robots.txt", "/llms.txt", "/api/v1/public/openapi.json", "/public/meetings"):
        assert client.get(path, headers=agent_headers).status_code == 200, path


def test_public_archive_search_treats_agent_token_as_public_reader() -> None:
    record_id = _publish_public_record()
    client = _client("198.51.100.17")
    minted = client.post(
        "/api/v1/agent/tokens",
        json={"name": "archive-search-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201
    agent_headers = {"Authorization": f"Bearer {minted.json()['bearer_token']}"}

    # Delegated access is still disabled by default; the public route treats the
    # agent token as an anonymous public reader and returns public results.
    response = client.get("/public/archive/search?q=Agent-Ready", headers=agent_headers)
    assert response.status_code == 200, response.text
    assert any(item["id"] == record_id for item in response.json()["results"])

    # Token prefix matching is case-insensitive so an upper-case spelling of the
    # same agent token is still treated as an anonymous public reader.
    upper_headers = {"Authorization": f"Bearer {minted.json()['bearer_token'].upper()}"}
    upper_response = client.get("/public/archive/search?q=Agent-Ready", headers=upper_headers)
    assert upper_response.status_code == 200, upper_response.text
    assert any(item["id"] == record_id for item in upper_response.json()["results"])


def test_proxy_headers_isolate_resident_rate_limits_behind_nginx_and_ignore_untrusted_spoofing() -> None:
    from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware

    wrapped = ProxyHeadersMiddleware(app, trusted_hosts=["172.28.0.10"])
    app.state.agent_access_store.update_policy(rate_limit_per_minute=1)

    # Two residents behind the nginx frontend (172.28.0.10) each get their own limit.
    proxy_client = TestClient(wrapped, client=("172.28.0.10", 50000))
    first = proxy_client.get("/public/meetings", headers={"X-Forwarded-For": "203.0.113.10"})
    assert first.status_code == 200
    second = proxy_client.get("/public/meetings", headers={"X-Forwarded-For": "203.0.113.10"})
    assert second.status_code == 429
    other = proxy_client.get("/public/meetings", headers={"X-Forwarded-For": "203.0.113.11"})
    assert other.status_code == 200

    # A direct untrusted client cannot spoof X-Forwarded-For to reset its limit.
    direct_client = TestClient(wrapped, client=("198.51.100.30", 50000))
    direct_first = direct_client.get("/public/meetings", headers={"X-Forwarded-For": "203.0.113.20"})
    assert direct_first.status_code == 200
    direct_second = direct_client.get("/public/meetings", headers={"X-Forwarded-For": "203.0.113.21"})
    assert direct_second.status_code == 429


@pytest.mark.uses_townlight_meetings_default_staff_mode
def test_operator_requires_human_staff_session_in_default_mode() -> None:
    client = _client("198.51.100.16")
    response = client.get("/api/v1/agent/policy")
    assert response.status_code == 401

    app.dependency_overrides[require_agent_operator] = lambda: "clerk@example.gov"
    try:
        allowed = client.get("/api/v1/agent/policy")
        assert allowed.status_code == 200
        assert allowed.json()["public_agents_enabled"] is True
    finally:
        app.dependency_overrides.pop(require_agent_operator, None)


def test_env_policy_typo_fails_closed_and_sidecar_precedence(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    policy = load_policy_from_env("TOWNLIGHT_MEETINGS")
    assert policy.public_agents_enabled is True
    assert policy.ai_training_allowed is False
    assert policy.delegated_agents_enabled is False
    assert policy.rate_limit_per_minute == 60

    monkeypatch.setenv("TOWNLIGHT_MEETINGS_PUBLIC_AGENTS_ENABLED", "tru")
    typo_policy = load_policy_from_env("TOWNLIGHT_MEETINGS")
    assert typo_policy.public_agents_enabled is False

    override = tmp_path / "override.json"
    monkeypatch.setenv("TOWNLIGHT_MEETINGS_AGENT_ACCESS_PATH", str(override))
    assert resolve_agent_access_path() == override

    monkeypatch.delenv("TOWNLIGHT_MEETINGS_AGENT_ACCESS_PATH")
    profile_root = tmp_path / "profile"
    monkeypatch.setenv("TOWNLIGHT_PROFILE_ROOT", str(profile_root))
    assert resolve_agent_access_path() == profile_root / "agent-access" / "townlight-meetings.json"

    monkeypatch.delenv("TOWNLIGHT_PROFILE_ROOT")
    monkeypatch.setenv("TOWNLIGHT_MEETINGS_TESTING", "1")
    testing_path = resolve_agent_access_path()
    assert testing_path.parent.name == "townlight-agent-access"
    assert testing_path.name.startswith("townlight-meetings-")

    monkeypatch.delenv("TOWNLIGHT_MEETINGS_TESTING")
    monkeypatch.delenv("LOCALAPPDATA", raising=False)
    if os.name == "nt":
        assert resolve_agent_access_path().name == "townlight-meetings.json"


def test_proxy_headers_isolate_residents_behind_outer_https_proxy_when_trusted() -> None:
    from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware

    app.state.agent_access_store.update_policy(rate_limit_per_minute=1)

    # With the outer HTTPS proxy trusted alongside the bundled nginx, the real
    # resident address is used rather than the outer proxy address.
    trusted = ProxyHeadersMiddleware(app, trusted_hosts=["172.28.0.10", "172.28.0.20"])
    client = TestClient(trusted, client=("172.28.0.10", 50000))
    first = client.get("/public/meetings", headers={"X-Forwarded-For": "203.0.113.40, 172.28.0.20"})
    assert first.status_code == 200
    second = client.get("/public/meetings", headers={"X-Forwarded-For": "203.0.113.40, 172.28.0.20"})
    assert second.status_code == 429
    other = client.get("/public/meetings", headers={"X-Forwarded-For": "203.0.113.41, 172.28.0.20"})
    assert other.status_code == 200

    # If the outer proxy is not trusted, residents behind it share the outer proxy's limit.
    untrusted = ProxyHeadersMiddleware(app, trusted_hosts=["172.28.0.10"])
    untrusted_client = TestClient(untrusted, client=("172.28.0.10", 50000))
    first_shared = untrusted_client.get(
        "/public/meetings", headers={"X-Forwarded-For": "203.0.113.50, 172.28.0.20"}
    )
    assert first_shared.status_code == 200
    second_shared = untrusted_client.get(
        "/public/meetings", headers={"X-Forwarded-For": "203.0.113.51, 172.28.0.20"}
    )
    assert second_shared.status_code == 429


def test_operator_requires_clerk_admin_role_in_authenticated_modes(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from townlight_meetings import main as main_module

    monkeypatch.setenv(main_module.STAFF_AUTH_MODE_ENV_VAR, main_module.STAFF_BEARER_MODE)
    monkeypatch.setenv(
        main_module.STAFF_AUTH_TOKEN_ROLES_ENV_VAR,
        '{"editor-token": ["meeting_editor"], "admin-token": ["clerk_admin"]}',
    )
    client = _client("198.51.100.17")
    editor = client.put(
        "/api/v1/agent/policy",
        json={"public_agents_enabled": False},
        headers={"Authorization": "Bearer editor-token"},
    )
    assert editor.status_code == 403
    assert "clerk_admin" in editor.text
    admin = client.put(
        "/api/v1/agent/policy",
        json={"public_agents_enabled": True},
        headers={"Authorization": "Bearer admin-token"},
    )
    assert admin.status_code == 200
    assert admin.json()["public_agents_enabled"] is True


def test_operator_cookie_csrf_blocks_cross_origin_admin_writes_in_oidc_mode(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from fastapi import HTTPException
    from starlette.requests import Request

    from townlight_meetings import main as main_module

    class _Principal:
        subject = "clerk@example.gov"
        roles = ("clerk_admin",)

    monkeypatch.setattr(main_module, "_get_staff_auth_mode", lambda: "oidc")
    monkeypatch.setattr(main_module, "_authorize_staff_principal", lambda request: _Principal())

    def _request(headers: dict[str, str]) -> Request:
        raw_headers = [
            (key.lower().encode("latin-1"), value.encode("latin-1"))
            for key, value in headers.items()
        ]
        return Request(
            {
                "type": "http",
                "method": "PUT",
                "path": "/api/v1/agent/policy",
                "headers": raw_headers,
            }
        )

    cross_origin = _request({"host": "clerk.example.gov", "origin": "https://evil.example"})
    with pytest.raises(HTTPException) as excinfo:
        require_agent_operator(cross_origin)
    assert excinfo.value.status_code == 403
    assert "CSRF" in str(excinfo.value.detail)

    same_origin = _request({"host": "clerk.example.gov", "origin": "https://clerk.example.gov"})
    assert require_agent_operator(same_origin) == "clerk@example.gov"

    explicit_header = _request(
        {"host": "clerk.example.gov", "x-requested-with": "townlight-meetings"}
    )
    assert require_agent_operator(explicit_header) == "clerk@example.gov"

    bearer = _request({"host": "clerk.example.gov", "authorization": "Bearer token"})
    assert require_agent_operator(bearer) == "clerk@example.gov"


def test_live_llms_discloses_api_only_operator_controls() -> None:
    client = _client("198.51.100.18")
    response = client.get("/llms.txt")
    assert response.status_code == 200
    assert "supplies operator UI controls" not in response.text
    assert "API-only on unreleased" in response.text
    assert "clerk_admin" in response.text
    assert "Meeting publication, policy changes, and token administration" in response.text


class _UvicornRootPath:
    """Simulate uvicorn setting scope['path'] = root_path + request path."""

    def __init__(self, target_app: Any, root_path: str) -> None:
        self.app = target_app
        self.root_path = root_path

    async def __call__(self, scope: Any, receive: Any, send: Any) -> None:
        if scope["type"] == "http":
            scope = dict(scope)
            scope["root_path"] = self.root_path
            scope["path"] = self.root_path + scope["path"]
        await self.app(scope, receive, send)


def test_trailing_newline_path_cannot_bypass_public_policy_or_rate_limit() -> None:
    operator_client = _client("198.51.100.80")
    off = operator_client.put(
        "/api/v1/agent/policy",
        json={"public_agents_enabled": False},
    )
    assert off.status_code == 200

    client = _client("198.51.100.81")
    for path in (
        "/public%0A",
        "/public/meetings%0A",
        "/llms.txt%0A",
        "/api/v1/public/openapi.json%0A",
    ):
        response = client.get(path)
        assert response.status_code == 403, path
        assert response.json()["error"]["code"] == "public_agents_disabled"

    enabled = operator_client.put(
        "/api/v1/agent/policy",
        json={"public_agents_enabled": True, "rate_limit_per_minute": 1},
    )
    assert enabled.status_code == 200

    limited_client = _client("198.51.100.82")
    first = limited_client.get("/public/meetings%0A")
    assert first.status_code in {200, 404}, first.text
    for _ in range(2):
        limited = limited_client.get("/public/meetings%0A")
        assert limited.status_code == 429, limited.text
        assert limited.json()["error"]["code"] == "public_rate_limited"

    other = _client("198.51.100.83")
    first_page = other.get("/public%0A")
    assert first_page.status_code in {200, 404}, first_page.text
    second_page = other.get("/public%0A")
    assert second_page.status_code == 429
    assert second_page.json()["error"]["code"] == "public_rate_limited"


def test_trailing_slash_root_path_enforces_public_policy_rate_limit_and_mcp() -> None:
    operator_client = _client("198.51.100.84")
    minted = operator_client.post(
        "/api/v1/agent/tokens",
        json={"name": "trailing-slash-root-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201, minted.text
    token = minted.json()["bearer_token"]
    off = operator_client.put(
        "/api/v1/agent/policy",
        json={"delegated_agents_enabled": True, "public_agents_enabled": False},
    )
    assert off.status_code == 200

    prefixed = TestClient(app, client=("198.51.100.85", 50000), root_path="/meetings/")
    for path in (
        "/meetings//public",
        "/meetings//public/meetings",
        "/meetings//llms.txt",
        "/meetings//api/v1/public/openapi.json",
    ):
        response = prefixed.get(path)
        assert response.status_code == 403, (path, response.text)
        assert response.json()["error"]["code"] == "public_agents_disabled"

    mcp = prefixed.post(
        "/meetings//api/v1/agent/mcp",
        headers={"Authorization": f"Bearer {token}"},
        json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"},
    )
    assert mcp.status_code == 200, mcp.text
    assert {"meetings_health", "meetings_public_calendar"} <= {
        tool["name"] for tool in mcp.json()["result"]["tools"]
    }

    enabled = operator_client.put(
        "/api/v1/agent/policy",
        json={"public_agents_enabled": True, "rate_limit_per_minute": 1},
    )
    assert enabled.status_code == 200
    limited = TestClient(app, client=("198.51.100.86", 50000), root_path="/meetings/")
    first = limited.get("/meetings//public/meetings")
    assert first.status_code == 200, first.text
    for _ in range(2):
        blocked = limited.get("/meetings//public/meetings")
        assert blocked.status_code == 429, blocked.text
        assert blocked.json()["error"]["code"] == "public_rate_limited"


def test_odd_root_path_values_enforce_public_policy_and_rate_limit() -> None:
    operator_client = _client("198.51.100.87")
    off = operator_client.put(
        "/api/v1/agent/policy",
        json={"public_agents_enabled": False},
    )
    assert off.status_code == 200

    for index, root_path in enumerate(("meetings", "meetings/", "//meetings")):
        wrapped = _UvicornRootPath(app, root_path)
        client = TestClient(wrapped, client=(f"198.51.100.{88 + index}", 50000))
        for path in ("/public", "/public/meetings", "/llms.txt", "/api/v1/public/openapi.json"):
            response = client.get(path)
            assert response.status_code == 403, (root_path, path, response.text)
            assert response.json()["error"]["code"] == "public_agents_disabled"

    enabled = operator_client.put(
        "/api/v1/agent/policy",
        json={"public_agents_enabled": True, "rate_limit_per_minute": 1},
    )
    assert enabled.status_code == 200
    for index, root_path in enumerate(("meetings", "meetings/", "//meetings")):
        wrapped = _UvicornRootPath(app, root_path)
        client = TestClient(wrapped, client=(f"198.51.100.{91 + index}", 50000))
        first = client.get("/public/meetings")
        assert first.status_code == 200, (root_path, first.text)
        second = client.get("/public/meetings")
        assert second.status_code == 429, (root_path, second.text)
        assert second.json()["error"]["code"] == "public_rate_limited"
