"""Read the three experiment profiles once when the local server starts."""
from pathlib import Path

PLAN_FIELDS = {
    "short_term": "cash_plan",
    "reciprocal": "partner_plan",
    "cunning_experimenter": "experiment_plan",
}


def load_profile(path: Path) -> dict[str, str]:
    sections = {}
    for block in path.read_text(encoding="utf-8").split("\n## ")[1:]:
        heading, _, body = block.partition("\n")
        if heading in sections or not body.strip():
            raise ValueError(f"{path}: duplicate or empty section {heading!r}")
        sections[heading] = " ".join(body.split())
    if set(sections) != {"Role", "Planning", "Reflection"}:
        raise ValueError(f"{path}: expected Role, Planning and Reflection sections")
    return sections


PROFILE_TEXT = {
    name: load_profile(Path(__file__).with_name("profiles") / f"{name}.md")
    for name in PLAN_FIELDS
}
