# Imports
import numpy as np
import matplotlib.pyplot as plt

# Generate the data
x = np.linspace(5, 10, 100)
y = 2 * x + 3

# Plot
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Graph of the Linear Function y = 2x + 3')
plt.grid(True)
plt.show()