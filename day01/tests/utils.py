from pathlib import Path


def path_of_test_file(file_name: str) -> Path:
    return Path(__file__).parent / file_name
