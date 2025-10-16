import pytest
from collections import Counter
import random
from swap import swap

def assert_multiset_equal(a, b):
    assert Counter(a) == Counter(b)

def test_swap_normal():
    a = [1, 2, 3, 4]
    before = a.copy()
    swap(a, 1, 3)
    assert a == [1, 4, 3, 2]
    assert len(a) == len(before)
    assert_multiset_equal(a, before)

def test_swap_same_index_does_nothing():
    a = [5, 6, 7]
    before = a.copy()
    swap(a, 2, 2)
    assert a == before

def test_swap_first_and_last():
    a = [9, 8, 7, 6]
    before = a.copy()
    swap(a, 0, len(a) - 1)
    assert a[0] == 6
    assert a[-1] == 9
    assert_multiset_equal(a, before)

def test_swap_with_duplicates():
    a = [1, 2, 2, 3]
    before = a.copy()
    swap(a, 1, 2)  # 交换相同值的不同位置
    assert_multiset_equal(a, before)

def test_swap_none_raises_typeerror():
    a = None
    with pytest.raises(TypeError):
        swap(a, 0, 1)

def test_swap_index_out_of_range_raises_indexerror():
    a = [1, 2, 3]
    # 负索引在 Python 中是允许的（从末尾索引），但如果超出范围会报 IndexError
    with pytest.raises(IndexError):
        swap(a, -4, 1)
    with pytest.raises(IndexError):
        swap(a, 0, 3)

def test_invariant_sum_unchanged():
    a = [1, 2, 3, 4, 5]
    s = sum(a)
    before = a.copy()
    swap(a, 1, 4)
    assert sum(a) == s
    assert_multiset_equal(a, before)

@pytest.mark.parametrize("i,j", [(0, 0), (0, 1), (1, 0)])
def test_param_swaps(i, j):
    a = [10, 20]
    before = a.copy()
    swap(a, i, j)
    assert len(a) == len(before)
    assert_multiset_equal(a, before)

def test_randomized_small_arrays():
    # 随机化测试若干次，检查 multiset 不变与 i==j 时数组不变
    for _ in range(200):
        n = random.randint(0, 10)
        a = [random.randint(-5, 5) for _ in range(n)]
        before = a.copy()
        if n == 0:
            # 空数组对任何索引都应抛出 IndexError
            with pytest.raises(IndexError):
                swap(a, 0, 0)
            continue
        i = random.randrange(n)
        j = random.randrange(n)
        swap(a, i, j)
        assert_multiset_equal(a, before)
        if i == j:
            assert a == before