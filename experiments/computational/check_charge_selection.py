"""Check exact finite sectors of the bosonic charge-selection example."""

from itertools import combinations_with_replacement, product

from sympy import I, eye, sqrt, zeros


def allowed_charge_monomials(weights, max_degree):
    """List the creation and annihilation charge multisets of balanced monomials."""
    return {
        (created, destroyed)
        for degree in range(max_degree + 1)
        for creation_count in range(degree + 1)
        for created in combinations_with_replacement(weights, creation_count)
        for destroyed in combinations_with_replacement(weights, degree - creation_count)
        if sum(created) == sum(destroyed)
    }


def check_monomial_selection():
    same_weight = {((), ()), ((1,), (1,)), ((4,), (4,))}
    assert allowed_charge_monomials((1, 4), 3) == same_weight
    with_pump = same_weight | {((3,), (3,)), ((1, 3), (4,)), ((4,), (1, 3))}
    assert allowed_charge_monomials((1, 3, 4), 3) == with_pump
    assert ((1, 4), (1, 4)) in allowed_charge_monomials((1, 4), 4)
    # A zero-charge field can couple to occupation without exchanging charge.
    allowed_with_neutral = allowed_charge_monomials((0, 1, 4), 3)
    assert ((0, 1), (1,)) in allowed_with_neutral
    assert ((0, 4), (4,)) in allowed_with_neutral
    print("The cubic charge rule separates weights {1,4} and admits 1+3 ↔ 4 with a pump.")


def charge_basis(weights, charge):
    """Enumerate the entire selected total-charge sector for positive weights."""
    occupation_range = [range(charge // weight + 1) for weight in weights]
    return [
        numbers for numbers in product(*occupation_range)
        if sum(weight * count for weight, count in zip(weights, numbers)) == charge
    ]


def monomial_matrix(basis, created, destroyed):
    """Use the bosonic occupation-number matrix elements of a normal-ordered monomial."""
    positions = {numbers: index for index, numbers in enumerate(basis)}
    result = zeros(len(basis))
    for column, initial_numbers in enumerate(basis):
        numbers = list(initial_numbers)
        amplitude = 1
        for mode in destroyed:
            if numbers[mode] == 0:
                amplitude = 0
                break
            amplitude *= sqrt(numbers[mode])
            numbers[mode] -= 1

        if amplitude == 0:
            continue

        for mode in created:
            numbers[mode] += 1
            amplitude *= sqrt(numbers[mode])
        result[positions[tuple(numbers)], column] = amplitude
    return result


def quarter_turn(generator):
    """Return exp(-i π H/2) when H is Hermitian with spectrum in {-1, 0, 1}."""
    assert generator.H == generator
    assert generator**3 == generator
    gate = eye(generator.rows) - generator**2 - I * generator
    assert gate.H * gate == eye(generator.rows)
    return gate


def basis_state(basis, occupation):
    state = zeros(len(basis), 1)
    state[basis.index(occupation)] = 1
    return state


def check_invariant_pumped_transfer():
    # Modes are a₀, a₁, r, c₀, c₁. The two input rails have charge 1,
    # the pump charge 3, and the two output rails charge 4.
    basis = charge_basis((1, 1, 3, 4, 4), 4)
    assert len(basis) == 9
    converter_zero = monomial_matrix(basis, created=(3,), destroyed=(0, 2))
    converter_one = monomial_matrix(basis, created=(4,), destroyed=(1, 2))
    input_zero = basis_state(basis, (1, 0, 1, 0, 0))
    input_one = basis_state(basis, (0, 1, 1, 0, 0))
    output_zero = basis_state(basis, (0, 0, 0, 1, 0))
    output_one = basis_state(basis, (0, 0, 0, 0, 1))

    single_converter = quarter_turn(converter_zero + converter_zero.H)
    assert single_converter * input_zero == -I * output_zero
    assert single_converter * input_one == input_one

    both_converters = converter_zero + converter_one
    gate = quarter_turn(both_converters + both_converters.H)
    assert gate * input_zero == -I * output_zero
    assert gate * input_one == -I * output_one
    # Both inputs consume the same pump. The superposition retains its relative phase.
    assert gate * (input_zero + I * input_one) == -I * (output_zero + I * output_one)
    print("The full charge-4 sector gives exact dual-rail transfer with a common consumed pump.")


def check_quartic_counterexample():
    # The occupied rail in A is the control. Both choices and both outputs
    # lie in the same charge-5 sector.
    basis = charge_basis((1, 1, 4, 4), 5)
    guarded_exchange = monomial_matrix(basis, created=(1, 3), destroyed=(1, 2))
    gate = quarter_turn(guarded_exchange + guarded_exchange.H)
    input_zero = basis_state(basis, (1, 0, 1, 0))
    input_one = basis_state(basis, (0, 1, 1, 0))
    receiver_flipped = basis_state(basis, (0, 1, 0, 1))
    assert gate * input_zero == input_zero
    assert gate * input_one == -I * receiver_flipped
    receiver_number = monomial_matrix(basis, created=(3,), destroyed=(3,))
    probabilities = [
        (state.H * gate.H * receiver_number * gate * state)[0]
        for state in (input_zero, input_one)
    ]
    assert probabilities == [0, 1]
    print("An invariant quartic term makes the receiver's output depend on the sender's rail.")


def main():
    check_monomial_selection()
    check_invariant_pumped_transfer()
    check_quartic_counterexample()


if __name__ == "__main__":
    main()
