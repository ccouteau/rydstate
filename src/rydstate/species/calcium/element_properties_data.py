from abc import ABC
from typing import ClassVar

from rydstate.species.element_properties import ElementProperties


class _ElementPropertiesCalciumAbstract(ElementProperties, ABC):
    Z = 20
    number_valence_electrons = 2
    ground_state_shell = (4, 0)
    additional_allowed_shells: ClassVar = [(3, 2)] # same as for strontium
    core_electron_configuration = "4s"



class ElementPropertiesCalcium40(_ElementPropertiesCalciumAbstract):
    species = "Ca40"
    i_c = 0

    mass_number = 40.0
    atomic_mass_u = 39.962591 # wikipedia
    nuclear_dipole = 0.0
