import pytest

def test_equal_or_not_equal():
    assert 3 == 3
    assert 3 != 4


def test_is_instance():
    assert isinstance('this is a string',str)
    assert not isinstance('10',int)

def test_boolean():
    validate =True
    assert validate is True
    assert ('hello' == 'world') is False

def test_type():
    assert type(10) is int
    assert type(10.5) is float
    assert type('hello') is str

def test_grater_and_less_than():
    assert 5 > 3
    assert 3 < 5

def test_list():
    num_list = [1,2,3,4,5]
    any_list = [False,False]
    assert 1 in  num_list
    assert 7 not in num_list
    assert all(num_list)
    assert not any(any_list)


class Student:
    def __init__(self,name:str,last_name:str,major:str,year:int):
        self.name = name
        self.last_name = last_name
        self.year = year
        self.major = major


@pytest.fixture
def student():
    return Student('Juan','Perez','cs',3)
    
def test_person_init(student):
    # student = Student('Juan','Perez','cs',3)
    assert student.name == 'Juan'
    assert student.last_name == 'Perez'
    assert student.year == 3
    assert student.major == 'cs'
    assert student.name is not None

