# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 01:00:50 2026

@author: Chris Kurbiel
"""

from music21 import note, stream, dynamics
import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit.library import RYGate
from qiskit.quantum_info import Statevector
from qiskit.primitives import StatevectorSampler
from IPython.display import display


qc = QuantumCircuit(4)

# Step 1: q3 (MSB -> Qiskit index 3)
theta_3 = 2 * np.arccos(3 / 4)
qc.ry(theta_3, 3)

# Step 2: q2 (Qiskit index 2) conditioned on q3
qc.append(RYGate(np.pi / 2).control(1, ctrl_state=0), [3, 2])
qc.append(RYGate(2 * np.arccos(2 / np.sqrt(7))).control(1, ctrl_state=1), [3, 2])

# Step 3: q1 (Qiskit index 1) conditioned on [q3, q2]
# Note: in, q3 is bit 0 (1s place) and q2 is bit 1 (2s place)
qc.append(RYGate(2 * np.arccos(np.sqrt(5) / 3)).control(1, ctrl_state=0), [3, 1])
qc.append(RYGate(np.pi / 2).control(2, ctrl_state=0b01), [3, 2, 1])              # q3=1, q2=0
qc.append(RYGate(2 * np.arccos(np.sqrt(2 / 3))).control(2, ctrl_state=0b11), [3, 2, 1]) # q3=1, q2=1

# Step 4: q0 (LSB -> Qiskit index 0) baseline + triple-controlled corrections
# Controls ordered [q3, q2, q1]: q3 is bit 0 (1), q2 is bit 1 (2), q1 is bit 2 (4)
qc.ry(np.pi / 2, 0)

d_000 = 2 * np.arccos(2 / np.sqrt(5)) - np.pi / 2
d_010 = 2 * np.arccos(np.sqrt(3 / 5)) - np.pi / 2
d_011 = (2 * np.pi / 3) - np.pi / 2  # +pi/6
d_101 = (2 * np.pi / 3) - np.pi / 2  # +pi/6

qc.append(RYGate(d_000).control(3, ctrl_state=0b000), [3, 2, 1, 0])  # q3=0, q2=0, q1=0 -> |000x>
qc.append(RYGate(d_010).control(3, ctrl_state=0b010), [3, 2, 1, 0])  # q3=0, q2=1, q1=0 -> |010x>
qc.append(RYGate(d_011).control(3, ctrl_state=0b110), [3, 2, 1, 0])  # q3=0, q2=1, q1=1 -> |011x>
qc.append(RYGate(d_101).control(3, ctrl_state=0b101), [3, 2, 1, 0])  # q3=1, q2=0, q1=1 -> |101x>

# Verify amplitudes (note: run Statevector BEFORE adding measure gates)
sv = Statevector.from_instruction(qc)
for idx, amp in enumerate(sv.data):
    print(f"|{idx:04b}> (|{idx:2d}>): amp = {amp.real:.6f}, prob = {abs(amp)**2:.6f} ({abs(amp)**2 * 32:.1f}/32)")


# 1. Build a 4-qubit equal superposition circuit
# qc = QuantumCircuit(4)
# qc.h(range(4))  # Apply Hadamard gate to all 4 qubits
qc.measure_all()

# View the circuit in Spyder's Plots pane
fig = qc.draw("mpl")
display(fig)

# 2. Run the circuit (24 shots = 24 notes in our melody)
sampler = StatevectorSampler()
job = sampler.run([qc], shots=24)
result = job.result()[0]


measurement_list = []
# Run the circuit 3 separate times in the same script
for run_id in range(3):
  job = sampler.run([qc], shots=24)
  counts = job.result()[0].data.meas.get_counts()
  result = job.result()[0]
  measured_bitstrings = result.data.meas.get_bitstrings()
  measurement_list.append(measured_bitstrings)
  
  


# 3. Map binary states |0000> (0) -> |1111> (15) to MIDI pitches A3 (57) -> C5 (72)
# MIDI note 57 is A3; adding the integer value (0 to 15) steps up by semitones to 72 (C5)
score_stream = stream.Stream()
count1 = 0
print(measurement_list)
for bitstring in measurement_list[0]:
    count2 = 0

    for j in measurement_list:  
        if count2 == 0:
            
            state_index = int(bitstring, 2)  # Convert binary string to integer 0–15
            midi_pitch = 57 + state_index  # 57 = A3, 72 = C5
            #print(midi_pitch)
            n = note.Note(midi_pitch)
            if state_index > 11 and len(score_stream) > 0:
                last_item = score_stream.pop(-1) #Removes pitch to be replaced with rest
            if state_index == 12:
                score_stream.append(note.Rest(quarterLength=0.5))
            elif state_index == 13:
                score_stream.append(note.Rest(quarterLength=1))
            elif state_index == 14:
                score_stream.append(note.Rest(quarterLength=2))    
            elif state_index == 15:
                score_stream.append(note.Rest(quarterLength=4))    
            count2 += 1
        elif count2 == 1:
            #print("The answer", measurement_list[1][count1])
            if int(measurement_list[1][count1],2) > -1 and int(measurement_list[1][count1],2) < 4:
                n.quarterLength = 4  # Whole notes
            elif int(measurement_list[1][count1],2) > 3 and int(measurement_list[1][count1],2) < 8:
                n.quarterLength = 2  # Half notes
            elif int(measurement_list[1][count1],2) > 7 and int(measurement_list[1][count1],2) < 12:
                n.quarterLength = 1  # Quarter notes
            elif int(measurement_list[1][count1],2) > 11 and int(measurement_list[1][count1],2) < 16:
                n.quarterLength = 0.5  # Eighth notes
            count2 += 1
        elif count2 == 2:
            #print("The answer", measurement_list[1][count1])
            if int(measurement_list[1][count1],2) > -1 and int(measurement_list[1][count1],2) < 4:
                score_stream.append(dynamics.Dynamic('p'))  # soft
            elif int(measurement_list[1][count1],2) > 3 and int(measurement_list[1][count1],2) < 8:
                score_stream.append(dynamics.Dynamic('mp'))  # moderately soft
            elif int(measurement_list[1][count1],2) > 7 and int(measurement_list[1][count1],2) < 12:
                score_stream.append(dynamics.Dynamic('mf'))  # moderately loud
            elif int(measurement_list[1][count1],2) > 11 and int(measurement_list[1][count1],2) < 16:
                score_stream.append(dynamics.Dynamic('f'))  # loud
            count2 += 1
            continue #placeholder
    count1 += 1    
    n.lyric = f"|{bitstring}>"  # Label each note on the score with its quantum state
    score_stream.append(n)

# 4. Display the generated sheet music (opens MuseScore if configured)
# 4. Save the MusicXML file locally AND launch MuseScore to display it
score_stream.write('musicxml', fp='output.musicxml')
score_stream.show()