from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp
from qiskit.transpiler import generate_preset_pass_manager
from qiskit_ibm_runtime import QiskitRuntimeService
from matplotlib import pyplot as plt

# Legacy server-side primitive before qiskit-ibm-runtime 0.50.0
# from qiskit_ibm_runtime import EstimatorOptions
# from qiskit_ibm_runtime import Estimator

# Client-side primitive introduced in qiskit-ibm-runtime 0.50.0
from qiskit_ibm_runtime.options_models import EstimatorOptions
from qiskit_ibm_runtime.executor_estimator import Estimator
from qiskit_ibm_runtime.executor_sampler import Sampler

import music21
from qiskit.primitives import StatevectorSampler

#Build a 4-qubit equal superposition circuit
qc = QuantumCircuit(4)
qc.h(range(4))
qc.measure_all()

qc.draw("mpl")
plt.savefig("qRandWalk1_qc.png", bbox_inches="tight", dpi=300)
plt.close()

#Connect to Quantum Computer and transpile to ISA circuit
service = QiskitRuntimeService()
backend = service.least_busy(simulator=False, operational=True)
print(f">>> Selected backend: {backend.name}")

pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
isa_circuit = pm.run(qc)

isa_circuit.draw("mpl", idle_wires=False)
plt.savefig("qRandWalk1_isa.png", bbox_inches="tight", dpi=300)
plt.close()

#Run the circuit (16 shots = 16 notes in our melody)
sampler = Sampler(mode=backend)
job = sampler.run([isa_circuit], shots=16)
print(f">>> Job ID: {job.job_id()}")

pub_result = job.result()[0]

#Extract chronological list of measured bitstrings from the 'meas' register
measured_bitstrings = pub_result.data.meas.get_bitstrings()
print(">>> Measured bitstrings:", measured_bitstrings)

#Map binary states |0000> (0) -> |1111> (15) to MIDI pitches A3 (57) -> C5 (72)
score_stream = music21.stream.Stream()

for bitstring in measured_bitstrings:
    state_index = int(bitstring, 2)	#Convert binary string to integer 0-15
    midi_pitch = 57 + state_index  	#57 = A3, 72 = C5

    n = music21.note.Note(midi_pitch)
    n.quarterLength = 0.5  			#Eighth notes
    n.lyric = f"|{bitstring}>"
    score_stream.append(n)

#Save MusicXML file
score_stream.write("musicxml", fp="output.musicxml")
print(">>> Saved output.musicxml")
