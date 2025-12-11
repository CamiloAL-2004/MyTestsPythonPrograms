import numpy as np
import pytest
from csv_to_matrix import from_file

def test_from_file_normal_WATTTrue():
    # Act     
    result = from_file('myweights.txt')[1]

    # Arrange 
    expected = np.array([[0.,         0.,         0.,         1.33333333],
                [0.,         0.,         3.,         0.        ],
                [0.,         3.,         0.,         1.39534884],
                [1.33333333, 0.,         1.39534884, 0.        ]])

    # Assert 
    assert np.allclose(result, expected)

def test_from_file_normal_WATTFalse():    
    # Act     
    result = from_file('myweights.txt', weights_are_travel_times=False)[1]

    # Arrange 
    expected = np.array([[0.,  0.,  0., 45.],
                         [0.,  0., 20.,  0.],
                         [0., 20., 0., 43.],
                         [45.,  0., 43.,  0.]])
    # Assert 
    assert np.allclose(result, expected)

def test_from_file_1D():
    with pytest.raises(ValueError, match="Cannot have a negative connection or non-zero connections between stations"):
        from_file('myweights1D.txt')

def test_from_file_1D_negative():
    with pytest.raises(ValueError, match="Cannot have a negative connection or non-zero connections between stations"):
        from_file('myweights1Dnegative.txt', weights_are_travel_times=False)

def test_from_file_2D():
    with pytest.raises(ValueError, match="Cannot have a negative connection or non-zero connections between stations"):
        from_file('myweights2D.txt', weights_are_travel_times=False)

def test_from_file_2D_bad_diagonals():
    with pytest.raises(ValueError, match="Cannot have a negative connection or non-zero connections between stations"):
        from_file('myweights2DBadDiagonals.txt', weights_are_travel_times=False)

def test_from_file_negative_edges():
    with pytest.raises(ValueError, match="Stations are only represented by non-negative numbers"):
        from_file('myweightNegEdges.txt', weights_are_travel_times=False)

def test_from_file_negative_weight():
    with pytest.raises(ValueError, match="Cannot have a negative connection or non-zero connections between stations"):
        from_file('myweightNegWeight.txt', weights_are_travel_times=False)
