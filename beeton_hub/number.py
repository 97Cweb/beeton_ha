from homeassistant.components.number import NumberEntity
from . import DOMAIN
from .entity_base import BeetonBaseEntity

async def async_setup_entry(hass, entry, async_add_entities):
    entry_id = entry.entry_id
    table = hass.data[DOMAIN][entry_id]
    entities = [BeetonTestNumber(e, entry_id) for e in table if e["platform"] == "number"]
    async_add_entities(entities)

class BeetonTestNumber(BeetonBaseEntity, NumberEntity):
    def __init__(self, definition, entry_id):
        super().__init__(definition, entry_id)
        self._attr_native_value = definition.get("min", 0)
        self._attr_native_min_value = definition.get("min", 0)
        self._attr_native_max_value = definition.get("max", 100)
        self._attr_native_step = definition.get("step", 1)

    async def async_set_native_value(self, value: float) -> None:
        self._attr_native_value = value
        self.async_write_ha_state()
