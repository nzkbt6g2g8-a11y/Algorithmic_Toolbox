def compute_operations(n):
    assert 1 <= n <= 10 ** 6
    min_ops = [0] * (n + 1)
    prev = [0] * (n + 1)

    for x in range(2, n + 1):

        min_ops[x] = min_ops[x - 1] + 1
        prev[x] = x - 1


        if x % 2 == 0:
            if min_ops[x // 2] + 1 < min_ops[x]:
                min_ops[x] = min_ops[x // 2] + 1
                prev[x] = x // 2


        if x % 3 == 0:
            if min_ops[x // 3] + 1 < min_ops[x]:
                min_ops[x] = min_ops[x // 3] + 1
                prev[x] = x // 3


    sequence = []
    while n > 0:
        sequence.append(n)
        n = prev[n]
    sequence.reverse()
    return sequence


if __name__ == '__main__':
    input_n = int(input())
    output_sequence = compute_operations(input_n)
    print(len(output_sequence) - 1)
    print(*output_sequence)
