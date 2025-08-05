from homeassistant.helpers.entity import Entity
from . import DOMAIN
import logging

_LOGGER = logging.getLogger(__name__)

class BeetonBaseEntity(Entity):
    """Base for all Beeton entities tied to the Beeton Hub config entry."""

    def __init__(self, definition, entry_id):
        super().__init__()  # Initialize HA's Entity base
        self._def = definition
        self._entry_id = entry_id
        self._state = None

        # Critical: unique_id for HA entity registry & device linking
        self._attr_unique_id = (
            f"{self._def['thing']}_{self._def['instance_id']}_{self._def['action_id']}"
        )

    @property
    def name(self):
        """Entity display name."""
        return f"{self._def['thing']} {self._def['instance_id']} {self._def['action']}"

    @property
    def device_info(self):
        """
        Device info so HA groups entities into the same device.

        - identifiers: unique tuple for the device
        - via_device: tuple linking this device to the hub
        """
        identifiers = {(DOMAIN, f"{self._def['thing']}_{self._def['instance_id']}")}
        info = {
            "identifiers": identifiers,
            "name": f"{self._def['thing']} {self._def['instance_id']}",
            "manufacturer": "Beeton",
            "model": self._def["thing"].capitalize(),
            "via_device": (DOMAIN, "beeton_hub"),  # must match hub identifiers in __init__.py
        }
        _LOGGER.debug("[Beeton Hub] device_info for %s = %s", self._attr_unique_id, info)
        return info
