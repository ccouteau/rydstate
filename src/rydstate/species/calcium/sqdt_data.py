from typing import ClassVar

from rydstate.species.sqdt import SQDT


class SQDTCalcium40(SQDT):
    species = "Ca40"
    is_default = True
    nist_data_file = "nist_data.csv"

    # 
    ionization_energy = (1_478_154_283, "MHz")

    # -- [1] Vaillant et al. 2012, J. Phys. B: At. Mol. Opt. Phys. 45, 135004
    #        Long-range Rydberg-Rydberg interactions in calcium, strontium and ytterbium (Table 1)
    quantum_defects: ClassVar = {
        # singlet
        (0, 0.0, 0): [2.337930, -3.96, 0.0, 0.0, 0.0],    # 4sns 1S0 [1]
        (1, 1.0, 0): [1.885584, -0.114, -23.8, 0.0, 0.0], # 4snp 1P1 [1]
        # 4snd 1D2 omitted in SQDT (highly perturbed series, handled by MQDT)
        (3, 3.0, 0): [0.09864, -1.29, 0.0, 0.0, 0.0],     # 4snf 1F3 [1]
        # triplet
        (0, 1.0, 1): [2.440956, 0.350, 0.0, 0.0, 0.0],    # 4sns 3S1 [1]
        (1, 1.0, 1): [1.964709, 0.228, 0.0, 0.0, 0.0],    # 4snp 3P1 [1]
        (1, 2.0, 1): [1.9549, 2.5, -160.0, 0.0, 0.0],     # 4snp 3P2 (-16 x 10^1) [1]
        (2, 1.0, 1): [0.8833, -0.02, 0.0, 0.0, 0.0],      # 4snd 3D1 [1]
        (2, 2.0, 1): [0.8859, 0.13, 0.0, 0.0, 0.0],       # 4snd 3D2 [1]
    }
