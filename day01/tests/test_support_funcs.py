from main import read_int_list
from tests.utils import path_of_test_file


class TestReadIntListFromFile:

    def test_read_list(self):
        expected = [
            33,
            23,
            0,
            -55,
        ]
        actual = read_int_list(path_of_test_file("test_int_list.txt"))
        assert actual == expected
