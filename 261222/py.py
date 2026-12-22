from pathlib import Path

# pathlib.Path.with_name()
# 親ディレクトリを維持したまま、ファイル名を変更した新しいPathオブジェクトを返す
# 実際のファイル名は変更しない
def build_backup_paths(
    paths: list[str]
) -> list[str]:
    l = []
    for element in paths:
        base = Path(element)
        suff = base.suffix
        stem = base.stem
        file_name = f"{stem}_backup{suff}" # f-string
        l.append(str(base.with_name(file_name)))
    return l

print(build_backup_paths([
    "/documents/report.pdf",
    "/downloads/photo.HEIC"
]))
# Expected:
# [
#     '/documents/report_backup.pdf',
#     '/downloads/photo_backup.HEIC'
# ]

print(build_backup_paths([
    "/documents/README"
]))
# Expected:
# ['/documents/README_backup']

print(build_backup_paths([
    "/logs/archive.tar.gz"
]))
# Expected:
# ['/logs/archive.tar_backup.gz']

print(build_backup_paths([]))
# Expected: []