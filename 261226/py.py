from pathlib import Path
from tempfile import TemporaryDirectory
import json

def disable_service(
    input_path: str,
    service_name: str
) -> bool:
    updated = False
    with open(input_path, "r", encoding="utf-8") as fr:
        contents = json.load(fr)
        for content in contents:
            if content["name"] == service_name and content["enabled"] is True:
                content["enabled"] = False
                updated = True
    if updated:
        with open(input_path, "w", encoding="utf-8") as fw:
            json.dump(contents, fw, indent=4, ensure_ascii=False)
    return updated



with TemporaryDirectory() as tmp:
    src = Path(tmp) / "services.json"

    src.write_text("""
    [
        {"name": "auth", "enabled": true},
        {"name": "payment", "enabled": true},
        {"name": "notification", "enabled": false}
    ]
    """, encoding="utf-8")

    # Test 1
    print(disable_service(str(src), "payment"))
    # Expected: True

    print(json.loads(src.read_text(encoding="utf-8")))
    # Expected:
    # [
    #     {'name': 'auth', 'enabled': True},
    #     {'name': 'payment', 'enabled': False},
    #     {'name': 'notification', 'enabled': False}
    # ]

    # Test 2
    print(disable_service(str(src), "payment"))
    # Expected: False

    # Test 3
    print(disable_service(str(src), "unknown"))
    # Expected: False