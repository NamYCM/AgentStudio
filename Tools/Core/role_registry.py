"""Role metadata; never opens worker instructions."""
ROLES = {
    "studio.orchestrator": ("Orchestrator", False),
    "production.project-manager": ("Project-Manager", False),
    "production.producer": ("Production", True),
    "design.game-design": ("Game-Design", True),
    "art": ("Art", True),
    "engineering": ("Engineering", True),
    "audio": ("Audio", True),
    "narrative": ("Narrative", True),
    "qa": ("QA", True),
    "release": ("Release", True),
}


def role_id(value):
    normalized = str(value).lower().replace(" ", "-")
    aliases = {"pm": "production.project-manager", "gd": "design.game-design",
               "art/ux": "art", "engineer": "engineering", "producer": "production.producer"}
    if normalized in aliases:
        return aliases[normalized]
    for key, (name, _) in ROLES.items():
        if normalized in (key, name.lower()):
            return key
    raise ValueError("Unknown role: " + str(value))
