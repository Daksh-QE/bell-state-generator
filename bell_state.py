"""
Bell State Generator - creates and measures the 4 maxmally 
entagled 2-qubit Bell states using Qiskit's Aer simulator

States:
    |Phi+> = (|00> + |11>)/sqrt2
    |Phi-> = (|00> - |11>)/sqrt2
    |Psi+> = (|01> + |10>)/sqrt2
    |Psi-> = (|01> - |10>)/sqrt2
"""

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

#keeping one shared simulator for the module
sim = AerSimulator()

def bell_state(state_type="phi_plus"):
    """create a circuit that prepares the requested bell state"""

    #creating q quantum circuit w/ 2 qubits and 2 classical bits
    qc = QuantumCircuit(2,2)

    #putting qubit 0 into superposition using Hadmard gate
    qc.h(0)

    #engtagling qubit 0 with qubit 1 using a CNOT gate >> (|00> + |11>)/sqrt(2)
    qc.cx(0,1)

    #applying pauli corrections to reach the other three bell states
    if state_type == "phi_minus":
        #phase flip on qubit 0 >> (|00> - |11>)/sqrt(2)
        qc.z(0)
    elif state_type == "psi_plus":
        #bit flip on qubit 1 >> (|01> + |10>)/sqrt(2)
        qc.x(1)
    elif state_type == "psi_minus":
        #bit flip on qubit 1, then phase flip on qubit 0 >> (|01> - |10>)/sqrt(2)
        qc.x(1)
        qc.z(0)

    #measuring both qubits >> collapsing to 00, 01, 10, or 11
    qc.measure ([0,1], [0,1])
    return qc

def measure_counts(circuit: QuantumCircuit, shots: int=1000) -> dict:
    """run a circuit n time and return the measurement histogram"""

    #running it on aer simulator
    simulator = AerSimulator()
    compiled = transpile(circuit, simulator)
    result = simulator.run(compiled, shots=shots).result()

    #exracting measurement results
    #counts will look like {'00': 512, '11': 488}
    counts = result.get_counts(circuit)
    return counts

def correlation_test(n_trials: int = 100) -> float:
    """
    measure both qubits of a bell pair many times and retunr the
    correlation between the outcomes, ~+1.0 if perfectly entagled
    """

    #building a phi+ bell state and measuring both qubits
    qc = QuantumCircuit(2,2)
    qc.h(0)
    qc.cx(0,1)
    qc.measure([0,1],[0,1])

    #running on aer simulator
    simulator = AerSimulator()
    compiled = transpile(qc, simulator)
    result = simulator.run(compiled, shots=n_trials).result()
    counts = result.get_counts(qc)

    #mapping each bit to +/-1 (0 -> +1, 1 -> -1) and averaging the product
    total = 0.0
    for bits, count in counts.items():
        x = +1 if bits[0] == "0" else -1
        y = +1 if bits[1] == "0" else -1
        total += x *y * count

    return total / n_trials