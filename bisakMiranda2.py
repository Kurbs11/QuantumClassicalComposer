import math
import music21
from matplotlib import pyplot as plt
from qiskit import QuantumCircuit
from qiskit.circuit.library import DiagonalGate, grover_operator
from qiskit.transpiler import generate_preset_pass_manager
from qiskit_ibm_runtime import QiskitRuntimeService

# Client-side primitive introduced in qiskit-ibm-runtime 0.50.0
from qiskit_ibm_runtime.executor_sampler import Sampler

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

CHORD_INTERVALS = {
    # Tonic (A minor: A, C, E)
    "i": [0, 3, 7],
    "ib": [3, 7, 12],
    "ic": [7, 12, 15],

    # Supertonic (B dim: B, D, F | Bm7b5: B, D, F, A)
    "ii": [2, 5, 8],
    "ii7": [2, 5, 8, 12],
    "ii7b": [5, 8, 12, 14],

    # Mediant (C major: C, E, G)
    "III": [3, 7, 10],

    # Subdominant (D minor: D, F, A | Dm7: D, F, A, C)
    "IV": [5, 8, 12],
    "IV7": [5, 8, 12, 15],

    # Dominant (E major: E, G#, B | E7: E, G#, B, D)
    "V": [7, 11, 14],
    "Vb": [11, 14, 19],
    "Vc": [14, 19, 23],
    "V7": [7, 11, 14, 17],
    "V7b": [11, 14, 17, 19],
    "V7c": [14, 17, 19, 23],
    "V(9b)": [7, 11, 14, 17, 20],

    # Secondary Dominants
    "V/III": [10, 14, 17, 20],
    "V/IV": [0, 4, 7, 10],
    "V/V": [2, 6, 9, 12],

    # Submediant & Augmented Sixths (in A minor: F, A, C, D#)
    "VI": [8, 12, 15],
    "Ger+6": [8, 12, 15, 18],
    "It+6": [8, 12, 18],

    # Neapolitan (Bb major: Bb, D, F)
    "N": [1, 5, 8],

    # Subtonic & Leading-Tone Diminished (G major / G# dim)
    "VII": [10, 14, 17],
    "VII°b": [14, 17, 23],
    "VII°7": [11, 14, 17, 20],
    "VII°7/V": [6, 9, 12, 15],
}

DURATIONS = [4.0, 2.0, 1.0, 0.5]          # whole, half, quarter, eighth
DYNAMICS = ["p", "mp", "mf", "f"]         # soft -> loud

def build_basak_miranda_circuit(target_indices, n_qubits):
    """Build a Basak-Miranda (oracle + amplitude remixing) circuit for target state indices."""
    num_states = 2 ** n_qubits
    valid_targets = [idx for idx in target_indices if 0 <= idx < num_states]
    if not valid_targets:
        valid_targets = [0]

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


def run_isa_winner_state(qc, pm, sampler, backend, shots=40, max_valid_state=None, save_plot_prefix=None):
    """Transpile qc to an ISA circuit, submit via Sampler, and return the winning state index."""
    isa_circuit = pm.run(qc)

    if save_plot_prefix:
        qc.draw("mpl")
        plt.savefig(f"{save_plot_prefix}_qc.png", bbox_inches="tight", dpi=300)
        plt.close()

        isa_circuit.draw("mpl", idle_wires=False)
        plt.savefig(f"{save_plot_prefix}_isa.png", bbox_inches="tight", dpi=300)
        plt.close()

    job = sampler.run([isa_circuit], shots=shots)
    print(f">>> Job ID ({backend.name}): {job.job_id()}")
    pub_result = job.result()[0]
    counts = pub_result.data.meas.get_counts()

    parsed = {int(bitstr, 2): cnt for bitstr, cnt in counts.items()}
    if max_valid_state is not None:
        parsed = {k: v for k, v in parsed.items() if k < max_valid_state}
    return max(parsed, key=parsed.get) if parsed else 0


def generate_basak_miranda_hardware_walk(
    matrix,
    n_notes=8,
    start_idx=0,
    tonic_midi=57,
    shots=40,
    n_qubits=5,
):
    service = QiskitRuntimeService()
    backend = service.least_busy(simulator=False, operational=True)
    print(f">>> Selected backend: {backend.name}")

    pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
    sampler = Sampler(mode=backend)

    current_idx = start_idx
    events = []

    timing_qc, _ = build_basak_miranda_circuit([0, 1, 2, 3], n_qubits=2)
    dynamics_qc, _ = build_basak_miranda_circuit([0, 1, 2, 3], n_qubits=2)

    for step in range(n_notes):
        label = CHORD_LABELS[current_idx]
        ket_state = f"|{current_idx:0{n_qubits}b}>"
        intervals = CHORD_INTERVALS.get(label, [0, 3, 7])
        midi_pitches = [tonic_midi + interval for interval in intervals]

        row_targets = [idx for idx, w in enumerate(matrix[current_idx]) if w > 0]
        pitch_qc, iters = build_basak_miranda_circuit(row_targets, n_qubits=n_qubits)

        # Save circuit plots on the first step as a sanity check
        plot_prefix = "bm_step1" if step == 0 else None
        next_idx = run_isa_winner_state(
            pitch_qc, pm, sampler, backend,
            shots=shots, max_valid_state=len(matrix), save_plot_prefix=plot_prefix
        )
        dur_idx = run_isa_winner_state(
            timing_qc, pm, sampler, backend,
            shots=shots, max_valid_state=len(DURATIONS)
        )
        dyn_idx = run_isa_winner_state(
            dynamics_qc, pm, sampler, backend,
            shots=shots, max_valid_state=len(DYNAMICS)
        )

        quarter_len = DURATIONS[dur_idx]
        dyn_mark = DYNAMICS[dyn_idx]

        events.append((current_idx, label, ket_state, midi_pitches, quarter_len, dyn_mark))
        print(
            f"Step {step + 1:02d}: {current_idx:02d} ({label}) -> {next_idx:02d} ({CHORD_LABELS[next_idx]}) "
            f"| dur={quarter_len} | dyn={dyn_mark} | pitch_iters={iters}"
        )
        current_idx = next_idx

    return events


walk_events = generate_basak_miranda_hardware_walk(
    markovChain,
    n_notes=16,
    start_idx=0,
    tonic_midi=57,
    shots=40,
    n_qubits=5,
)

score_stream = music21.stream.Stream()
for _, label, ket_state, midi_pitches, quarter_len, dyn_mark in walk_events:
    c = music21.chord.Chord(midi_pitches)
    c.quarterLength = quarter_len
    c.addLyric(label)
    c.addLyric(ket_state)
    score_stream.append(c)
    score_stream.insert(c.offset, music21.dynamics.Dynamic(dyn_mark))

score_stream.write("musicxml", fp="basak_miranda_2_hardware_output.musicxml")
print(">>> Saved basak_miranda_2_hardware_output.musicxml")