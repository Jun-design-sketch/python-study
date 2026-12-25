import json
from pathlib import Path
from tempfile import TemporaryDirectory

def extract_enabled_services(
    input_path: str
) -> list[str]:
    with open(input_path, "r", encoding="utf-8") as f:
        contents = json.load(f)
        return [content["name"] for content in contents if content["enabled"]]

with TemporaryDirectory() as tmp:
    src = Path(tmp) / "services.json"

    # Test 1
    src.write_text("""
    [
        {"name": "auth", "enabled": true},
        {"name": "payment", "enabled": false},
        {"name": "notification", "enabled": true}
    ]
    """, encoding="utf-8")

    print(extract_enabled_services(str(src)))
    # Expected: ['auth', 'notification']

    # Test 2
    src.write_text("""
    [
        {"name": "auth", "enabled": false}
    ]
    """, encoding="utf-8")

    print(extract_enabled_services(str(src)))
    # Expected: []

    # Test 3
    src.write_text("[]", encoding="utf-8")

    print(extract_enabled_services(str(src)))
    # Expected: []