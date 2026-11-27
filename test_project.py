from project import get_numeric_data
from project import calculate_statistics
from project import calculate_correlation
from project import linear_regression
from project import load_data
import pytest
import math
def test_get_numeric_data():
    assert get_numeric_data([{'Name': 'Ahmed', 'Math': '15', 'Physics': '14', 'Statistics': '16'}, {'Name': 'Sara', 'Math': '18', 'Physics': '17', 'Statistics': '19'}],"Math")==([15,18],0)
    assert get_numeric_data([{'Name': 'Ahmed', 'Math': '15', 'Physics': '14', 'Statistics': '16'}, {'Name': 'Sara', 'Math': '18', 'Physics': '17', 'Statistics': 'absent'}],"Statistics")==([16],1)
    assert get_numeric_data([{'Name': 'Ahmed', 'Math': '15', 'Physics': 'absent', 'Statistics': '16'}, {'Name': 'Sara', 'Math': '18', 'Physics': 'absent', 'Statistics': '12'}],"Physics")==([],2)
def test_calculate_statistics():
     assert calculate_statistics([10, 20, 30, 40, 50])==(30,30,200,math.sqrt(200),50,10,40)
def test_calculate_statistics_single_value():
     assert calculate_statistics([15])==(15,15,0,0,15,15,0)     
def test_calculate_statistics_negative_values():
     assert calculate_statistics([-10, -5, 0, 5, 10])==(0, 0, 50, math.sqrt(50), 10, -10, 20) 
def test_calculate_correlation():
     assert calculate_correlation([10, 20, 30, 40, 50],[20, 40, 60, 80, 100])==pytest.approx(1)
     assert calculate_correlation([10, 20, 30, 40, 50],[100, 80, 60, 40, 20])==pytest.approx(-1)
     assert calculate_correlation([1, 2, 3],[1, 2, 1])==pytest.approx(0)
def test_correlation_constant():
     with pytest.raises(ValueError):
          calculate_correlation([7,7,7],[4,3,1])     
def test_correlation_invalid_length():
     with pytest.raises(ValueError):
          calculate_correlation([4,6],[5,8,9])      
def test_correlation_empty():
    with pytest.raises(ValueError):
        calculate_correlation([], [1, 2, 3])

    with pytest.raises(ValueError):
        calculate_correlation([1, 2, 3], [])    
def test_linear_regression():
     assert linear_regression( [1, 2, 3, 4, 5],[2, 4, 6, 8, 10])==pytest.approx((0,2))
     assert linear_regression( [1, 2, 3, 4, 5],[10, 8, 6, 4, 2])==pytest.approx((12,-2))                  
def test_linear_regression_constant():
     with pytest.raises(ValueError):
          linear_regression([7,7,7],[4,3,1])     
def test_linear_regression_invalid_length():
     with pytest.raises(ValueError):
          linear_regression([4,6],[5,8,9])      
def test_linear_regression_empty():
    with pytest.raises(ValueError):
        linear_regression([], [1, 2, 3])

    with pytest.raises(ValueError):
        linear_regression([1, 2, 3], [])    
def test_calculate_statistics_invalid():
     with pytest.raises(ValueError):
          calculate_statistics([1,4,"hello"])    
def test_calculate_statistics_empty():
     with pytest.raises(ValueError):
          calculate_statistics([])       
def test_calculate_statistics_bool():
     with pytest.raises(ValueError):
          calculate_statistics([1,6,True])
def test_calculate_statistics_nan():
     with pytest.raises(ValueError):
          calculate_statistics([1,6,float("nan")])     
def test_calculate_statistics_inf():
     with pytest.raises(ValueError):
          calculate_statistics([1,6,float("inf")])  
def test_calculate_statistics_negative_inf():
     with pytest.raises(ValueError):
          calculate_statistics([1,6,float("-inf")]) 
def test_calculate_correlation_invalid():
     with pytest.raises(ValueError):
          calculate_correlation([1, 2, "hello"], [3, 4, 5])
def test_calculate_correlation_empty():
     with pytest.raises(ValueError):
          calculate_correlation([1, 2, 6], [])
     with pytest.raises(ValueError):
       calculate_correlation([], [3, 4, 5])   
def test_calculate_correlation_bool():
     with pytest.raises(ValueError):
          calculate_correlation([1, 2, True], [3, 4, 5])
def test_calculate_correlation_nan():
     with pytest.raises(ValueError):
          calculate_correlation([1, 2, float("nan")], [3, 4, 5])                                                                                    
def test_calculate_correlation_inf():
     with pytest.raises(ValueError):
          calculate_correlation([1, 2,float("inf")], [3, 4, 5])
def test_calculate_correlation_negative_inf():
     with pytest.raises(ValueError):
          calculate_correlation([1, 2,float("-inf")], [3, 4, 5])    

def test_linear_regression_invalid():
    with pytest.raises(ValueError):
        linear_regression([1, 2, "hello"], [3, 4, 5])

    with pytest.raises(ValueError):
        linear_regression([1, 2, 3], [3, 4, "hello"])


def test_linear_regression_bool():
    with pytest.raises(ValueError):
        linear_regression([1, 2, True], [3, 4, 5])

    with pytest.raises(ValueError):
        linear_regression([1, 2, 3], [3, 4, False])


def test_linear_regression_nan():
    with pytest.raises(ValueError):
        linear_regression([1, 2, float("nan")], [3, 4, 5])

    with pytest.raises(ValueError):
        linear_regression([1, 2, 3], [3, 4, float("nan")])


def test_linear_regression_inf():
    with pytest.raises(ValueError):
        linear_regression([1, 2, float("inf")], [3, 4, 5])

    with pytest.raises(ValueError):
        linear_regression([1, 2, 3], [3, 4, float("inf")])


def test_linear_regression_negative_inf():
    with pytest.raises(ValueError):
        linear_regression([1, 2, float("-inf")], [3, 4, 5])

    with pytest.raises(ValueError):
        linear_regression([1, 2, 3], [3, 4, float("-inf")])
def test_get_numeric_data_missing_column():
    rows = [
        {"Math": "15"},
        {"Math": "20"}
    ]

    with pytest.raises(KeyError):
        get_numeric_data(rows, "Physics")


def test_get_numeric_data_empty_values():
    rows = [
        {"Math": "15"},
        {"Math": ""},
        {"Math": "20"}
    ]

    numbers, invalid_count = get_numeric_data(rows, "Math")

    assert numbers == [15.0, 20.0]
    assert invalid_count == 1


def test_get_numeric_data_text_values():
    rows = [
        {"Math": "15"},
        {"Math": "hello"},
        {"Math": "20"}
    ]

    numbers, invalid_count = get_numeric_data(rows, "Math")

    assert numbers == [15.0, 20.0]
    assert invalid_count == 1


def test_get_numeric_data_nan():
    rows = [
        {"Math": "15"},
        {"Math": "nan"},
        {"Math": "20"}
    ]

    numbers, invalid_count = get_numeric_data(rows, "Math")

    assert numbers == [15.0, 20.0]
    assert invalid_count == 1


def test_get_numeric_data_infinity():
    rows = [
        {"Math": "15"},
        {"Math": "inf"},
        {"Math": "20"}
    ]

    numbers, invalid_count = get_numeric_data(rows, "Math")

    assert numbers == [15.0, 20.0]
    assert invalid_count == 1        
def test_load_data(tmp_path):
    file = tmp_path / "data.csv"
    file.write_text("Name,Math\nAli,15\nSara,18\n")

    rows = load_data(file)

    assert len(rows) == 2
    assert rows[0]["Name"] == "Ali"
    assert rows[0]["Math"] == "15"


def test_load_data_empty(tmp_path):
    file = tmp_path / "empty.csv"
    file.write_text("Name,Math\n")

    assert load_data(file) == []


def test_load_data_missing():
    with pytest.raises(FileNotFoundError):
        load_data("missing.csv")
