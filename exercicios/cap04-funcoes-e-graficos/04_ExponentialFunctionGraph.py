import numpy as np
import matplotlib.pyplot as plt

# Generate the data
x = np.linspace(-2, 2, 100)
y = np.exp(x)

# Plot
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Graph of the Exponential Function y = e^x')
plt.grid(True)
plt.show()