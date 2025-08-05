import asyncio
import random
from homeassistant.components.binary_sensor import BinarySensorEntity
from . import DOMAIN
from .entity_base import BeetonBaseEntity

async def async_setup_entry(hass, entry, async_add_entities):
    entry_id = entry.entry_id
    table = hass.data[DOMAIN][entry_id]
    entities = [BeetonTestBinarySensor(e, entry_id) for e in table if e["platform"] == "binary_sensor"]
    async_add_entities(entities)
    for ent in entities:
        hass.loop.create_task(ent.updater())

class BeetonTestBinarySensor(BeetonBaseEntity, BinarySensorEntity):
    def __init__(self, definition, entry_id):
        super().__init__(definition, entry_id)
        self._attr_is_on = False

    async def updater(self):
        while True:
            await asyncio.sleep(5)
            self._attr_is_on = random.choice([True, False])
            self.async_write_ha_state()
