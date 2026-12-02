from pathlib import Path


def read_int_list_from_file(file: Path) -> list[int]:
    return [int(x) for x in Path(file).read_text().split("\n") if x.strip() != ""]
