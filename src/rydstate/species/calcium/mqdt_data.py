from __future__ import annotations

from typing import ClassVar

from rydstate.angular.core_ket import CoreKet
from rydstate.angular.utils import Unknown
from rydstate.species.mqdt import MQDT
from rydstate.species.mqdt_model import get_model_classes
from rydstate.species.calcium import ca40_eigen_channel_model_data


class MQDTCalcium40(MQDT):
    """MQDT models for Ca40  

    
    """

    species = "Ca40"
    tag = "HomeMade"
    is_default = True

    # From NIST
    # I =  1_478_154_283(41) MHz (= 49305.919611 1/cm)
    # 
    ionization_threshold_dict: ClassVar = {
        CoreKet(i_c=0, n_c=4, l_c=0, j_c=0.5): ( 1_478_154_283, "MHz"),
    }
    model_classes = get_model_classes(ca40_eigen_channel_model_data, species)


