def compute_optimal_summands(n):
    assert 1 <= n <= 10 ** 9
    summands = []

    current = 1
    remaining = n

    while remaining > 0:

        if remaining - current > current:
            summands.append(current)
            remaining -= current
            current += 1
        else:

            summands.append(remaining)
            remaining = 0

    return summands

    return summands


if __name__ == '__main__':
    input_n = int(input())
    output_summands = compute_optimal_summands(input_n)
    print(len(output_summands))
    print(*output_summands)
