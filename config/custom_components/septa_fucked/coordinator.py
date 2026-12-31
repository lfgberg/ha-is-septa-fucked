import logging

from aiohttp import ClientError, ClientSession, ClientTimeout

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN, SCAN_INTERVAL, API_BASE
from .models import StatusResponse

_LOGGER = logging.getLogger(__name__)


async def async_fetch_status(session: ClientSession) -> StatusResponse:
    """Fetch the status and check that it has the expected shape."""
    async with session.get(f"API_BASE{status}", timeout=ClientTimeout(total=10)) as resp:
        resp.raise_for_status()
        data = await resp.json()
    return StatusResponse.model_validate(data)


class SeptaCoordinator(DataUpdateCoordinator[dict]):
    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        super().__init__(
            hass, _LOGGER, config_entry=entry, name=DOMAIN, update_interval=SCAN_INTERVAL
        )

    async def _async_update_data(self) -> dict:
        try:
            return await async_fetch_status(async_get_clientsession(self.hass))
        except (ClientError, TimeoutError, ValueError) as err:
            raise UpdateFailed(f"Error fetching SEPTA status: {err}") from err
