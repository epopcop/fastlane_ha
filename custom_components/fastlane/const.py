"""Constants."""

from datetime import timedelta

from homeassistant.const import Platform

NAME = "Fast Lane"
DOMAIN = "fastlane"

PLATFORMS = [Platform.SENSOR]

UPDATE_INTERVAL = timedelta(minutes=1)
