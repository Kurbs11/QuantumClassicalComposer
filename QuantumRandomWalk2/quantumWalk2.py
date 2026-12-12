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
plt.savefig("qRandWalk2_qc.png", bbox_inches="tight", dpi=300)
plt.close()

#Connect to Quantum Computer and transpile to ISA circuit
service = QiskitRuntimeService()
backend = service.least_busy(simulator=False, operational=True)
print(f">>> Selected backend: {backend.name}")

pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
isa_circuit = pm.run(qc)

isa_circuit.draw("mpl", idle_wires=False)
plt.savefig("qRandWalk2_isa.png", bbox_inches="tight", dpi=300)
plt.close()

#Run circuit 3 seperate times 
sampler = Sampler(mode=backend)
measurement_list = []

for run_id in range(3):
    job = sampler.run([isa_circuit], shots=16)
    print(f">>> Run {run_id + 1} Job ID: {job.job_id()}")
    pub_result = job.result()[0]
    measured_bitstrings = pub_result.data.meas.get_bitstrings()
    measurement_list.append(measured_bitstrings)

print(">>> Measurement list:", measurement_list)

#Map binary states |0000> (0) -> |1111> (15) to MIDI pitches A3 (57) -> C5 (72)
score_stream = music21.stream.Stream()
count1 = 0

for bitstring in measurement_list[0]:
    count2 = 0

    for j in measurement_list:
        if count2 == 0:
            state_index = int(bitstring, 2)  # Convert binary string to integer 0-15
            midi_pitch = 57 + state_index    # 57 = A3, 72 = C5

            n = music21.note.Note(midi_pitch)
            count2 += 1
        elif count2 == 1:
            if int(measurement_list[1][count1], 2) > -1 and int(measurement_list[1][count1], 2) < 4:
                n.quarterLength = 4  # Whole notes
            elif int(measurement_list[1][count1], 2) > 3 and int(measurement_list[1][count1], 2) < 8:
                n.quarterLength = 2  # Half notes
            elif int(measurement_list[1][count1], 2) > 7 and int(measurement_list[1][count1], 2) < 12:
                n.quarterLength = 1  # Quarter notes
            elif int(measurement_list[1][count1], 2) > 11 and int(measurement_list[1][count1], 2) < 16:
                n.quarterLength = 0.5  # Eighth notes
            count2 += 1
        elif count2 == 2:
            if int(measurement_list[2][count1], 2) > -1 and int(measurement_list[2][count1], 2) < 4:
                score_stream.append(music21.dynamics.Dynamic("p"))  # soft
            elif int(measurement_list[2][count1], 2) > 3 and int(measurement_list[2][count1], 2) < 8:
                score_stream.append(music21.dynamics.Dynamic("mp"))  # moderately soft
            elif int(measurement_list[2][count1], 2) > 7 and int(measurement_list[2][count1], 2) < 12:
                score_stream.append(music21.dynamics.Dynamic("mf"))  # moderately loud
            elif int(measurement_list[2][count1], 2) > 11 and int(measurement_list[2][count1], 2) < 16:
                score_stream.append(music21.dynamics.Dynamic("f"))  # loud
            count2 += 1
            continue  # placeholder
    count1 += 1
    n.lyric = f"|{bitstring}>"  # Label each note on the score with its quantum state
    score_stream.append(n)

#Save MusicXML file
score_stream.write("musicxml", fp="output.musicxml")
print(">>> Saved output.musicxml")
