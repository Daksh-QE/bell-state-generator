"""
Bell State Generator demo

shows all four bell statesand the correlation test
that proves entaglement.
"""

from bell_state import bell_state, measure_counts, correlation_test

def show_state(name: str, symbol:str, shots:int=10000) -> None:
    """ run one bell state and print the counts + entaglement"""
    print(f"=== {symbol} ({name}) ===")

    #running the state and getting the histogram
    counts = measure_counts(bell_state(name), shots=shots)
    print(f"Counts ({shots} shots): {counts}")

    #which bitstrings should appear for this state?
    # phi states: both qubits always agree, 
    # psi_state: both always differ
    expected = {"00","11"} if name in ("phi_plus", "phi_minus") else {"01", "10"}
    observed = set(counts.keys())
    if observed == expected:
        print(f"Entaglement check: PASSED (only {sorted(expected)} observed)")
    else:
        print(f"Entaglement check: FAILED (unexpected states: {observed - expected})")
    print()


if __name__ == "__main__":
    #demo: show each bell state and the correlation test
    print("=" * 50)
    print("         Bell State Generator Demo")
    print("="*50)
    print()
    
    #the four bell states
    show_state("phi_plus", "|Phi+> = (|00> + |11>)/sqrt2")
    show_state("phi_minus", "|Phi-> = (|00> - |11>)/sqrt2")
    show_state("psi_plus", "|Psi+> = (|01> + |10>)/sqrt2")
    show_state("psi_minus", "|Psi-> = (|01> - |10>)/sqrt2")

    #correlation test on a phi+ pair
    print("=== Correlation Test (Z basis)")
    corr = correlation_test(n_trials=200)
    print(f"Correlation between q0 and q1: {corr:+.3f}")
    print("Expected ~ +1.00 for a perfectly entagled |Phi+> pair")

    #checking stability across several runs
    print("=== Statistical Stability (10 runs of 200 trials)")
    for i in range(10):
        c = correlation_test(n_trials=200)
        print(f"    Run {i+1}: correlation = {c:+.3f}")