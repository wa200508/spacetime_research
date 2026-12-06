"""Check the finite real-orthogonal diagnostic by exact matrix arithmetic."""

from itertools import combinations, product

from sympy import I, Matrix, diag, eye, kronecker_product, simplify, sqrt, zeros


def quaternion_generators():
    """Return left and right multiplication by i, j and k in the basis (1, i, j, k)."""
    left_i = Matrix(
        [[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]]
    )
    left_j = Matrix(
        [[0, 0, -1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, -1, 0, 0]]
    )
    right_i = Matrix(
        [[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
    )
    right_j = Matrix(
        [[0, 0, -1, 0], [0, 0, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0]]
    )
    return (left_i, left_j, left_i * left_j), (right_i, right_j, right_j * right_i)


def check_generator_algebras(left, right):
    identity = eye(4)
    for generator in (*left, *right):
        assert generator.T == -generator
        assert generator**2 == -identity
        assert generator.det() == 1

    for side in (left, right):
        for first, second in combinations(side, 2):
            assert first * second == -second * first

    for left_generator, right_generator in product(left, right):
        assert left_generator * right_generator == right_generator * left_generator

    generator_columns = [matrix.reshape(16, 1) for matrix in (*left, *right)]
    assert Matrix.hstack(*generator_columns).rank() == 6

    product_columns = [
        (first * second).reshape(16, 1)
        for first, second in product((identity, *left), (identity, *right))
    ]
    assert Matrix.hstack(*product_columns).rank() == 16


def expectation(state, observable):
    return simplify((state * observable).trace())


def check_joint_distinction(left, right):
    initial = eye(4)[:, 0]
    changed = left[1] * initial
    assert initial.conjugate() == initial and changed.conjugate() == changed
    assert initial.H * changed == zeros(1, 1)
    first_state = initial * initial.H
    second_state = changed * changed.H
    classical_mixture = (first_state + second_state) / 2

    for local_generator in (*left, *right):
        assert expectation(first_state, I * local_generator) == 0
        assert expectation(second_state, I * local_generator) == 0
        assert expectation(classical_mixture, I * local_generator) == 0

    joint_observable = (I * left[0]) * (I * right[0])
    assert expectation(first_state, joint_observable) == 1
    assert expectation(second_state, joint_observable) == -1
    assert expectation(classical_mixture, joint_observable) == 0
    return first_state


def probe_projectors(generator):
    """Use a real controlled gate, an imaginary phase reference and real flag readout."""
    system_identity = eye(4)
    zero = Matrix([1, 0])
    one = Matrix([0, 1])
    coupling = kronecker_product(system_identity, zero * zero.T)
    coupling += kronecker_product(generator, one * one.T)
    assert coupling.T * coupling == eye(8)
    assert coupling.det() == 1

    probe_input = kronecker_product(system_identity, (zero + I * one) / sqrt(2))
    projectors = []
    for sign in (1, -1):
        flag = (zero + sign * one) / sqrt(2)
        contract_flag = kronecker_product(system_identity, flag.T)
        kraus = (contract_flag * coupling * probe_input).applyfunc(simplify)
        assert kraus == (system_identity + sign * I * generator) / 2
        assert kraus.H == kraus and kraus**2 == kraus
        projectors.append(kraus)

    plus, minus = projectors
    assert plus * minus == zeros(4)
    assert plus + minus == system_identity
    return plus, minus


def check_write_and_coupling(left, right, initial_state):
    plus, minus = probe_projectors(left[0])
    right_plus, right_minus = probe_projectors(right[0])
    assert plus * right_plus == right_plus * plus
    assert minus * right_minus == right_minus * minus

    left_write_observable = I * left[0]
    right_readout = I * right[0]
    correction = left[1]
    reflection = diag(1, -1, -1, -1)
    assert reflection.T * reflection == eye(4)
    assert reflection.det() == -1
    assert reflection * left[0] * reflection.T == -right[0]
    assert reflection * right[0] * reflection.T == -left[0]

    for sign, target, other in ((1, plus, minus), (-1, minus, plus)):
        corrected_branch = correction * other
        kraus_operators = target, corrected_branch
        completeness = sum((operator.H * operator for operator in kraus_operators), zeros(4))
        assert completeness == eye(4)
        for operator, right_generator in product(kraus_operators, right):
            assert operator * right_generator == right_generator * operator

        written = sum(
            (operator * initial_state * operator.H for operator in kraus_operators),
            zeros(4),
        )
        assert written.trace() == 1
        assert expectation(written, left_write_observable) == sign
        assert expectation(written, right_readout) == expectation(initial_state, right_readout) == 0
        reflected = reflection * written * reflection.T
        assert expectation(reflected, right_readout) == -sign

    # A permitted extension by a two-dimensional spectator defeats a bare
    # determinant requirement on the composite without changing the system action.
    composite_reflection = kronecker_product(reflection, eye(2))
    assert composite_reflection.T * composite_reflection == eye(8)
    assert composite_reflection.det() == 1
    composite_readout = kronecker_product(right_readout, eye(2))
    assert (
        composite_reflection.T * composite_readout * composite_reflection
        == -kronecker_product(left_write_observable, eye(2))
    )


def check_coherent_probe_generators(left, right):
    """Find the full real skew algebra using a probe that can couple to both sides."""
    zero_projection = diag(1, 0)
    one_projection = diag(0, 1)
    probe_x = Matrix([[0, 1], [1, 0]])
    probe_z = zero_projection - one_projection
    probe_rotation = Matrix([[0, -1], [1, 0]])
    free_rotation = kronecker_product(probe_rotation, eye(4))

    generators = [free_rotation]
    for system_rotation in (*left, *right):
        conditional_zero = kronecker_product(zero_projection, system_rotation)
        conditional_one = kronecker_product(one_projection, system_rotation)
        rotation_difference = conditional_zero - conditional_one
        x_term = free_rotation * rotation_difference - rotation_difference * free_rotation
        assert x_term == 2 * kronecker_product(probe_x, system_rotation)
        generators.extend((conditional_zero + conditional_one, rotation_difference, x_term))

    for left_rotation, right_rotation in product(left, right):
        z_term = kronecker_product(probe_z, left_rotation)
        x_term = kronecker_product(probe_x, right_rotation)
        mixed_term = z_term * x_term - x_term * z_term
        assert mixed_term == -2 * kronecker_product(probe_rotation, left_rotation * right_rotation)
        generators.append(mixed_term)

    assert all(generator.T == -generator for generator in generators)
    generator_columns = [generator.reshape(64, 1) for generator in generators]
    assert Matrix.hstack(*generator_columns).rank() == 28


def main():
    left, right = quaternion_generators()
    check_generator_algebras(left, right)
    initial_state = check_joint_distinction(left, right)
    check_write_and_coupling(left, right, initial_state)
    check_coherent_probe_generators(left, right)
    print("Exact interface checks passed, including 28 independent coherent-probe generators.")


if __name__ == "__main__":
    main()
