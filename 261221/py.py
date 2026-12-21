from pathlib import Path
from tempfile import TemporaryDirectory
from json import dumps

def find_image_files(
    directory: str
) -> list[str]:
    l = []
    cond = [".jpg", ".jpeg", ".png", ".heic"]
    p = Path(directory)
    for path in p.iterdir():
        if path.suffix.lower() in cond:
            l.append(str(path))
    return dumps(l, indent=4, default=str)

with TemporaryDirectory() as tmp:
    directory = Path(tmp)

    for name in [
        "photo.HEIC",
        "sample.jpg",
        "icon.PNG",
        "report.pdf",
        "memo.txt"
    ]:
        (directory / name).touch()

    (directory / "folder.jpg").mkdir()

    print(find_image_files(tmp))
    # Expected:
    # ['icon.PNG', 'photo.HEIC', 'sample.jpg']


    (directory / "folder.jpg" / "nested.png").touch()
    print(find_image_files(tmp))
    # Expected:
    # ['icon.PNG', 'photo.HEIC', 'sample.jpg']

    empty = directory / "empty"
    empty.mkdir()
    print(find_image_files(str(empty)))
    # Expected: []