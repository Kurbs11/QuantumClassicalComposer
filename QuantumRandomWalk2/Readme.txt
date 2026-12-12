Random Walk with Rhythm & Dynamics uses the same quantum circuit and ISA circuit as Simple Random Walk.
This extends the Simple Random Walk algorithm by running the original 16 shots 2 more times, for a total of 48 shots. 
The 2nd set of 16 shots, instead of encoding a uniform random pitch, encodes a uniformly random note length from whole note, half note, quarter note, to eighth note. 
The 3rd set of 16 shots encodes a uniformly random dynamic, which is soft, moderately soft, moderately loud, and loud.

For the modified version of the code to be run on the Quantum Computer, the quantum circuit from QuantumRandomWalk1 is run 3 separate times with 3 separate job queues. 
After each job finishes, the 16 measurements are appended to a list of measurement lists
