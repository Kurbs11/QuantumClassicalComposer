Can classical music in the style of Beethoven be produced from the encoding of measured output qubits from quantum circuits, and how do simulations run on Qiskit differ, if at all, from running them physically on the IBM Quantum Nighthawk?
Four methods of quantum music generation were used to incrementally demonstrate the foundations needed to implement the final dynamic quantum algorithm to reproduce common patterns found in Beethoven’s works. 

The first algorithm, Simple Random Walk (Quantum Random Walk 1), shows the possibility of encoding of pitches to qubit states and the ability to randomly generate melodies. 

The second algorithm, Random Walk with Rhythm & Dynamics (Quantum Random Walk 2), expands upon Simple Random Walk by showing that encoding note lengths and loudness of notes to each note in a generated melody is possible. 

The third algorithm, Note Biasing with Pauli-Y Gates (QRy), further extends the previous algorithm by demonstrating more natural note choices by weighting the probabilities instead of using a uniformly random probability for every note and also adding rests. 

The final algorithm is the Bisak Miranda Algorithm, which uses a Markov chain matrix of chord progressions to weight the probabilities of each state to favor chord transitions that mirror Beethoven’s style of composition.
