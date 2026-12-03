from pathlib import Path


def read_int_list(file: Path) -> list[int]:
    return [int(x) for x in Path(file).read_text().split("\n") if x.strip() != ""]


def three_most_common_ids(elements: list[int]) -> list[int]:
    seen_count = {}
    for el in elements:
        seen_count[el] = seen_count.get(el, 0) + 1

    by_count = sorted(seen_count.items(), key=lambda x: x[1], reverse=True)
    return sorted([x[0] for x in by_count[:3]])


def three_least_common_ids(elements: list[int]) -> list[int]:
    seen_count = {}
    for el in elements:
        seen_count[el] = seen_count.get(el, 0) + 1

    by_count = sorted(seen_count.items(), key=lambda x: x[1], reverse=False)
    return sorted([x[0] for x in by_count[:3]])


def main():
    puzzle_input = read_int_list(Path("input.txt"))
    mc_ids = three_most_common_ids(puzzle_input)
    lc_ids = three_least_common_ids(puzzle_input)

    print("Most common IDs, first * second * third")
    print(mc_ids[0] * mc_ids[1] * mc_ids[2])

    print("Least common IDs, first * second * third")
    print(lc_ids[0] * lc_ids[1] * lc_ids[2])


if __name__ == "__main__":
    main()
