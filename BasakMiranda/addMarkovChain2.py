import math
import music21
from qiskit import QuantumCircuit
from qiskit.circuit.library import DiagonalGate, grover_operator
from qiskit.primitives import StatevectorSampler
#from IPython.display import display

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

# Semitone offsets relative to tonic_midi (57 = A3 in A minor)
CHORD_INTERVALS = {

    # Tonic (A minor: A, C, E)
    "i": [0, 3, 7],        # A3, C4, E4 (57, 60, 64)
    "ib": [3,7,12],       # C4, E4, A4 (60, 64, 69) - 1st inv
    "ic": [7,12,15],      # E4, A4, C5 (64, 69, 72) - 2nd inv

    # Supertonic (B dim: B, D, F | Bm7b5: B, D, F, A)
    "ii": [2,5,8],        # B3, D4, F4 (59, 62, 65)
    "ii7": [2,5,8,12],    # B3, D4, F4, A4 (59, 62, 65, 69)
    "ii7b": [5,8,12,14],   # D4, F4, A4, B4 (62, 65, 69, 71) - 1st inv

    # Mediant (C major: C, E, G)
    "III": [3,7,10],       # C4, E4, G4 (60, 64, 67)

    # Subdominant (D minor: D, F, A | Dm7: D, F, A, C)
    "IV": [5,8,12],       # D4, F4, A4 (62, 65, 69)
    "IV7":[5,8,12,15],   # D4, F4, A4, C5 (62, 65, 69, 72)

    # Dominant (E major: E, G#, B | E7: E, G#, B, D)
    "V": [7,11,14],      # E4, G#4, B4 (64, 68, 71)
    "Vb": [11,14,19],     # G#4, B4, E5 (68, 71, 76) - 1st inv
    "Vc": [14,19,23],     # B4, E5, G#5 (71, 76, 80) - 2nd inv
    "V7": [7,11,14,17],  # E4, G#4, B4, D5 (64, 68, 71, 74)
    "V7b": [11,14,17,19], # G#4, B4, D5, E5 (68, 71, 74, 76) - 1st inv
    "V7c":[14,17,19,23], # B4, D5, E5, G#5 (71, 74, 76, 80) - 2nd inv
    "V(9b)": [7,11,14,17,20], # E7(b9): E4, G#4, B4, D5, F5 (64, 68, 71, 74, 77)

    # Secondary Dominants
    "V/III": [10,14,17,20], # G7 -> C: G4, B4, D5, F5 (67, 71, 74, 77)
    "V/IV": [0,4,7,10],    # A7 -> Dm: A3, C#4, E4, G4 (57, 61, 64, 67)
    "V/V": [2,6,9,12],    # B7 -> E: B3, D#4, F#4, A4 (59, 63, 66, 69)

    # Submediant & Augmented Sixths (in A minor: F, A, C, D#)
    "VI": [8,12,15],      # F major: F4, A4, C5 (65, 69, 72)
    "Ger+6": [8,12,15,18],  # German +6: F4, A4, C5, D#5 (65, 69, 72, 75)
    "It+6": [8,12,18],      # Italian +6: F4, A4, D#5 (65, 69, 75)

    # Neapolitan (Bb major: Bb, D, F)
    "N": [1,5,8],        # Bb3, D4, F4 (58, 62, 65)

    # Subtonic & Leading-Tone Diminished (G major / G# dim)
    "VII": [10,14,17],     # G major: G4, B4, D5 (67, 71, 74)
    "VII°b": [14,17,23],     # G# dim 1st inv: B4, D5, G#5 (71, 74, 80)
    "VII°7": [11,14,17,20], # G# dim 7: G#4, B4, D5, F5 (68, 71, 74, 77)
    "VII°7/V": [6,9,12,15],   # D# dim 7 -> E: D#4, F#4, A4, C5 (63, 66, 69, 72)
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
    #fig = qc.draw("mpl")
    #display(fig)
    return qc, iterations


def sample_winner_state(sampler, qc, shots=40, max_valid_state=None):
    counts = sampler.run([qc], shots=shots).result()[0].data.meas.get_counts()
    parsed = {int(bitstr, 2): cnt for bitstr, cnt in counts.items()}
    if max_valid_state is not None:
        parsed = {k: v for k, v in parsed.items() if k < max_valid_state}
    return max(parsed, key=parsed.get) if parsed else 0


def generate_basak_miranda_walk(
    matrix,
    n_notes=24,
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
        intervals = CHORD_INTERVALS.get(label, [0, 3, 7])
        midi_pitches = [tonic_midi + interval for interval in intervals]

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
        events.append((current_idx, label, ket_state, midi_pitches, quarter_len, dyn_mark))
        print(
            f"Step {step + 1:02d}: {current_idx:02d} ({label}) -> {next_idx:02d} ({CHORD_LABELS[next_idx]}) "
            f"| dur={quarter_len} | dyn={dyn_mark} | pitch_iters={iters}"
        )
        current_idx = next_idx

    return events



walk_events = generate_basak_miranda_walk(
    markovChain,
    n_notes=24,
    start_idx=0,
    tonic_midi=57,
    shots=40,
    n_qubits=5,
)

score_stream = music21.stream.Stream()
for _, label, ket_state, midi_pitches, quarter_len, dyn_mark in walk_events:
    c = music21.chord.Chord(midi_pitches)
    c.quarterLength = quarter_len
    c.addLyric(label)      # Line 1 under chord: Roman numeral label
    c.addLyric(ket_state)  # Line 2 under chord: quantum state
    score_stream.append(c)
    score_stream.insert(c.offset, music21.dynamics.Dynamic(dyn_mark))

score_stream.write("musicxml", fp="basak_miranda_full_sim.musicxml")
print(">>> Saved basak_miranda_full_sim.musicxml")
score_stream.show()