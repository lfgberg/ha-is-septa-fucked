from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .coordinator import SeptaCoordinator


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([IsSeptaFuckedSensor(entry.runtime_data)])


class IsSeptaFuckedSensor(CoordinatorEntity[SeptaCoordinator], SensorEntity):
    _attr_name = "Is SEPTA Fucked?"
    _attr_unique_id = "is_septa_fucked"

    @property
    def native_value(self) -> str:
        modes = self.coordinator.data.status
        return f"Regional Rail: {modes.rr.status}, Bus: {modes.bus.status}"

    @property
    def extra_state_attributes(self) -> dict:
        data = self.coordinator.data
        return {
            "rr_status": data.status.rr.status,
            "rr_summary": data.status.rr.summary,
            "bus_status": data.status.bus.status,
            "bus_summary": data.status.bus.summary,
        }
