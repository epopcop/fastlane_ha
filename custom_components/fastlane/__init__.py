"""Fast Lane Custom Integration."""

from __future__ import annotations

from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .api import FastLaneClient
from .const import PLATFORMS
from .coordinator import FastLaneConfigEntry, FastLaneCoordinator


async def async_setup_entry(hass: HomeAssistant, entry: FastLaneConfigEntry) -> bool:
    """Set up this integration using UI."""
    client = FastLaneClient(async_get_clientsession(hass))
    coordinator = FastLaneCoordinator(hass, entry, client)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: FastLaneConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
