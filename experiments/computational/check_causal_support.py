"""Compare finite-depth support, continuous hopping, and reusable relays exactly."""

from itertools import product
from math import comb

from sympy import I, Matrix, Poly, Rational, diag, eye, factorial, prod, sqrt, symbols, zeros


def check_chain_support():
    # Use the one-excitation sector. The vacuum is a separate stationary state.
    weights = (1, 2, 3, 4)
    receiver = len(weights)
    size = receiver + 1
    hopping = zeros(size)
    swaps = []
    for site, weight in enumerate(weights):
        hopping[site, site + 1] = weight
        hopping[site + 1, site] = weight
        swap = eye(size)
        swap.row_swap(site, site + 1)
        swaps.append(swap)

    reached = {0}
    for depth in range(1, size):
        moved = {next_site for swap, site in product(swaps, reached)
                 for next_site in range(size) if swap[next_site, site] == 1}
        reached |= moved
        assert reached == set(range(depth + 1))
        assert (receiver in reached) == (depth >= receiver)

    # At order d only shortest paths can contribute to the endpoint amplitude.
    parameter = symbols("s", real=True)
    first_power = receiver
    coefficients = [(hopping**power)[receiver, 0] for power in range(first_power + 1)]
    assert coefficients == [0] * first_power + [prod(weights)]
    leading_amplitude = sum(
        entry * (-I * parameter)**power / factorial(power)
        for power, entry in enumerate(coefficients)
    )
    probability = Poly(leading_amplitude * leading_amplitude.conjugate(), parameter)
    leading_probability = (prod(weights) / factorial(first_power))**2
    assert probability.as_dict() == {(2 * first_power,): leading_probability}
    print(f"End-to-end transfer starts at depth {first_power}; continuous onset coefficient is "
          f"{leading_probability} at order s^{2 * first_power}.")


def check_independent_relays():
    reference_plus = Matrix([1, 1]) / sqrt(2)
    reference_minus = Matrix([1, -1]) / sqrt(2)
    positive = reference_plus * reference_plus.H
    negative = reference_minus * reference_minus.H
    phase_flip = diag(1, -1)
    flip_rates = (Rational(1, 10), Rational(1, 5), Rational(1, 4))
    passed = (Rational(0), Rational(1))

    for flip_rate in flip_rates:
        next_probabilities = []
        for negative_probability in passed:
            # Read the previous binary record and prepare the corresponding state.
            prepared = (1 - negative_probability) * positive + negative_probability * negative
            output = (1 - flip_rate) * prepared + flip_rate * phase_flip * prepared * phase_flip
            next_probabilities.append((negative * output).trace())
        passed = tuple(next_probabilities)

    contrast = passed[1] - passed[0]
    assert contrast == prod(1 - 2 * rate for rate in flip_rates) == Rational(6, 25)
    print(f"Independent dephasing and X-read relays retain endpoint contrast {contrast}.")


def check_paired_memory():
    # Each isolated link flips its bit with probability 1/4. During a paired use
    # the two flips have correlated noise, so the independent-relay formula fails.
    joint_flips = {(0, 0): Rational(1, 2), (0, 1): Rational(1, 4), (1, 0): Rational(1, 4)}
    assert sum(joint_flips.values()) == 1
    for link in (0, 1):
        assert sum(prob for flips, prob in joint_flips.items() if flips[link]) == Rational(1, 4)

    for relay in product((0, 1), repeat=2):
        probabilities = [
            sum(prob * (relay[choice ^ first] ^ second)
                for (first, second), prob in joint_flips.items())
            for choice in (0, 1)
        ]
        assert probabilities[0] == probabilities[1]

    print("A single paired-memory use has zero endpoint contrast for every binary relay.")


def check_clock_cap():
    hop_count = 4
    update_probability = Rational(1, 2)
    # Count only ticks granted by this model. Each tick permits at most one hop.
    reached_probabilities = [
        sum(comb(ticks, steps) * update_probability**steps
            * (1 - update_probability)**(ticks - steps)
            for steps in range(hop_count, ticks + 1))
        for ticks in (3, 4, 5)
    ]
    assert reached_probabilities == [0, Rational(1, 16), Rational(3, 16)]
    print("The declared tick cap gives exact reach probabilities 0, 1/16, and 3/16.")


def main():
    check_chain_support()
    check_independent_relays()
    check_paired_memory()
    check_clock_cap()


if __name__ == "__main__":
    main()
