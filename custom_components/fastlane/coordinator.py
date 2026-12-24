"""Data update coordinator for Fast Lane."""

from __future__ import annotations

import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .api import FastLaneClient, FastLaneError
from .const import DOMAIN, UPDATE_INTERVAL

_LOGGER: logging.Logger = logging.getLogger(__package__)

type FastLaneConfigEntry = ConfigEntry[FastLaneCoordinator]


class FastLaneCoordinator(DataUpdateCoordinator[float]):
    """Fetch the current price of the lane."""

    config_entry: FastLaneConfigEntry

    def __init__(
        self, hass: HomeAssistant, entry: FastLaneConfigEntry, client: FastLaneClient
    ) -> None:
        """Initialize the coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            config_entry=entry,
            name=DOMAIN,
            update_interval=UPDATE_INTERVAL,
        )
        self.client = client

    async def _async_update_data(self) -> float:
        try:
            return await self.client.async_get_price()
        except FastLaneError as err:
            raise UpdateFailed(str(err)) from err
