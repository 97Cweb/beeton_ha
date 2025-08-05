from homeassistant.components.switch import SwitchEntity
from . import DOMAIN
from .entity_base import BeetonBaseEntity

async def async_setup_entry(hass, entry, async_add_entities):
    entry_id = entry.entry_id
    table = hass.data[DOMAIN][entry_id]
    entities = [BeetonTestSwitch(e, entry_id) for e in table if e["platform"] == "switch"]
    async_add_entities(entities)

class BeetonTestSwitch(BeetonBaseEntity, SwitchEntity):
    def __init__(self, definition, entry_id):
        super().__init__(definition, entry_id)
        self._attr_is_on = False

    async def async_turn_on(self, **kwargs):
        self._attr_is_on = True
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs):
        self._attr_is_on = False
        self.async_write_ha_state()
