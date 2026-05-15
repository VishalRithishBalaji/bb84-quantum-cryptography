import matplotlib.pyplot as plt

def simple_plot(x, ys, labels, title):
    for y, label in zip(ys, labels):
        plt.plot(x, y, marker='o', label=label)

    plt.title(title)
    plt.legend()
    plt.grid()
    plt.show()
