from aiohttp import ClientError

from homeassistant.config_entries import ConfigFlow
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import DOMAIN
from .coordinator import async_fetch_status


class SeptaConfigFlow(ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            try:
                await async_fetch_status(async_get_clientsession(self.hass))
            except (ClientError, TimeoutError, ValueError):
                errors["base"] = "cannot_connect"
            else:
                return self.async_create_entry(title="SEPTA Status", data={})
        return self.async_show_form(step_id="user", errors=errors)
