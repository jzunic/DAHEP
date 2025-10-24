import uproot
import numpy as np
from typing import Any
import matplotlib
import matplotlib.pyplot as plt
matplotlib.use("Agg")

def p(pt, phi, eta):
    px = pt*np.cos(phi)
    py = pt*np.sin(phi)
    pz = pt*np.sinh(eta)
    pArray = np.array([px, py, pz])
    return pArray

file = uproot.open("/home/public/data/ggH125/ZZ4lAnalysis.root")
tree: Any = file["ZZTree"]["candTree"]

LepPt = tree["LepPt"].array(library = "np")
LepEta = tree["LepEta"].array(library = "np")
LepPhi = tree["LepPhi"].array(library = "np")

Z1M_array = []
HiggsM_array = []


for i in range(len(LepPt)):

    Lep1p = p(LepPt[i][0], LepPhi[i][0], LepEta[i][0])
    Lep2p = p(LepPt[i][1], LepPhi[i][1], LepEta[i][1])
    Z1p = Lep1p + Lep2p
    Z1E = np.linalg.norm(Lep1p) + np.linalg.norm(Lep2p)
    Z1M = np.sqrt(Z1E**2 - np.linalg.norm(Z1p)**2)

    Lep3p = p(LepPt[i][2], LepPhi[i][2], LepEta[i][2])
    Lep4p = p(LepPt[i][3], LepPhi[i][3], LepEta[i][3])
    Z2p = Lep3p + Lep4p
    Z2E = np.linalg.norm(Lep3p) + np.linalg.norm(Lep4p)
    Z2M = np.sqrt(Z2E**2 - np.linalg.norm(Z2p)**2)

    Higgsp = Z1p + Z2p
    HiggsM = np.sqrt((Z1E + Z2E)**2 - np.linalg.norm(Higgsp)**2)

    Z1M_array.append(Z1M)
    HiggsM_array.append(HiggsM)
    

plt.hist(Z1M_array, bins=50, range=(75, 100), color='blue', edgecolor='blue')
plt.hist(HiggsM_array, bins=50, range=(90, 150), color='red', edgecolor='red')
plt.legend([
    "Z boson",
    "Higgs boson"
])


plt.xlabel('Invariant Mass [GeV]')
plt.ylabel('Number of Events')
plt.savefig("histogram.png")