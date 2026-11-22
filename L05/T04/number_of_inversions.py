from itertools import combinations


def compute_inversions_naive(a):
    number_of_inversions = 0
    for i, j in combinations(range(len(a)), 2):
        if a[i] > a[j]:
            number_of_inversions += 1
    return number_of_inversions


def compute_inversions(a):
    def merge_and_count(b, left, mid, right):

        left_part = b[left:mid+1]
        right_part = b[mid+1:right+1]
        i = j = 0
        k = left
        inv_count = 0

        while i < len(left_part) and j < len(right_part):
            if left_part[i] <= right_part[j]:
                b[k] = left_part[i]
                i += 1
            else:
                b[k] = right_part[j]
                j += 1
                inv_count += len(left_part) - i
            k += 1

        while i < len(left_part):
            b[k] = left_part[i]
            i += 1
            k += 1
        while j < len(right_part):
            b[k] = right_part[j]
            j += 1
            k += 1

        return inv_count

    def sort_and_count(b, left, right):
        if left >= right:
            return 0
        mid = (left + right) // 2
        inv = sort_and_count(b, left, mid)
        inv += sort_and_count(b, mid + 1, right)
        inv += merge_and_count(b, left, mid, right)
        return inv

    b = list(a)
    return sort_and_count(b, 0, len(b) - 1)


if __name__ == '__main__':
    input_n = int(input())
    elements = list(map(int, input().split()))
    assert len(elements) == input_n
    print(compute_inversions(elements))
