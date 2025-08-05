import logging
from homeassistant.helpers import device_registry as dr
from .util import async_load_csv, build_entity_table

_LOGGER = logging.getLogger(__name__)

DOMAIN = "beeton_hub"
CSV_FOLDER = "beeton_data"
CSV_THINGS = "all_things.csv"
CSV_ACTIONS = "all_actions.csv"
CSV_DEFINE = "define_this.csv"

PLATFORMS = ["sensor", "binary_sensor", "switch", "number", "text"]

async def async_setup(hass, config):
    """Set up Beeton Hub from YAML (unused)."""
    return True

async def async_setup_entry(hass, entry):
    """Set up Beeton Hub from a config entry."""
    things = await async_load_csv(hass, hass.config.path(CSV_FOLDER, CSV_THINGS))
    actions = await async_load_csv(hass, hass.config.path(CSV_FOLDER, CSV_ACTIONS))
    devices = await async_load_csv(hass, hass.config.path(CSV_FOLDER, CSV_DEFINE))

    entity_table = build_entity_table(things, actions, devices)
    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = entity_table

    # Create hub device in the registry
    device_registry = dr.async_get(hass)
    device_registry.async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers={(DOMAIN, "beeton_hub")},
        manufacturer="Beeton",
        name="Beeton Hub",
        model="Beeton Hub",
    )

    # Debug log
    _LOGGER.info("[Beeton Hub] Parsed %d devices from CSV", len(devices))
    for dev in devices:
        dev_entities = [
            e for e in entity_table
            if e["thing"] == dev["thing"] and e["instance_id"] == dev["id"]
        ]
        ent_summary = ", ".join(f"{e['action']}({e['platform']})" for e in dev_entities)
        _LOGGER.info(
            "[Beeton Hub] Device: %s %s -> %s",
            dev["thing"], dev["id"], ent_summary
        )

    # Forward setup to each platform
    hass.async_create_task(
        hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    )

    return True

async def async_unload_entry(hass, entry):
    """Unload a config entry."""
    unload_ok = all(
        await hass.config_entries.async_forward_entry_unload(entry, platform)
        for platform in PLATFORMS
    )
    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id)
    return unload_ok
