# ruff: noqa: RUF012, N801

from __future__ import annotations

import numpy as np

from rydstate.angular.angular_ket import AngularKetFJ, AngularKetLS
from rydstate.species.eigen_channel_model import EigenChannelModel

REFERENCE_VAILLANT_2012 = (
    "C. L. Vaillant, M. P. A. Jones, R. M. Potvliege, 2012, Long-range Ry-Ry interactions in Ca, Str and Ytb https://doi.org/10.1088/0953-4075/45/13/135004"
)

REFERENCE_NIST = ('Calculated via "Get defects from Nist.py" using same NIST data as SQDT')

class Ca40_S0_HighN(EigenChannelModel):
    species = "Ca40"
    name = "S J=0, nu > 10"
    f_tot, parity = (0, +1)
    nu_range = (10.0, np.inf)
    reference = REFERENCE_VAILLANT_2012

    inner_channels = [
        AngularKetLS(l_c=0, l_r=0, l_tot=0, s_tot=0, j_tot=0, species="Ca40"),  # "5sns 1S0"
    ]
    outer_channels = [
        AngularKetFJ(l_c=0, l_r=0, j_c=0.5, j_r=0.5, f_tot=0, species="Ca40"),
    ]

    eigen_quantum_defects = [
        [2.337930, -3.96, 0.0],
    ]


class Ca40_S1_HighN(EigenChannelModel):
    species = "Ca40"
    name = "S J=1, nu > 11"
    f_tot, parity = (1, +1)
    nu_range = (11.0, np.inf)
    reference = REFERENCE_VAILLANT_2012

    inner_channels = [
        AngularKetLS(l_c=0, l_r=0, l_tot=0, s_tot=1, j_tot=1, species="Ca40"),  # "5sns 3S1"
    ]
    outer_channels = [
        AngularKetFJ(l_c=0, l_r=0, j_c=0.5, j_r=0.5, f_tot=1, species="Ca40"),
    ]

    eigen_quantum_defects = [
        [2.440956, 0.350, 0.0],
    ]


# --------------------------------------------------------
# MQDT models valid at small n
# --------------------------------------------------------


# Deleted for Ca


# --------------------------------------------------------
# MQDT models valid at large n (continued)
# --------------------------------------------------------


class Ca40_P0_HighN(EigenChannelModel):
    species = "Ca40"
    name = "P J=0, nu > 7"
    f_tot, parity = (0, -1)
    nu_range = (7.0, np.inf)
    reference = REFERENCE_NIST

    inner_channels = [
        AngularKetLS(l_c=0, l_r=1, l_tot=1, s_tot=1, j_tot=0, species="Ca40"),  
    ]
    outer_channels = [
        AngularKetFJ(l_c=0, l_r=1, j_c=0.5, j_r=0.5, f_tot=0, species="Ca40"),
    ]

    eigen_quantum_defects = [
        [1.932754, 1.091436, 0.0],
    ]


class Ca40_P1_HighN(EigenChannelModel):
    species = "Ca40"
    name = "P J=1, nu > 5"
    f_tot, parity = (1, -1)
    nu_range = (5.0, np.inf)
    reference = REFERENCE_VAILLANT_2012

    inner_channels = [
        AngularKetLS(l_c=0, l_r=1, l_tot=1, s_tot=0, j_tot=1, species="Ca40"),  # "5snp 1P1"
        AngularKetLS(l_c=0, l_r=1, l_tot=1, s_tot=1, j_tot=1, species="Ca40"),  # "5snp 3P1"
    ]
    outer_channels = [
        AngularKetFJ(l_c=0, l_r=1, j_c=0.5, j_r=0.5, f_tot=1, species="Ca40"),
        AngularKetFJ(l_c=0, l_r=1, j_c=0.5, j_r=1.5, f_tot=1, species="Ca40"),
    ]

    eigen_quantum_defects = [
        [1.885584, -0.114, -23.8],
        [1.964709, 0.228, 0.0],
    ]


class Ca40_P2_HighN(EigenChannelModel):
    species = "Ca40"
    name = "P J=2, nu > 5"
    f_tot, parity = (2, -1)
    nu_range = (5.0, np.inf)
    reference = REFERENCE_VAILLANT_2012

    inner_channels = [
        AngularKetLS(l_c=0, l_r=1, l_tot=1, s_tot=1, j_tot=2, species="Ca40"),  # "5snp 3P2"
    ]
    outer_channels = [
        AngularKetFJ(l_c=0, l_r=1, j_c=0.5, j_r=1.5, f_tot=2, species="Ca40"),
    ]

    eigen_quantum_defects = [
        [1.9549, 2.5, -160.0],
    ]


class Ca40_D1_HighN(EigenChannelModel):
    species = "Ca40"
    name = "D J=1, nu > 17"
    f_tot, parity = (1, +1)
    nu_range = (17.0, np.inf)
    reference = REFERENCE_VAILLANT_2012

    inner_channels = [
        AngularKetLS(l_c=0, l_r=2, l_tot=2, s_tot=1, j_tot=1, species="Ca40"),  # "5snd 3D1"
    ]
    outer_channels = [
        AngularKetFJ(l_c=0, l_r=2, j_c=0.5, j_r=1.5, f_tot=1, species="Ca40"),
    ]

    eigen_quantum_defects = [
        [0.832808, -3.015839, -177.751331], # Vaillant modifié par le développement du terme de correction 
    ]


class Ca40_D2_HighN(EigenChannelModel):
    species = "Ca40"
    name = "D J=2, nu > 25"
    f_tot, parity = (2, +1)
    nu_range = (25.0, np.inf)
    reference = REFERENCE_VAILLANT_2012

    inner_channels = [
        AngularKetLS(l_c=0, l_r=2, l_tot=2, s_tot=0, j_tot=2, species="Ca40"),  # "5snd 1D2"
        AngularKetLS(l_c=0, l_r=2, l_tot=2, s_tot=1, j_tot=2, species="Ca40"),  # "5snd 3D2"
    ]
    outer_channels = [
        AngularKetFJ(l_c=0, l_r=2, j_c=0.5, j_r=1.5, f_tot=2, species="Ca40"),
        AngularKetFJ(l_c=0, l_r=2, j_c=0.5, j_r=2.5, f_tot=2, species="Ca40"),
    ]

    eigen_quantum_defects = [
        [1.345657, -138.548126, 6417.756567],   # 4snd 1D2 (fit NIST n=15..45)
        [0.831746, -3.099796, -192.628151],     # 4snd 3D2  Vaillant modifié par le développement du terme de correction 
    ]
    #mixing_angles = [
    #    (0, 1, [-0.14]),
    #]


class Ca40_D3_HighN(EigenChannelModel):
    species = "Ca40"
    name = "D J=3, nu > 25"
    f_tot, parity = (3, +1)
    nu_range = (25.0, np.inf)
    reference = REFERENCE_NIST

    inner_channels = [
        AngularKetLS(l_c=0, l_r=2, l_tot=2, s_tot=1, j_tot=3, species="Ca40"),  # "5snd 3D3"
    ]
    outer_channels = [
        AngularKetFJ(l_c=0, l_r=2, j_c=0.5, j_r=2.5, f_tot=3, species="Ca40"),
    ]

    eigen_quantum_defects = [
        [0.896449, -26.965723, 1150.106618],
    ]


class Ca40_F2_HighN(EigenChannelModel):
    species = "Ca40"
    name = "F J=2, nu > 9"
    f_tot, parity = (2, -1)
    nu_range = (9.0, np.inf)
    reference = REFERENCE_NIST
    inner_channels = [
        AngularKetLS(l_c=0, l_r=3, l_tot=3, s_tot=1, j_tot=2, species="Ca40"),  # "5snf 3F2"
    ]
    outer_channels = [
        AngularKetFJ(l_c=0, l_r=3, j_c=0.5, j_r=2.5, f_tot=2, species="Ca40"),
    ]

    eigen_quantum_defects = [
        [0.100312, -0.368084, 0.0],
    ]


class Ca40_F3_HighN(EigenChannelModel):
    species = "Ca40"
    name = "F J=3, nu > 9"
    f_tot, parity = (3, -1)
    nu_range = (9.0, np.inf)
    reference = REFERENCE_VAILLANT_2012

    inner_channels = [
        AngularKetLS(l_c=0, l_r=3, l_tot=3, s_tot=0, j_tot=3, species="Ca40"),  # "5snf 1F3"
        AngularKetLS(l_c=0, l_r=3, l_tot=3, s_tot=1, j_tot=3, species="Ca40"),  # "5snf 3F3"
    ]
    outer_channels = [
        AngularKetFJ(l_c=0, l_r=3, j_c=0.5, j_r=2.5, f_tot=3, species="Ca40"),
        AngularKetFJ(l_c=0, l_r=3, j_c=0.5, j_r=3.5, f_tot=3, species="Ca40"),
    ]

    eigen_quantum_defects = [
        [0.09864, -1.29, 0.0],  # REFERENCE_VAILLANT_2012
        [0.099961, -0.361071, 0.0],  # REFERENCE_NIST
    ]


class Ca40_F4_HighN(EigenChannelModel):
    species = "Ca40"
    name = "F J=4, nu > 9"
    f_tot, parity = (4, -1)
    nu_range = (9.0, np.inf)
    reference = REFERENCE_NIST

    inner_channels = [
        AngularKetLS(l_c=0, l_r=3, l_tot=3, s_tot=1, j_tot=4, species="Ca40"),  # "5snf 3F4"
    ]
    outer_channels = [
        AngularKetFJ(l_c=0, l_r=3, j_c=0.5, j_r=3.5, f_tot=4, species="Ca40"),
    ]

    eigen_quantum_defects = [
        [0.099788, -0.360978, 0.0],
    ]
