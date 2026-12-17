import numpy as np
import matplotlib.pyplot as plt

# Generate the data
x = np.linspace(0.1, 10, 100)
y = np.log(x)

# Plot
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Graph of the Logarithmic Function y = log(x)')
plt.grid(True)
plt.show()