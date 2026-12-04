from constants import PATTERN


class Robot:
    def __init__(self):
        self.position: int = 0
        self.travelled: int = 0
        self.full_pattern: str = PATTERN

    def reset(self):
        self.position = 0
        self.travelled = 0
        self.full_pattern = PATTERN

    def evaluate_instruction(self, instruction: str) -> int:
        if len(instruction) != 1:
            raise ValueError("instruction must be a single character")

        if instruction not in PATTERN:
            raise ValueError("instruction must be one of the PATTERN characters")

        position: int = self.position
        travelled: int = 0
        full_pattern: str = self.full_pattern

        if full_pattern[self.position] == instruction:
            position += 1
            travelled += 1

            if position >= len(full_pattern):
                full_pattern = f"{full_pattern}{PATTERN}"

        while full_pattern[position] != instruction:
            position += 1
            travelled += 1

            if position >= len(full_pattern):
                full_pattern = f"{full_pattern}{PATTERN}"

        return travelled


    def execute_program(self, program: str) -> int:
        ip: int = 0  # instruction pointer
        while ip < len(program):
            instruction = program[ip]  # character to find

            if self.full_pattern[self.position] == instruction:
                self.position += 1
                self.travelled += 1

                if self.position >= len(self.full_pattern):
                    self.full_pattern = f"{self.full_pattern}{PATTERN}"
                continue

            while self.full_pattern[self.position] != instruction:
                self.position += 1
                self.travelled += 1

                if self.position >= len(self.full_pattern):
                    self.full_pattern = f"{self.full_pattern}{PATTERN}"

            ip += 1

        return self.travelled
