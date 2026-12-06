"""Check overlapping programs and retained references with exact matrices."""

from sympy import Matrix, Rational, diag, eye, kronecker_product, sqrt, zeros


def check_overlapping_programs():
    identity = eye(2)
    zero, one = identity[:, 0], identity[:, 1]
    plus = (zero + one) / sqrt(2)
    swap = Matrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])
    processor = diag(eye(4), swap)
    receiver_click = kronecker_product(eye(4), one * one.T)

    assert (zero.H * plus)[0] == 1 / sqrt(2)
    for enabled, program in enumerate((zero, plus)):
        for bit, sender in enumerate((zero, one)):
            prepared = kronecker_product(program, sender, zero)
            output = processor * prepared
            assert (output.H * receiver_click * output)[0] == Rational(enabled * bit, 2)

    output = processor * kronecker_product(plus, one, zero)
    assert output[:4, :].H * output[4:, :] == zeros(1, 1)

    for program, expected_click in ((zero * zero.T, 0), (identity / 2, Rational(1, 2))):
        prepared = kronecker_product(program, one * one.T, zero * zero.T)
        output = processor * prepared * processor.H
        returned = Matrix(
            2, 2, lambda i, j: output[4 * i:4 * i + 4, 4 * j:4 * j + 4].trace()
        )
        assert returned == program
        assert (receiver_click * output).trace() == expected_click


def check_retained_reference():
    identity = eye(2)
    zero, one = identity[:, 0], identity[:, 1]
    bell = (kronecker_product(zero, zero) + kronecker_product(one, one)) / sqrt(2)
    bitflip = Matrix([[0, 1], [1, 0]])
    flipped = kronecker_product(bitflip, identity) * bell
    assert bell.H * flipped == zeros(1, 1)
    assert bitflip * (identity / 2) * bitflip == identity / 2

    parity = kronecker_product(diag(1, -1), diag(1, -1))
    assert parity * bell == bell
    assert parity * flipped == -flipped


if __name__ == "__main__":
    check_overlapping_programs()
    check_retained_reference()
    print("Exact programmed-access and retained-reference comparisons passed.")
