import pytest

def add(a: int, b: int) -> int:
  return a + b

def test_add_simple():
  assert add(2, 3) == 5

def test_add_negative():
  assert add(-1, 1) == 0

@pytest.mark.parametrize("a, b, expected", [(0, 0, 0), (1, 2, 3), [10, -4, 6]])
def test_add_many(a, b, expected):
  assert add(a, b) == expected

def test_divide_by_zero_raises():
  with pytest.raises(ZeroDivisionError):
    1 / 0

def test_tmp_path_id_fresh(tmp_path):
  f = tmp_path / 'x.txt'
  f.write_text("hi", encoding='utf-8')
  assert f.read_text(encoding='utf-8') == "hi"

def test_this_one_fails_on_purpose():
  assert add(2, 2) == 5