import numpy as np
import matplotlib.pyplot as plt

# Generate the data
x = np.linspace(-2, 6, 100)
y = x**2 - 4*x + 4

# Plot
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Graph of the Quadratic Function y = x^2 - 4x + 4')
plt.grid(True)
plt.show()