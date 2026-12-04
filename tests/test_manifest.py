"""The manifest must be valid JSON: HACS parses it on every install/update."""
import json
from pathlib import Path

MANIFEST = Path(__file__).parent.parent / "custom_components" / "snmp_switch" / "manifest.json"


def test_manifest_is_valid_json_without_conflict_markers():
    text = MANIFEST.read_text()
    for marker in ("<<<<<<<", "=======", ">>>>>>>"):
        assert marker not in text
    assert json.loads(text)["domain"] == "snmp_switch"
