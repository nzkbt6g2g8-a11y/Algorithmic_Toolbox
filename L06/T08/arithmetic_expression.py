def find_maximum_value(dataset):
    assert 1 <= len(dataset) <= 29

    digits = [int(dataset[i]) for i in range(0, len(dataset), 2)]
    ops = [dataset[i] for i in range(1, len(dataset), 2)]
    n = len(digits)

    M = [[0] * n for _ in range(n)]
    m = [[0] * n for _ in range(n)]

    for i in range(n):
        M[i][i] = m[i][i] = digits[i]

    def eval_op(a, op, b):
        if op == '+':
            return a + b
        if op == '-':
            return a - b
        return a * b  # '*'

    for length in range(1, n):
        for i in range(n - length):
            j = i + length
            min_val = float('inf')
            max_val = float('-inf')
            for k in range(i, j):
                op = ops[k]

                a = eval_op(M[i][k], op, M[k + 1][j])
                b = eval_op(M[i][k], op, m[k + 1][j])
                c = eval_op(m[i][k], op, M[k + 1][j])
                d = eval_op(m[i][k], op, m[k + 1][j])
                min_val = min(min_val, a, b, c, d)
                max_val = max(max_val, a, b, c, d)
            m[i][j] = min_val
            M[i][j] = max_val

    return M[0][n - 1]


if __name__ == "__main__":
    print(find_maximum_value(input()))
