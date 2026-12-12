import math
import music21
from qiskit import QuantumCircuit
from qiskit.circuit.library import DiagonalGate, grover_operator
from qiskit.primitives import StatevectorSampler

#27x27
#Row&Col = ['i', 'ib', 'ic', 'ii', 'ii7', 'ii7b', 'III', 'IV', 'IV7', 'V', 'Vb', 'Vc', 'V7', 'V7b', 'V7c', 
#			'V/III', 'V/IV', 'V/V', 'V(9b)', 'VI', 'Ger+6', 'It+6', 'N', 'VII', 'VII°b', 'VII°7', 'VII°7/V']
markovChain = [	[0, 0, 0, 0.185, 0, 0, 0, 0.074, 0, 2.0/9.0, 0, 0.037, 0.037, 0.074, 0.037, 0, 0, 0.074, 0.037, 0.037, 0, 0.037, 0.037, 0, 0, 0, 1.0/9.0],
				[0, 0, 0, 0, 1.0/3.0, 0, 0, 0, 1.0/3.0, 0, 1.0/3.0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0.25, 0, 0, 0, 0, 0, 0, 0, 0, 0.375, 0, 0, 0, 0, 0, 0, 0, 0.375, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1.0/3.0, 0, 1.0/3.0, 0, 0, 0, 0, 0, 1.0/3.0, 0, 0, 0],
				[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0.9375, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.0625, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0.5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.5, 0, 0],
				[1.0/3.0, 2.0/3.0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
				[0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0.285, 0, 0, 0, 0, 0, 0, 0, 0, 0.572, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.143, 0, 0, 0, 0],
				[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0, 0, 0, 0, 0.5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
				[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
				[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
				[0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]

CHORD_LABELS = [
    "i", "ib", "ic", "ii", "ii7", "ii7b", "III", "IV", "IV7",
    "V", "Vb", "Vc", "V7", "V7b", "V7c", "V/III", "V/IV", "V/V",
    "V(9b)", "VI", "Ger+6", "It+6", "N", "VII", "VII°b", "VII°7", "VII°7/V"
]

CHORD_OFFSETS = {
    "i": 0, "ib": 0, "ic": 0,
    "ii": 2, "ii7": 2, "ii7b": 2,
    "III": 3,
    "IV": 5, "IV7": 5,
    "V": 7, "Vb": 7, "Vc": 7, "V7": 7, "V7b": 7, "V7c": 7,
    "V/III": 10,
    "V/IV": 0,
    "V/V": 2,
    "V(9b)": 7,
    "VI": 8,
    "Ger+6": 8,
    "It+6": 8,
    "N": 1,
    "VII": 10, "VII°b": 10, "VII°7": 10, "VII°7/V": 4
}

DURATIONS = [4.0, 2.0, 1.0, 0.5]          # whole, half, quarter, eighth
DYNAMICS = ["p", "mp", "mf", "f"]         # soft -> loud


def build_basak_miranda_circuit(target_indices, n_qubits):
    """Build a Basak-Miranda (oracle + amplitude remixing) circuit for target state indices."""
    num_states = 2 ** n_qubits
    valid_targets = [idx for idx in target_indices if 0 <= idx < num_states]
    if not valid_targets:
        valid_targets = [0]

    # DiagonalGate with -1 on target states and +1 elsewhere
    diag_phases = [-1.0 if i in set(valid_targets) else 1.0 for i in range(num_states)]
    oracle = DiagonalGate(diag_phases)

    num_targets = len(valid_targets)
    iterations = max(1, math.floor(0.7854 * math.sqrt(num_states / num_targets)))

    qc = QuantumCircuit(n_qubits)
    qc.h(range(n_qubits))

    g_op = grover_operator(oracle)
    for _ in range(iterations):
        qc.compose(g_op, inplace=True)

    qc.measure_all()
    return qc, iterations


def sample_winner_state(sampler, qc, shots=40, max_valid_state=None):
    counts = sampler.run([qc], shots=shots).result()[0].data.meas.get_counts()
    parsed = {int(bitstr, 2): cnt for bitstr, cnt in counts.items()}
    if max_valid_state is not None:
        parsed = {k: v for k, v in parsed.items() if k < max_valid_state}
    return max(parsed, key=parsed.get) if parsed else 0


def generate_basak_miranda_walk(
    matrix,
    n_notes=16,
    start_idx=0,
    tonic_midi=57,
    shots=40,
    n_qubits=5,
):
    sampler = StatevectorSampler()
    current_idx = start_idx
    events = []

    # 2-qubit sub-circuits (4 states each: 00, 01, 10, 11) for timing and dynamics
    # Here all 4 states are marked as targets (1 iteration), giving balanced remixing across 4 choices
    timing_qc, _ = build_basak_miranda_circuit([0, 1, 2, 3], n_qubits=2)
    dynamics_qc, _ = build_basak_miranda_circuit([0, 1, 2, 3], n_qubits=2)

    for step in range(n_notes):
        label = CHORD_LABELS[current_idx]
        midi_pitch = tonic_midi + CHORD_OFFSETS.get(label, 0)

        # 1. Pitch transition via Basak-Miranda on current Markov row
        row_targets = [idx for idx, w in enumerate(matrix[current_idx]) if w > 0]
        pitch_qc, iters = build_basak_miranda_circuit(row_targets, n_qubits=n_qubits)
        next_idx = sample_winner_state(sampler, pitch_qc, shots=shots, max_valid_state=len(matrix))

        # 2. Timing & dynamics via 2-qubit circuits
        dur_idx = sample_winner_state(sampler, timing_qc, shots=shots, max_valid_state=len(DURATIONS))
        dyn_idx = sample_winner_state(sampler, dynamics_qc, shots=shots, max_valid_state=len(DYNAMICS))

        quarter_len = DURATIONS[dur_idx]
        dyn_mark = DYNAMICS[dyn_idx]

        ket_state = f"|{current_idx:0{n_qubits}b}>"
        events.append((current_idx, label, ket_state, midi_pitch, quarter_len, dyn_mark))
        print(
            f"Step {step + 1:02d}: {current_idx:02d} ({label}) -> {next_idx:02d} ({CHORD_LABELS[next_idx]}) "
            f"| dur={quarter_len} | dyn={dyn_mark} | pitch_iters={iters}"
        )
        current_idx = next_idx

    return events


walk_events = generate_basak_miranda_walk(
    markovChain,
    n_notes=16,
    start_idx=0,
    tonic_midi=57,
    shots=40,
    n_qubits=5,
)

score_stream = music21.stream.Stream()
for _, label, ket_state, midi_pitch, quarter_len, dyn_mark in walk_events:
    n = music21.note.Note(midi_pitch)
    n.quarterLength = quarter_len
    n.addLyric(label)      # Line 1 under note: chord label (e.g., i, V7, N)
    n.addLyric(ket_state)  # Line 2 under note: quantum state (e.g., |00000>)
    score_stream.append(n)
    score_stream.insert(n.offset, music21.dynamics.Dynamic(dyn_mark))

score_stream.write("musicxml", fp="basak_miranda_full_sim.musicxml")
print(">>> Saved basak_miranda_full_sim.musicxml")





