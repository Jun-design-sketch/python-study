from pathlib import Path
from tempfile import TemporaryDirectory

def extract_error_logs(
    input_path: str,
    output_path: str
) -> int:
    r = Path(input_path).read_text(encoding="UTF8")
    if input_path == "":
        return 0
    if not r.strip():
        return 0

    l = []
    for line in r.split("\n"):
        if line.startswith("ERROR"):
            l.append(line)

    w = Path(output_path).write_text("\n".join(l), encoding="UTF8")
    return len(l)

with TemporaryDirectory() as tmp:
    src = Path(tmp) / "server.log"
    dst = Path(tmp) / "error.log"

    # Test 1
    src.write_text(
        "INFO Server started\n"
        "ERROR Connection failed\n"
        "WARN High memory usage\n"
        "ERROR Request timeout",
        encoding="utf-8"
    )
    print(extract_error_logs(str(src), str(dst)))
    # Expected: 2

    print(dst.read_text(encoding="utf-8"))
    # Expected:
    # ERROR Connection failed
    # ERROR Request timeout

    # Test 2
    src.write_text("INFO Server started", encoding="utf-8")

    print(extract_error_logs(str(src), str(dst)))
    # Expected: 0

    print(repr(dst.read_text(encoding="utf-8")))
    # Expected: ''

    # Test 3
    src.write_text("", encoding="utf-8")

    print(extract_error_logs(str(src), str(dst)))
    # Expected: 0