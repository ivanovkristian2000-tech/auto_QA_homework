import pytest


class SimpleMath:

    def square(self, x):
        return x * x

    def cube(self, x):
        return x * x * x



@pytest.fixture
def simplemath():
    return SimpleMath()



def test_square(simplemath):
    assert simplemath.square(2) == 4

def test_cube(simplemath):
    assert simplemath.cube(-3) == -27
