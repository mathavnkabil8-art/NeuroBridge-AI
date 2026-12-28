# 10. References and Bibliography — NeuroBridge AI

## Academic Literature & Textbook Bibliography

This bibliography compiles the seminal scientific literature, textbooks, and software publications that informed the theoretical modeling, numerical algorithms, and architecture of **NeuroBridge AI**.

---

## 1. Computational Neuroscience & Electrophysiology

1. **Lapicque, L. (1907).** *Recherches quantitatives sur l'excitation électrique des nerfs traitée comme une polarisation.* Journal de Physiologie et de Pathologie Générale, 9, 620–635.
   - *Significance:* First historical formulation of the Leaky Integrate-and-Fire model treating the cell membrane as a leaky capacitor with an excitation threshold.

2. **Hodgkin, A. L., & Huxley, A. F. (1952).** *A quantitative description of membrane current and its application to conduction and excitation in nerve.* The Journal of Physiology, 117(4), 500–544.
   - *Significance:* Foundational Nobel Prize-winning biophysical model detailing voltage-dependent sodium and potassium ion conductances across the squid giant axon.

3. **Gerstner, W., & Kistler, W. M. (2002).** *Spiking Neuron Models: Single Neurons, Populations, Plasticity.* Cambridge University Press.
   - *Significance:* Definitive textbook detailing analytical solutions, threshold adaptations, and refractory periods for integrate-and-fire models.

4. **Dayan, P., & Abbott, L. F. (2001).** *Theoretical Neuroscience: Computational and Mathematical Modeling of Neural Systems.* MIT Press.
   - *Significance:* Comprehensive reference on single-compartment neural modeling, $f$-$I$ curve derivations, and synaptic transmission mathematics.

5. **Izhikevich, E. M. (2007).** *Dynamical Systems in Neuroscience: The Geometry of Excitability and Bursting.* MIT Press.
   - *Significance:* Mathematical exploration of bifurcations, refractory recovery dynamics, and phase-plane analysis in biological neurons.

6. **Kandel, E. R., Schwartz, J. H., Jessell, T. M., Siegelbaum, S. A., & Hudspeth, A. J. (2013).** *Principles of Neural Science* (5th ed.). McGraw-Hill Education.
   - *Significance:* Standard medical reference for anatomical regions, saltatory conduction at the Nodes of Ranvier, and synaptic vesicle exocytosis.

7. **Rall, W. (1962).** *Theory of physiological properties of dendrites.* Annals of the New York Academy of Sciences, 96(4), 1071–1092.
   - *Significance:* Classical core cable theory governing passive electrotonic potential propagation along cylindrical neuronal processes.

---

## 2. Artificial Neural Networks & Bio-Inspired AI

8. **McCulloch, W. S., & Pitts, W. (1943).** *A logical calculus of the ideas immanent in nervous activity.* The Bulletin of Mathematical Biophysics, 5(4), 115–133.
   - *Significance:* First computational model of the artificial neuron utilizing threshold binary logic gates.

9. **Rosenblatt, F. (1958).** *The perceptron: A probabilistic model for information storage and organization in the brain.* Psychological Review, 65(6), 386–408.
   - *Significance:* Introduction of the continuous weighted-sum Perceptron model with adaptive learning weights.

10. **Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986).** *Learning representations by back-propagating errors.* Nature, 323(6088), 533–536.
    - *Significance:* Mathematical formulation of the backpropagation algorithm for training multi-layer neural networks via continuous gradient descent.

11. **Goodfellow, I., Bengio, Y., & Courville, A. (2016).** *Deep Learning.* MIT Press.
    - *Significance:* Modern reference analyzing activation functions (Sigmoid, Tanh, ReLU) and comparing rate-based artificial networks to biological computation.

12. **Bi, G. Q., & Poo, M. M. (1998).** *Synaptic modifications in cultured hippocampal neurons: Dependence on spike timing and biophysical properties.* Journal of Neuroscience, 18(24), 10464–10472.
    - *Significance:* Experimental characterization of Spike-Timing-Dependent Plasticity (STDP) in mammalian biological synapses.

---

## 3. Scientific Computing & Software Architecture

13. **Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020).** *Array programming with NumPy.* Nature, 585(7825), 357–362.
    - *Significance:* Primary array computing engine utilized for millisecond-resolution discretized ODE simulation.

14. **McKinney, W. (2010).** *Data Structures for Statistical Computing in Python.* Proceedings of the 9th Python in Science Conference (SciPy 2010), 51–56.
    - *Significance:* Reference for tabular data manipulation, parameter logging, and CSV telemetry serialization via Pandas.

15. **Plotly Technologies Inc. (2025).** *Collaborative Data Science and Scientific Graphing Library.*
    - *URL:* https://plotly.com/python/
    - *Significance:* Interactive WebGL/HTML5 scientific graphing framework powering the membrane potential traces and comparative subplots.

16. **Streamlit Inc. (2025).** *The fastest way to build and share data apps.*
    - *URL:* https://docs.streamlit.io/
    - *Significance:* Web application framework powering the reactive laboratory dashboard and headless integration test harness.

17. **Krekel, H., et al. (2024).** *pytest: Simple powerful testing with Python.*
    - *URL:* https://docs.pytest.org/
    - *Significance:* Testing framework executing the 46 automated unit, numerical, and integration test suites.
