from cProfile import label

import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats
from scipy import integrate as integrate


def prob1():
    x = np.linspace(-100, 100, 2000)

    mu = [1, 2, 3]
    sigma = [3, 2, 1]

    for mean, sig in zip(mu, sigma):
        y = stats.norm.pdf(x, mean, sig)

        plt.plot(x, y, label=r"$\mu$ = {0}, $\sigma$ = {1}".format(mean, sig))
        plt.xlim([-10, 10])

    plt.legend()
    plt.show()


def prob1_stats():
    sigma = 2
    mean = 200
    threshold = 205
    x = np.linspace(mean - 8 * sigma, mean + 8 * sigma, 10000)

    y = stats.norm.pdf(x, mean, sigma)

    indices = [i for i, j in enumerate(x) if j >= threshold]

    mask_y = [y[index] for index in indices]
    mask_x = [x[index] for index in indices]

    prob_205_or_more = integrate.simpson(mask_y, mask_x)
    print(prob_205_or_more)


def prob2():
    sigma = 1
    mean = 0
    x = np.linspace(-5, 5, 10000)
    y = stats.norm.pdf(x, mean, sigma)

    #    cdf = []
    #    x_interval = []
    #    y_interval = []
    #
    #    for i in range(len(x)):
    #        x_interval.append(x[i])
    #        y_interval.append(y[i])
    #
    #        integral = integrate.simpson(y_interval, x_interval)
    #        cdf.append(integral)
    cdf = integrate.cumulative_trapezoid(y, x, initial=0)
    plt.plot(x, cdf)
    plt.title(r"CDF of Gauss $\mu=0$, $\sigma=1$ on the segment [-5,5]")
    plt.show()


def pdf(x):
    return stats.norm.pdf(x, 0, 1)


def find_max_of_pdf(pdf, xmin, xmax):
    x = np.linspace(xmin, xmax, 10000)
    return 1.05 * float(max(pdf(el) for el in x))


def prob3(pdf, pdf_max, xmin, xmax):
    counter = 0

    while True:
        u = np.random.uniform(0, pdf_max)
        rand = np.random.uniform(xmin, xmax)
        counter += 1

        if u < pdf(rand):
            return [rand, counter]


def prob5(pdf, xmin, xmax):
    x = np.linspace(xmin, xmax, 10000)
    pdf_values = pdf(x)

    cdf = integrate.cumulative_trapezoid(pdf_values, x, initial=0)
    cdf = cdf / cdf[-1]

    u = [np.random.uniform() for i in range(int(1e4))]

    interpolated = np.interp(u, cdf, x)

    return interpolated


### PROBLEM 1
# prob1_stats()

###PROBLEM 2
# prob2()

### PROBLEMS 3 AND 4
# xmin = -5
# xmax = 5
# pdf_max = find_max_of_pdf(pdf, xmin, xmax)
# counter = 0
# accepted = []
#
# for i in range(int(1e4)):
#    result = prob3(pdf, pdf_max, xmin, xmax)
#    accepted.append(result[0])
#    counter += result[1]
#
# plt.title(r"{0} random numbers needed to generate $10^4$ samples".format(counter))
# plt.hist(accepted, bins=50)
# plt.xlim([xmin, xmax])
# plt.show()

### PROBLEM 5
xs = prob5(pdf, -5, 5)
plt.title(r"$10^4$ random numbers used to generate $10^4$ samples")
plt.hist(xs, bins=50)
plt.show()
