def test_pairs_logic():

    def get_pairs(numbers):
        numbers = sorted(numbers, reverse=True)
        pairs = []
        while numbers:
            n1 = numbers.pop(0)
            n2 = numbers.pop(0) if numbers else 0
            pairs.append([n1, n2])
        return pairs

    res = get_pairs([1, 5, 3, 9, 2])
    assert res[0] == [9, 5]
    assert res[1] == [3, 2]
    assert res[2] == [1, 0]

    res2 = get_pairs([10, 20])
    assert res2[0] == [20, 10]

    res3 = get_pairs([7])
    assert res3[0] == [7, 0]
