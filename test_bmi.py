import lab2.bmi as bmi

def test_normal_weight():
    #arrange
    height = 1.53
    weight = 46
    #act
    result = bmi.calculate_bmi(height, weight)

    #ASSERT
    assert result == 0

def test_over_weight():
    #arrange
    height = 1.23
    weight = 65
    #act
    result = bmi.calculate_bmi(height, weight)
    #ASSERT
    assert result == 1

def test_under_weight():
    #arrange
    height = 1.8
    weight = 38
    #act
    result = bmi.calculate_bmi(height, weight)
    #ASSERT
    assert result == -1