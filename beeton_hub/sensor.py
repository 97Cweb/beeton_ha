import asyncio
import random
from homeassistant.components.sensor import SensorEntity
from . import DOMAIN
from .entity_base import BeetonBaseEntity

async def async_setup_entry(hass, entry, async_add_entities):
    entry_id = entry.entry_id
    table = hass.data[DOMAIN][entry_id]
    entities = [BeetonTestSensor(e, entry_id) for e in table if e["platform"] == "sensor"]
    async_add_entities(entities)
    for ent in entities:
        hass.loop.create_task(ent.updater())

class BeetonTestSensor(BeetonBaseEntity, SensorEntity):
    def __init__(self, definition, entry_id):
        super().__init__(definition, entry_id)
        self._attr_native_value = None

    async def updater(self):
        while True:
            await asyncio.sleep(5)
            self._attr_native_value = random.randint(0, 100)
            self.async_write_ha_state()
