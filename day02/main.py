from constants import PATTERN
from constants import PUZZLE_INPUT
from robot import Robot


def execute_program(program: str) -> int:
    full_pattern = PATTERN

    position: int = 0
    travelled: int = 0
    ip: int = 0  # instruction pointer
    while ip < len(program):
        instruction = program[ip]  # character to find

        if full_pattern[position] == instruction:
            position += 1
            travelled += 1

            if position >= len(full_pattern):
                full_pattern = f"{full_pattern}{PATTERN}"
            continue

        while full_pattern[position] != instruction:
            position += 1
            travelled += 1

            if position >= len(full_pattern):
                full_pattern = f"{full_pattern}{PATTERN}"

        ip += 1

    return travelled


def instruction_count(program: str) -> dict[str, int]:
    if len(program) == 0:
        return {}

    seen = {}
    for i in program:
        if i not in seen:
            seen[i] = 1
        else:
            seen[i] += 1

    return seen


def optimize_program(program: str) -> str:
    ic = instruction_count(program)
    ip = 0  # instruction pointer
    result = ""
    robot = Robot()
    while ip < len(program):
        # select which instruction would give us the longest distance at this point
        distance = {}
        for instruction in list(ic.keys()):
            distance[instruction] = robot.evaluate_instruction(instruction)
        chosen = longest_distance_instruction(distance)

        # add the chosen instruction to the rearranged program
        result += chosen

        # actually make the move
        robot.execute_program(chosen)

        # remove the instruction from the pool
        ic[chosen] -= 1
        if ic[chosen] == 0:
            del ic[chosen]

        # next position in the program
        ip += 1

    return result


def longest_distance_instruction(d: dict[str, int]) -> str:
    s = sorted(d.items(), key=lambda x: x[1], reverse=True)
    return s[0][0]


def main():
    t = execute_program(PUZZLE_INPUT)
    print(t)
    o = optimize_program(PUZZLE_INPUT)
    t = execute_program(o)
    print(t)


if __name__ == "__main__":
    main()
