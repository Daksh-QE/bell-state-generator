# Bell State Generator

Creates and verifies the **four maximally entangled Bell states** using
Qiskit's Aer simulator. This is the gateway project to entanglement —
teleportation, superdense coding, BB84, and the CHSH game all build on
these states.

## The Four Bell States

| Name  | State                    | Preparation      |
|-------|--------------------------|------------------|
| \|Φ⁺⟩ | (\|00⟩ + \|11⟩) / √2    | H + CNOT         |
| \|Φ⁻⟩ | (\|00⟩ − \|11⟩) / √2    | H + CNOT + Z     |
| \|Ψ⁺⟩ | (\|01⟩ + \|10⟩) / √2    | H + CNOT + X     |
| \|Ψ⁻⟩ | (\|01⟩ − \|10⟩) / √2    | H + CNOT + X + Z |

## How It Works

1. **H gate** on qubit 0 puts it in superposition: `|0>` → `(|0> + |1>)/√2`
2. **CNOT** (control = q0, target = q1) flips q1 **only when** q0 = |1>:
   `(|00> + |10>)/√2` → `(|00> + |11>)/√2` = |Φ⁺⟩
3. Optional **Z / X gates** transform |Φ⁺⟩ into the other three Bell states
   (Z adds a relative phase, X flips the target bit).
4. **Measurement** of both qubits exposes the entanglement signature:
   - **Φ states**: only `00` and `11` appear (both qubits always agree)
   - **Ψ states**: only `01` and `10` appear (both qubits always differ)

## API Reference

| Function | Description |
|----------|-------------|
| `bell_state(state_type="phi_plus")` | Build the circuit for a Bell state: `phi_plus`, `phi_minus`, `psi_plus`, `psi_minus` |
| `measure_counts(circuit, shots=1000)` | Run a circuit and return `{bitstring: count}` histogram |
| `correlation_test(n_trials=100)` | Measure both qubits repeatedly; returns correlation in [-1, 1] (≈ +1.0 for Φ⁺) |

## Installation

```bash
cd bell-state-generator
pip install -r requirements.txt
```

## Usage

```bash
# run the full demo
python3 bell_demo.py
```

Or use the module directly:

```python
from bell_state import bell_state, measure_counts

qc = bell_state("phi_plus")          # build |Φ⁺⟩
print(measure_counts(qc, shots=1000))  # {'00': ~500, '11': ~500}
```

## Expected Output

```
=== |Phi+> = (|00> + |11>) / sqrt2 (phi_plus) ===
Counts (10000 shots): {'00': 5013, '11': 4987}
Entanglement check: PASSED (only ['00', '11'] observed)
...
Correlation between q0 and q1: +1.000
```

## Verification Checklist

- [x] Φ⁺ and Φ⁻: counts show **only** `00` and `11`, roughly 50/50
- [x] Ψ⁺ and Ψ⁻: counts show **only** `01` and `10`, roughly 50/50
- [x] `correlation_test()` returns ≈ **+1.0**
- [x] No `01`/`10` ever appears for Φ states; no `00`/`11` for Ψ states

> **Note:** if you ever see `01`/`10` in a Φ state (or `00`/`11` in a Ψ
> state), your circuit has a bug — that's exactly what the entanglement
> check in the demo catches.

## Dependencies

- `qiskit >= 1.0`
- `qiskit-aer >= 0.14`
- `matplotlib >= 3.8`
- `numpy >= 1.24`

## What's Next?

Bell states power almost everything in the roadmap: **[Quantum
Teleportation]**, **[Superdense Coding]**, **[BB84 QKD]**, and the
**[CHSH Game]**. Build those next to see entanglement in action.