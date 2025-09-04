
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 200)
y1 = x**2
y2 = x**3

fig, ax = plt.subplots()
ax.plot(x, y1, 'r', label = r'$y_1 = x^2$', linewidth = 2)
ax.plot(x, y2, 'k--', label = r'$y_2 = x^3$')
ax.legend(loc = 2)
ax.set_xlabel(r'$x$', fontsize = 18)
ax.set_ylabel(r'$y$', fontsize = 18)
ax.set_title("My Figure")
plt.show()

fig.savefig('firstplot.png')