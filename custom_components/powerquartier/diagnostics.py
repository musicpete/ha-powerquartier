"""Diagnostics: what the portal did on the last logins (no personal data)."""

from __future__ import annotations

from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import CONF_PROFILES, DOMAIN


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict[str, Any]:
    client = hass.data.get(DOMAIN, {}).get(entry.entry_id)
    runtime = getattr(entry, "runtime_data", None)
    importer = getattr(runtime, "importer", None)
    return {
        "entry_state": str(entry.state),
        "profiles": len(entry.data.get(CONF_PROFILES) or []),
        "login": client.diagnostics if client else None,
        "import": {
            slug: {
                "last_run": st.last_run.isoformat() if st.last_run else None,
                "last_error": st.last_error,
            }
            for slug, st in (importer.status.items() if importer else [])
        },
    }
