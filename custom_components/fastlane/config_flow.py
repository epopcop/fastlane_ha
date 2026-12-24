"""Config flow for Fast Lane."""

from __future__ import annotations

import logging
from typing import Any

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .api import FastLaneClient, FastLaneConnectionError, FastLaneParseError
from .const import DOMAIN, NAME

_LOGGER: logging.Logger = logging.getLogger(__package__)


class FastLaneFlowHandler(ConfigFlow, domain=DOMAIN):
    """Config flow for Fast Lane."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Confirm the setup, checking that the price can be read."""
        errors: dict[str, str] = {}
        if user_input is not None:
            client = FastLaneClient(async_get_clientsession(self.hass))
            try:
                await client.async_get_price()
            except FastLaneConnectionError as err:
                _LOGGER.warning("%s", err)
                errors["base"] = "cannot_connect"
            except FastLaneParseError as err:
                _LOGGER.warning("%s", err)
                errors["base"] = "price_not_found"
            else:
                return self.async_create_entry(title=NAME, data={})

        return self.async_show_form(step_id="user", errors=errors)
