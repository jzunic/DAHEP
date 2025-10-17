import numpy as np
import math


class Boson:
    def __init__(self, name, spin, momentum):
        self.isFermion = False
        self.name = name
        self.spin = spin
        self.momentum = momentum
    def PrintInfo(self,):
        print(self.name, self.spin, self.momentum, self.isFermion)

class Higgs(Boson):
    MassSigma = 1
    def __init__(self, name, spin, momentum, MassMean):
        super().__init__(name, spin, momentum)
        self.MassMean = MassMean
    def Energy(self):
        mass = np.random.normal(self.MassMean, self.MassSigma, 1)
        E = math.sqrt(mass**2 + self.momentum**2)
        return E
