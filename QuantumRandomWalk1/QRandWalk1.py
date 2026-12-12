# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 11:29:19 2026

@author: Chris Kurbiel
"""

from music21 import note, stream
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

# Extract the chronological list of measured bitstrings (e.g., ['0101', '1110', ...])
measured_bitstrings = result.data.meas.get_bitstrings()
#print(measured_bitstrings)

# 3. Map binary states |0000> (0) -> |1111> (15) to MIDI pitches A3 (57) -> C5 (72)
# MIDI note 57 is A3; adding the integer value (0 to 15) steps up by semitones to 72 (C5)
score_stream = stream.Stream()

for bitstring in measured_bitstrings:
    state_index = int(bitstring, 2)  # Convert binary string to integer 0–15
    midi_pitch = 57 + state_index  # 57 = A3, 72 = C5

    n = note.Note(midi_pitch)
    n.quarterLength = 0.5  # Eighth notes
    n.lyric = f"|{bitstring}>"  # Label each note on the score with its quantum state
    score_stream.append(n)

# 4. Display the generated sheet music (opens MuseScore if configured)
# 4. Save the MusicXML file locally AND launch MuseScore to display it
score_stream.write('musicxml', fp='output.musicxml')
score_stream.show()
