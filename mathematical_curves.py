import numpy as np
import matplotlib.pyplot as plt
def curves():
    x = np.linspace(-5,5,100)
    y1 = np.sin(x)
    y2 = np.cos(x)
    y3 = x**2
    y4 = np.exp(x)
    plt.plot(x,y1, label ="sine curve")
    plt.plot(x,y2, label ="cosine curve")
    plt.plot(x,y3, label ="polynomial curve")
    plt.plot(x,y4, label ="exponential curve")
    plt.title("Mathematical Curves")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.legend()
    plt.show()
    plt.grid()
curves()
