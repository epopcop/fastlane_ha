"""Fast Lane website client."""

from __future__ import annotations

import re

import aiohttp
from bs4 import BeautifulSoup

URL = "https://fastlane.co.il/"
TIMEOUT = aiohttp.ClientTimeout(total=20)

PRICE_ELEMENT_ID = "lblPrice"
PRICE_PATTERN = re.compile(r"\d+(?:\.\d+)?")


class FastLaneError(Exception):
    """Base error for the Fast Lane client."""


class FastLaneConnectionError(FastLaneError):
    """The site could not be reached."""


class FastLaneParseError(FastLaneError):
    """The price could not be found in the page."""


def parse_price(html: str) -> float:
    """Extract the current price, in shekels, from the home page."""
    element = BeautifulSoup(html, "html.parser").find(id=PRICE_ELEMENT_ID)
    if element is None:
        raise FastLaneParseError(f"No #{PRICE_ELEMENT_ID} element in the page")

    text = element.get_text(strip=True)
    if not PRICE_PATTERN.fullmatch(text):
        raise FastLaneParseError(f"Unexpected price: {text!r}")
    return float(text)


class FastLaneClient:
    """Reads the current price from the Fast Lane website."""

    def __init__(self, session: aiohttp.ClientSession) -> None:
        """Initialize the client."""
        self._session = session

    async def async_get_price(self) -> float:
        """Return the current price of the lane, in shekels."""
        try:
            async with self._session.get(URL, timeout=TIMEOUT) as response:
                response.raise_for_status()
                html = await response.text()
        except (aiohttp.ClientError, TimeoutError) as err:
            raise FastLaneConnectionError(
                f"Error fetching {URL}: {err or type(err).__name__}"
            ) from err
        return parse_price(html)
