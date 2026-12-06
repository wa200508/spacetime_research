"""Check a charge-limited ladder and the shared-fuel signaling example exactly."""

from sympy import I, Matrix, diag, eye, kronecker_product, sqrt, zeros

from check_charge_selection import (
    allowed_charge_monomials,
    basis_state,
    charge_basis,
    monomial_matrix,
    quarter_turn,
)


def check_single_carrier():
    base_weight = 8
    weights = (1, *range(base_weight, base_weight + 5))
    conversion_charges = {
        (created, destroyed)
        for created, destroyed in allowed_charge_monomials(weights, 3)
        if len(created) == 1 and len(destroyed) == 2
    }
    assert conversion_charges == {
        ((weight + 1,), (1, weight)) for weight in weights[1:-1]
    }

    for fuel_count in range(len(weights) - 1):
        basis = [
            occupation
            for occupation in charge_basis(weights, base_weight + fuel_count)
            if sum(occupation[1:]) == 1
        ]
        occupation_at_level = {
            occupation[1:].index(1): occupation for occupation in basis
        }
        assert set(occupation_at_level) == set(range(fuel_count + 1))

        for level in range(fuel_count):
            advance = monomial_matrix(basis, created=(level + 2,), destroyed=(0, level + 1))
            strength = sqrt(fuel_count - level)
            pulse = quarter_turn((advance + advance.H) / strength)
            current = basis_state(basis, occupation_at_level[level])
            next_level = basis_state(basis, occupation_at_level[level + 1])
            assert pulse * current == -I * next_level

    print("With one carrier and F fuel quanta, the tested ladder supports exactly levels 0 through F.")


def check_shared_fuel(level):
    base_weight = level + 4
    # Mode order is fuel, A's two rails and raised rail, B's two rails and raised rail.
    weights = (
        1, base_weight, base_weight, base_weight + 1,
        base_weight + level, base_weight + level, base_weight + level + 1,
    )
    start_charge = weights[0] + weights[1] + weights[4]
    basis = [
        occupation
        for occupation in charge_basis(weights, start_charge)
        if sum(occupation[1:4]) == sum(occupation[4:]) == 1
    ]
    assert len(basis) == 8

    advance_a = monomial_matrix(basis, created=(3,), destroyed=(0, 2))
    store_a = quarter_turn(advance_a + advance_a.H)
    advance_b = monomial_matrix(basis, created=(6,), destroyed=(0, 5))
    rotation_b = advance_b + advance_b.H
    assert rotation_b.H == rotation_b and rotation_b**3 == rotation_b
    phase_b = eye(len(basis)) - 2 * rotation_b**2
    assert phase_b.H * phase_b == eye(len(basis))

    exchange_b = monomial_matrix(basis, created=(4,), destroyed=(5,))
    readout_b = exchange_b + exchange_b.H
    fuel_number = monomial_matrix(basis, created=(0,), destroyed=(0,))
    contrasts = []
    for bit in (0, 1):
        rail_zero = basis_state(basis, (1, 1 - bit, bit, 0, 1, 0, 0))
        rail_one = basis_state(basis, (1, 1 - bit, bit, 0, 0, 1, 0))
        initial = (rail_zero + rail_one) / sqrt(2)
        stored = store_a * initial
        assert fuel_number * stored == (1 - bit) * stored
        after_b = phase_b * stored
        assert fuel_number * after_b == (1 - bit) * after_b

        final = store_a.H * after_b
        phase_sign = 2 * bit - 1
        assert final == (rail_zero + phase_sign * rail_one) / sqrt(2)
        assert fuel_number * final == final
        contrasts.append((final.H * readout_b * final)[0])

    assert contrasts == [-1, 1]
    print(f"At B's level {level}, the bit gives phase readouts −1 and +1 with the fuel restored.")


def check_unchanged_mediator_readout():
    identity = eye(2)
    x_gate = Matrix([[0, 1], [1, 0]])
    z_gate = diag(1, -1)
    zero, one = diag(1, 0), diag(0, 1)
    sender_gate = kronecker_product(zero, identity, identity)
    sender_gate += kronecker_product(one, identity, x_gate)
    receiver_gate = kronecker_product(identity, zero, identity)
    receiver_gate += kronecker_product(identity, one, z_gate)
    commutator = sender_gate * receiver_gate * sender_gate.H * receiver_gate.H
    assert commutator == kronecker_product(diag(1, 1, 1, -1), identity)

    mediator_state = identity / 2
    receiver_state = (identity + x_gate) / 2
    receiver_readout = kronecker_product(identity, x_gate, identity)

    for bit, sender_state in enumerate((zero, one)):
        state = kronecker_product(sender_state, receiver_state, mediator_state)
        for gate in (receiver_gate.H, sender_gate.H, receiver_gate, sender_gate):
            state = gate * state * gate.H
            mediator_marginal = sum(
                (state[start:start + 2, start:start + 2] for start in range(0, 8, 2)),
                zeros(2),
            )
            assert mediator_marginal == mediator_state
        assert (receiver_readout * state).trace() == (-1)**bit

    print("The finite mediator keeps identical marginals at every gate and still transmits a bit.")


def main():
    check_single_carrier()
    check_shared_fuel(level=2)
    check_shared_fuel(level=5)
    check_unchanged_mediator_readout()


if __name__ == "__main__":
    main()
