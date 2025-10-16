def swap(a, i, j):
    """
    交换列表 a 中索引 i 和 j 的元素。
    在 a 为 None 时会抛出 TypeError；索引越界会抛出 IndexError（Python 的默认行为）。
    """
    tmp = a[i]
    a[i] = a[j]
    a[j] = tmp