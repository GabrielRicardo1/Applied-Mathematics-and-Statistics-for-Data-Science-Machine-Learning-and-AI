import numpy as np
import matplotlib.pyplot as plt

# Generate the data
x = np.linspace(0, 2 * np.pi, 100)
y = np.sin(x)

# Plot
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Graph of the Sinusoidal Function y = sin(x)')
plt.grid(True)
plt.show()