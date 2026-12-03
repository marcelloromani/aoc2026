import pytest

from main import execute_program


def test_empty_program():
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
def test_single_instruction(testcase):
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
def test_sample_programs(testcase):
    program, expected = testcase
    travelled = execute_program(program)
    assert travelled == expected
