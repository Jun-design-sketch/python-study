from pathlib import Path

def extract_file_info(
    paths: list[str]
) -> list[dict]:
    l = []
    for each in paths:
        path = Path(each)
        l.append({
        "name" : path.name,
        "stem" : path.stem,
        "extension" : path.suffix.lower()
        })
    return l

print(extract_file_info([
    "/downloads/photo.HEIC",
    "/documents/report.pdf"
]))