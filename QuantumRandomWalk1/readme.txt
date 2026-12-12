The Simple Random Walk used an encoding of |0000> = MIDI A3 and |1111>  = MIDI C5, with the states between them representing the 15 semitones between them. 
Simple Random Walk was implemented by using a Hadamard gate on all 4 qubits, measuring all four qubits in sequence. 
One run of this circuit represents one of the 16 encoded semitones, so this was run with 16 shots to create a melody of 16 uniformly random notes with constant spacing and dynamics.
'quantumWalk1.py' is an implementation of the qiskit algorithm for running on a physical IBM quantum computer.
