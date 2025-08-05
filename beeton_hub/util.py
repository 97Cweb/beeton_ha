import csv

ENTITY_MAP = {
    ("bool", "read"): "binary_sensor",
    ("bool", "write"): "switch",
    ("number", "read"): "sensor",
    ("number", "write"): "number",
    ("string", "read"): "sensor",
    ("string", "write"): "text",
}

async def async_load_csv(hass, path):
    """Async-safe CSV loader."""
    def _read_csv():
        with open(path, newline="") as f:
            return [row for row in csv.DictReader(f)]
    return await hass.async_add_executor_job(_read_csv)

def build_entity_table(things, actions, devices):
    """Return a flat list of entity definitions for HA."""
    table = []
    thing_map = {row["name"]: row["id"] for row in things}

    for dev in devices:
        thing_name = dev["thing"]
        inst_id = dev["id"]

        if thing_name not in thing_map:
            continue

        for action in actions:
            if action["thing"] != thing_name:
                continue

            key = (action["type"], action["direction"])
            if key not in ENTITY_MAP:
                continue

            entry = {
                "thing": thing_name,
                "instance_id": inst_id,
                "action": action["action"],
                "action_id": action["action_id"],
                "type": action["type"],
                "direction": action["direction"],
                "platform": ENTITY_MAP[key],
            }

            # If this is a number, store optional min/max/step from CSV
            if action["type"] == "number":
                entry["min"] = float(action.get("min", 0) or 0)
                entry["max"] = float(action.get("max", 100) or 100)
                entry["step"] = float(action.get("step", 1) or 1)

            table.append(entry)

    return table
