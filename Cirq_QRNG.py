!pip install qiskit qiskit-aer --quiet
!pip install cirq --quiet

import time
import cirq
from qiskit import QuantumCircuit
from qiskit_aer import Aer

print("QRNG Benchmark\n")

## Cirq Benchmarking
start_time = time.time()

# Pick a qubit
qubit = cirq.GridQubit(0, 0)

# Create a simple circuit: X gate + measurement
circuit = cirq.Circuit(
    cirq.X(qubit)**0.5,
    cirq.measure(qubit, key='m')
)
print("Cirq Circuit:\n", circuit)

# Run simulation
simulator = cirq.Simulator()
result = simulator.run(circuit, repetitions=20)

elapsed_cirq = time.time() - start_time
print("\nCirq Results:")
print(result)
print(f"Execution Time (Cirq): {elapsed_cirq:.6f} seconds\n")

## Qiskit QRNG
start_time = time.time()

num_bits = 16

# Create a 1-qubit, 1-classical-bit circuit
qc = QuantumCircuit(1, 1)
qc.h(0)
qc.measure(0, 0)

# Run the circuit on Qiskit's Aer simulator
backend = Aer.get_backend('qasm_simulator')
job = backend.run(qc, shots=num_bits)
counts = job.result().get_counts()

# Combine results into random bits
random_bits = ""
for outcome, count in counts.items():
    random_bits += outcome * count

random_bits = random_bits[:num_bits]
random_number = int(random_bits, 2)

elapsed_qiskit = time.time() - start_time

print("Qiskit Results:")
print("Random bits:  ", random_bits)
print("Random number:", random_number)
print(f"Execution Time (Qiskit): {elapsed_qiskit:.6f} seconds\n")

print("Benchmark Summary: ")
print(f"Cirq time:   {elapsed_cirq:.6f} s")
print(f"Qiskit time: {elapsed_qiskit:.6f} s")
