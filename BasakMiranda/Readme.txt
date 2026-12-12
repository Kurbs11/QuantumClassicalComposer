The Bisak Miranda Algorithm is a dynamic quantum algorithm that can iteratively generate a new note based on a Markov chain matrix that dictates the probabilities of which note can be allowed to be chosen after the current note. 
Instead of notes, chord progressions for Beethoven’s Piano Sonata no.1 MVT.I were used to make a Markov chain matrix capturing his style for this algorithm. 
This matrix is 27x27, so this requires 5 qubits for each state now.
In addMarkovChain1.py, only one note in the chord was produced, but the full chords were used in addMarkovChain2.py and the physical quantum computer implementation bisakMiranda2.py.


The algorithm starts with an initial chord. 
From this initial chord, its corresponding row dictates the transition probabilities for each proceeding chord that could be generated. 
To implement this, an oracle is used. 
The oracle is a 27x27 identity matrix where columns/chords with a non-zero transition probability in the Markov chain matrix are flipped to be -1 instead of 1. 
A version of grover’s algorithm is run from the state |all27>, the oracle created before which flips the amplitudes of the possible chords to generate after the current note, and the same D gate one would see in lecture for a typical quantum computing course.
One grover’s cycle in the 'Quantum Computer Music' 2022 textbook is called an “amplification cycle”, and how many amplification cycles to run is determined by the equation max(1, floor(0.7854, 2n/T)). 
After all the amplification cycles are run, the states are measured to determine what chord to use for the chord. 
We then use that new chord as the initial chord for the next iteration of the algorithm. 
The time and dynamics are uniformly random as shown in Random Walk with Rhythm and Dynamics.


For making a version of the code to run on the IBM Nighthawk, the Qiskit measurements had to be replaced with job queues with commands to extract the measured states in the “meas” register as described in Random Walk with Rhythm and Dynamics.
The circuit for one iteration of the this algorithm has been provided in this folder.
