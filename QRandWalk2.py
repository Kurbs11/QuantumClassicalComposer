# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 19:59:58 2026

@author: Chris Kurbiel
"""

from music21 import note, stream, dynamics
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler
from IPython.display import display

# 1. Build a 4-qubit equal superposition circuit
qc = QuantumCircuit(4)
qc.h(range(4))  # Apply Hadamard gate to all 4 qubits
qc.measure_all()

# View the circuit in Spyder's Plots pane
fig = qc.draw("mpl")
display(fig)

# 2. Run the circuit (16 shots = 16 notes in our melody)
sampler = StatevectorSampler()
job = sampler.run([qc], shots=16)
result = job.result()[0]


measurement_list = []
# Run the circuit 3 separate times in the same script
for run_id in range(3):
  job = sampler.run([qc], shots=16)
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
            
            n = note.Note(midi_pitch)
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