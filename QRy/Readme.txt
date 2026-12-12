While previous demonstrations revealed it possible to generate completely random music using quantum computers, composers have habits and follow rules set about in the key signature which will make some notes written a lot more commonly than others. 
For notational simplicity, the design target was to remain in Amin, which does not possess any sharps or flats (just like Cmaj but with a different root). 
With a four-qubit architecture, the first twelve states will remain in the same encoding as in the simpler quantum walks. 
A Bb does not appear naturally in the A minor scale; thus it would be beneficial to reduce its corresponding state ( |0001>) measurement probability. 
Other conventional considerations include biasing the tonic such that it is the most likely to be measured, and discriminating against the sharp4 of the key (|0110>) since this interval (known as the tritone) is very dissonant and was considered to be a work of the devil during the era of Beethoven. 
Another development toward producing more accurate compositions is allowing the last four qubit states to correspond to different rest durations.
These were biased such that the states encoding the shorter rests are more likely to be measured than the half rest and whole rest states. 
The final wavefunction is attached as an image in this folder. 

The most direct way to implement non-Hadamard measurement probabilities is to employ the Ry(𝜃) gate. 
Acting this gate on |0> is equivalent to cos(𝜃/2)|0> + sin(𝜃/2)|1> and -sin(𝜃/2)|0> + cos(𝜃/2)|1> if applied to |1>. 
The quantum circuit for this algorithm takes full advantage of that property.
