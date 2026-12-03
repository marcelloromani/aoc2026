import pytest

from main import three_least_common_ids
from main import three_most_common_ids

day_01_sample_input = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


class TestMostCommonIds:

    def test_find_three_most_common_ids(self):
        expected = [
            43,
            57,
            76,
        ]
        actual = three_most_common_ids(day_01_sample_input)
        assert actual == expected

    def test_empty_list(self):
        assert three_most_common_ids([]) == []

    @pytest.mark.parametrize("element", [-10, 0, 1, 8])
    def test_one_element(self, element):
        assert three_most_common_ids([element]) == [element]

    def test_two_elements_unequal(self):
        assert three_most_common_ids([-1, 10]) == [-1, 10]

    @pytest.mark.parametrize("element", [1, 0, -6])
    def test_two_elements_equal(self, element):
        ids = [
            element,
            element,
        ]
        assert three_most_common_ids(ids) == [element]


class TestLeastCommonIds:
    def test_find_three_least_common_ids(self):
        expected = [
            45,
            55,
            78,
        ]
        actual = three_least_common_ids(day_01_sample_input)
        assert actual == expected
