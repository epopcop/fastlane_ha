"""Sensor for Fast Lane."""

from __future__ import annotations

from homeassistant.components.sensor import SensorEntity, SensorStateClass
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .api import URL
from .const import DOMAIN, NAME
from .coordinator import FastLaneConfigEntry, FastLaneCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: FastLaneConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the price sensor."""
    async_add_entities([FastLanePriceSensor(entry.runtime_data)])


class FastLanePriceSensor(CoordinatorEntity[FastLaneCoordinator], SensorEntity):
    """The current price of the lane."""

    _attr_has_entity_name = True
    _attr_translation_key = "price"
    _attr_icon = "mdi:highway"
    _attr_native_unit_of_measurement = "₪"
    _attr_suggested_display_precision = 0
    # The monetary device class doesn't allow the measurement state class, which
    # is what gives a fluctuating price min/max/mean long-term statistics.
    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(self, coordinator: FastLaneCoordinator) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator)
        entry_id = coordinator.config_entry.entry_id
        self._attr_unique_id = f"{entry_id}_price"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry_id)},
            name=NAME,
            entry_type=DeviceEntryType.SERVICE,
            configuration_url=URL,
        )

    @property
    def native_value(self) -> float:
        """Return the current price."""
        return self.coordinator.data
