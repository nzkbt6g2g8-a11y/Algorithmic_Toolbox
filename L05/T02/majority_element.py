def majority_element_naive(elements):
    assert len(elements) <= 10 ** 5
    for e in elements:
        if elements.count(e) > len(elements) / 2:
            return 1

    return 0


def majority_element(elements):
    assert len(elements) <= 10 ** 5
    def get_majority(a, left, right):

        if left == right:
            return a[left]

        mid = (left + right) // 2
        left_maj = get_majority(a, left, mid)
        right_maj = get_majority(a, mid + 1, right)


        if left_maj == right_maj:
            return left_maj


        def count(x):
            return sum(1 for i in range(left, right + 1) if a[i] == x)

        left_count = count(left_maj) if left_maj is not None else 0
        right_count = count(right_maj) if right_maj is not None else 0

        if left_count > (right - left + 1) // 2:
            return left_maj
        if right_count > (right - left + 1) // 2:
            return right_maj
        return None

    candidate = get_majority(elements, 0, len(elements) - 1)
    if candidate is None:
        return 0

    return 1 if elements.count(candidate) > len(elements) // 2 else 0


if __name__ == '__main__':
    input_n = int(input())
    input_elements = list(map(int, input().split()))
    assert len(input_elements) == input_n
    print(majority_element(input_elements))
