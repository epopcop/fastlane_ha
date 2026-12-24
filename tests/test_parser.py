"""Tests for the Fast Lane HTML parser (no Home Assistant needed)."""

import importlib.util
from pathlib import Path
import sys

import pytest

API_PATH = Path(__file__).parents[1] / "custom_components" / "fastlane" / "api.py"
_spec = importlib.util.spec_from_file_location("fastlane_api", API_PATH)
api = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = api
_spec.loader.exec_module(api)


def _page(price: str) -> str:
    return f"""
    <div id="overlayPriceShekel" class="priceNum">
        <span class="shekel">&#8362;</span><span id="lblPriceOverlay">{price}</span>
    </div>
    <div class="homePrice">
        <span>המחיר עכשיו </span>
        <span id="lblPrice" class="price">{price}</span>
        <input type="hidden" id="hfPriceRefreshRateInMilliSeconds" value="20000" />
        <span>&#8362;</span>
    </div>
    """


@pytest.mark.parametrize(
    ("text", "expected"), [("8", 8), (" 105 ", 105), ("7.5", 7.5), ("0", 0)]
)
def test_parse_price(text: str, expected: float) -> None:
    assert api.parse_price(_page(text)) == expected


@pytest.mark.parametrize("text", ["", "סגור", "-", "8 9"])
def test_unexpected_price(text: str) -> None:
    with pytest.raises(api.FastLaneParseError):
        api.parse_price(_page(text))


def test_missing_price() -> None:
    with pytest.raises(api.FastLaneParseError):
        api.parse_price("<html><body>Maintenance</body></html>")
