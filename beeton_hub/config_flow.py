from __future__ import annotations

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.core import HomeAssistant
from . import DOMAIN

class BeetonHubConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Beeton Hub."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            return self.async_create_entry(title="Beeton Hub", data={})

        data_schema = vol.Schema({})
        return self.async_show_form(step_id="user", data_schema=data_schema, errors=errors)
