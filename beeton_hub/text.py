from homeassistant.components.text import TextEntity
from . import DOMAIN
from .entity_base import BeetonBaseEntity

async def async_setup_entry(hass, entry, async_add_entities):
    entry_id = entry.entry_id
    table = hass.data[DOMAIN][entry_id]
    entities = [BeetonTestText(e, entry_id) for e in table if e["platform"] == "text"]
    async_add_entities(entities)

class BeetonTestText(BeetonBaseEntity, TextEntity):
    def __init__(self, definition, entry_id):
        super().__init__(definition, entry_id)
        self._attr_native_value = ""

    async def async_set_value(self, value: str) -> None:
        self._attr_native_value = value
        self.async_write_ha_state()
