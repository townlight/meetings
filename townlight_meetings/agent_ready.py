"""ForkCommons Agent-Ready Standard v1.0 wiring for Townlight Meetings."""

from __future__ import annotations

import os
import tempfile
import urllib.parse
import uuid
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import PlainTextResponse
from fastapi.routing import APIRoute, request_response
from townlight_core.agent_ready import (
    AgentAccessStore,
    load_policy_from_env,
    mount_agent_ready,
)

ENV_PREFIX = "TOWNLIGHT_MEETINGS"
AGENT_ROUTES_PREFIX = "/api/v1/agent"
PUBLIC_ROUTES = (
    "/health",
    "/public",
    "/public/meetings",
    "/public/meetings/{record_id}",
    "/public/meetings/{record_id}/{document_kind}.txt",
    "/public/archive/search",
)
_PUBLIC_EXACT_PATHS = frozenset(
    {
        "/",
        "/health",
        "/robots.txt",
        "/llms.txt",
        "/api/v1/public/openapi.json",
        "/public",
        "/public/meetings",
        "/public/archive/search",
    }
)
_PUBLIC_DOCUMENT_KINDS = frozenset({"agenda.txt", "packet.txt", "minutes.txt"})


def resolve_agent_access_path() -> Path:
    """Resolve the persistent AgentAccessStore sidecar path for Meetings."""
    override = os.environ.get("TOWNLIGHT_MEETINGS_AGENT_ACCESS_PATH", "").strip()
    if override:
        return Path(override).expanduser()
    profile_root = os.environ.get("TOWNLIGHT_PROFILE_ROOT", "").strip()
    if profile_root:
        return Path(profile_root).expanduser() / "agent-access" / "townlight-meetings.json"
    if os.environ.get("TOWNLIGHT_MEETINGS_TESTING", "").strip().lower() in {
        "1",
        "true",
        "yes",
        "on",
    }:
        return Path(tempfile.gettempdir()) / "townlight-agent-access" / (
            f"townlight-meetings-{os.getpid()}-{uuid.uuid4().hex[:8]}.json"
        )
    if os.name == "nt":
        local_app_data = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
        return Path(local_app_data) / "CivicSuite" / "agent-access" / "townlight-meetings.json"
    return (
        Path.home()
        / ".local"
        / "state"
        / "townlight"
        / "agent-access"
        / "townlight-meetings.json"
    )


def is_public_agent_read_path(path: str) -> bool:
    """Return True for discovery, public read-only, and core agent routes."""
    if path in _PUBLIC_EXACT_PATHS:
        return True
    if path == AGENT_ROUTES_PREFIX or path.startswith(AGENT_ROUTES_PREFIX + "/"):
        return True
    parts = path.split("/")
    if len(parts) == 4 and parts[1] == "public" and parts[2] == "meetings" and parts[3]:
        return True
    return (
        len(parts) == 5
        and parts[1] == "public"
        and parts[2] == "meetings"
        and bool(parts[3])
        and parts[4] in _PUBLIC_DOCUMENT_KINDS
    )


def _enforce_cookie_csrf(request: Request, mode: str) -> None:
    """Require same-origin or explicit header for cookie-authenticated writes."""
    if mode != "oidc":
        return
    if request.headers.get("authorization", "").strip():
        return
    if request.method.upper() not in {"POST", "PUT", "PATCH", "DELETE"}:
        return
    origin = request.headers.get("origin", "").strip()
    host = request.headers.get("host", "").strip()
    if origin:
        parsed = urllib.parse.urlparse(origin)
        if host and parsed.netloc == host:
            return
    if request.headers.get("x-requested-with") == "townlight-meetings":
        return
    raise HTTPException(
        status_code=403,
        detail={
            "message": "CSRF check failed for cookie-authenticated agent administration.",
            "fix": "Send a same-origin Origin header or X-Requested-With: townlight-meetings.",
        },
    )


def require_agent_operator(request: Request) -> str:
    """Operator dependency: authenticated human Townlight Meetings staff session."""
    from townlight_meetings.main import (
        STAFF_OPEN_MODE,
        _authorize_staff_principal,
        _get_staff_auth_mode,
    )

    mode = _get_staff_auth_mode()
    if mode == STAFF_OPEN_MODE:
        return "local-open-operator"
    _enforce_cookie_csrf(request, mode)
    principal = _authorize_staff_principal(request)
    if "clerk_admin" not in principal.roles:
        raise HTTPException(
            status_code=403,
            detail={
                "message": "Agent Access administration requires the clerk_admin staff role.",
                "fix": "Sign in with a staff account that has the clerk_admin role.",
            },
        )
    return principal.subject


def _wrap_llms_route(app: FastAPI) -> None:
    """Disclose that operator controls are API-only until a dedicated UI/CLI ships."""
    for route in app.router.routes:
        if isinstance(route, APIRoute) and route.path == "/llms.txt" and "GET" in route.methods:
            original = route.endpoint

            def _llms_with_status(request: Request, _original: Any = original) -> Any:
                response = _original(request)
                if isinstance(response, PlainTextResponse) and response.status_code == 200:
                    body = (
                        response.body.decode("utf-8")
                        if isinstance(response.body, bytes)
                        else str(response.body)
                    )
                    body = body.replace(
                        "host module supplies operator UI controls",
                        "operator controls are API-only on unreleased main; dedicated UI/CLI pending",
                    )
                    body = body.replace(
                        "Municipal publication windows, policy changes, and token administration",
                        "Meeting publication, policy changes, and token administration",
                    )
                    body += (
                        "\n## Operator Control Surface Status\n"
                        "- Agent Access policy, token, and audit controls are API-only on unreleased "
                        "`main`; a dedicated Agent Access UI panel or CLI is pending. In authenticated "
                        "staff modes, only the `clerk_admin` role can administer agent access.\n"
                    )
                    return PlainTextResponse(body)
                return response

            route.endpoint = _llms_with_status
            route.dependant.call = _llms_with_status
            route.app = request_response(route.get_route_handler())
            return


def _meetings_health() -> dict[str, Any]:
    from townlight_core import __version__ as core_version

    from townlight_meetings import __version__

    return {
        "status": "ok",
        "service": "townlight_meetings",
        "version": __version__,
        "townlight_core": core_version,
    }


def _meetings_public_calendar() -> dict[str, Any]:
    from townlight_meetings.main import _get_public_archive

    return {
        "meetings": [record.public_dict() for record in _get_public_archive().public_calendar()]
    }


def mount_meetings_agent_ready(app: FastAPI) -> AgentAccessStore:
    """Mount Level 0-3 Agent-Ready discovery, policy, MCP, and audit routes."""
    from townlight_meetings import __version__

    store = AgentAccessStore(
        resolve_agent_access_path(),
        valid_scopes=("read",),
        default_policy=load_policy_from_env(ENV_PREFIX),
    )
    app.state.agent_access_store = store

    mount_agent_ready(
        app,
        product_name="Townlight Meetings",
        version=__version__,
        summary="Municipal meeting, agenda, packet, notice, and minutes workflows.",
        store=store,
        require_operator=require_agent_operator,
        public_routes=PUBLIC_ROUTES,
        allow_robot_paths=("/api/v1/public/", "/health", "/llms.txt", "/public/"),
        disallow_robot_paths=(
            "/api/v1/agent/",
            "/api/v1/staff/",
            "/api/v1/admin/",
            "/staff/",
            "/admin/",
            "/meetings/",
            "/motions/",
            "/votes/",
            "/imports/",
            "/agenda-items/",
            "/agenda-intake/",
            "/meeting-bodies/",
            "/packet-assemblies/",
            "/notice-checklists/",
            "/vendor-live-sync/",
            "/public-comments/",
            "/minutes/",
            "/integrations/",
        ),
        mcp_tools={
            "meetings_health": (
                "read",
                "Return Townlight Meetings health status and version.",
                _meetings_health,
            ),
            "meetings_public_calendar": (
                "read",
                "Return the published public meeting calendar.",
                _meetings_public_calendar,
            ),
        },
        docs_url="https://townlight.github.io/manuals/meetings.html",
        repository_url="https://github.com/townlight/meetings",
    )
    _wrap_llms_route(app)
    return store
