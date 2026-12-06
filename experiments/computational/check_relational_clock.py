"""Check the internal-clock diagnostic with exact finite matrices."""

from sympy import Matrix, diag, eye, kronecker_product, zeros


def check_history_hopping():
    clock_zero, clock_one, clock_two = (eye(3)[:, index] for index in range(3))
    data_identity = eye(4)
    controlled_flip = Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])

    first_hop = kronecker_product(clock_one * clock_zero.T, data_identity)
    second_hop = 2 * kronecker_product(clock_two * clock_one.T, controlled_flip)
    propagation = first_hop + first_hop.T + second_hop + second_hop.T
    bare_clock = Matrix([[0, 1, 0], [1, 0, 2], [0, 2, 0]])
    gate_history = diag(data_identity, data_identity, controlled_flip)
    assert gate_history.H * propagation * gate_history == kronecker_product(
        bare_clock, data_identity
    )

    receiver_one = diag(0, 1, 0, 1)
    occupied_readout = kronecker_product(eye(3), receiver_one)
    sender_one = kronecker_product(clock_zero, data_identity[:, 2])

    # The low path never flips the receiver. The high path first flips at step two.
    receiver_stays_zero = kronecker_product(eye(3), diag(1, 0, 0, 0))
    assert receiver_stays_zero * propagation == propagation * receiver_stays_zero
    assert occupied_readout * receiver_stays_zero == zeros(12)
    assert occupied_readout * sender_one == zeros(12, 1)
    assert occupied_readout * propagation * sender_one == zeros(12, 1)
    leading_amplitude = -occupied_readout * propagation**2 * sender_one / 2
    assert leading_amplitude == -kronecker_product(clock_two, data_identity[:, 3])
    assert (leading_amplitude.H * leading_amplitude)[0] == 1


def check_clock_readout():
    history_zero = Matrix([1, 0, 1, 0])
    history_one = Matrix([1, 0, 0, 1])
    early_effect = diag(1, 1, 0, 0)
    assert early_effect * history_zero == early_effect * history_one

    clock_plus_effect = kronecker_product(Matrix([[1, 1], [1, 1]]) / 2, eye(2))
    zero_input_probability = (history_zero.T * clock_plus_effect * history_zero)[0] / 2
    one_input_probability = (history_one.T * clock_plus_effect * history_one)[0] / 2
    assert zero_input_probability == 1
    assert 2 * one_input_probability == 1


if __name__ == "__main__":
    check_history_hopping()
    check_clock_readout()
    print("Exact clock checks passed. Clock-conditioned early states agree. "
          "The continuous endpoint signal starts at order s^4.")
