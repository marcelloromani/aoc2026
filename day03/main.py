from pathlib import Path

from board_loader import BoardLoader


def main():
    file = Path(__file__).parent / "input.txt"
    b = BoardLoader.load_board(file)
    print(b.count_squares())


if __name__ == "__main__":
    main()
