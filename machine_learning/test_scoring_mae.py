from machine_learning.scoring_functions import mae


def test_mae():
    assert mae([2, 5], [1, 2]) == 2
