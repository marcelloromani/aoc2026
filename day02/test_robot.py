import pytest

from main import execute_program
from main import instruction_count
from main import longest_distance_instruction
from main import optimize_program
from robot import Robot


class TestMoveRobot:

    def test_empty_program(self):
        program = ""
        travelled = execute_program(program)
        assert travelled == 0

    @pytest.mark.parametrize("testcase", [
        ("r", 6),
        ("o", 1),
        ("y", 2),
        ("g", 3),
        ("b", 4),
        ("v", 5),
    ])
    def test_single_instruction(self, testcase):
        program, expected = testcase
        travelled = execute_program(program)
        assert travelled == expected

    @pytest.mark.parametrize("testcase", [
        ("ob", 4),
        ("obb", 10),
        ("obbv", 11),
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("v", 5),
        ("vv", 11),
        ("vvv", 17),
        ("vvvv", 23),
        ("vvvvv", 29),
        ("vvvvvv", 35),
    ])
    def test_sample_programs(self, testcase):
        program, expected = testcase
        travelled = execute_program(program)
        assert travelled == expected


class TestOptimizeProgram:

    def test_rearrange_program(self):
        program = "vrvbvg"
        rearranged = "rvvvbg"
        new_distance = 33
        actual_rearranged = optimize_program(program)
        assert actual_rearranged == rearranged
        assert execute_program(actual_rearranged) == new_distance

    def test_rearrange_program_2(self):
        program = "groovyyoyo"
        new_distance = 55
        rearranged = optimize_program(program)
        assert execute_program(rearranged) == new_distance

    def test_rearrange_program_3(self):
        program = "roygbvroygbvroygbv"
        new_distance = 103
        rearranged = optimize_program(program)
        assert execute_program(rearranged) == new_distance

    @pytest.mark.parametrize("testcase", [
        ("", {}),
        ("r", {"r": 1}),
        ("rr", {"r": 2}),
        ("rvr", {"r": 2, "v": 1}),
        ("rybryb", {"r": 2, "y": 2, "b": 2}),
    ])
    def test_extract_instruction_count(self, testcase):
        program, expected = testcase
        assert instruction_count(program) == expected


class TestRobot:

    @pytest.mark.parametrize("testcase", [
        ("r", 6),
        ("y", 2),
        ("b", 4),
    ])
    def test_travel_first_instruction(self, testcase):
        robot = Robot()
        instruction, distance = testcase
        assert robot.execute_program(instruction) == distance

    def test_travel_rr(self):
        robot = Robot()
        assert robot.execute_program("r") == 6
        assert robot.execute_program("r") == 12

    def test_travel_ry(self):
        robot = Robot()
        assert robot.execute_program("r") == 6
        assert robot.execute_program("y") == 8

    def test_evaluate_travel_rr(self):
        robot = Robot()
        assert robot.execute_program("r") == 6
        assert robot.evaluate_instruction("r") == 6

    def test_evaluate_ry(self):
        robot = Robot()
        assert robot.execute_program("r") == 6
        assert robot.evaluate_instruction("y") == 2


class TestDictUtils:

    def test_longest_distance_instruction(self):
        d = {
            "a": 1,
            "b": 4,
            "c": 2,
        }
        s = longest_distance_instruction(d)
        assert s == "b"
