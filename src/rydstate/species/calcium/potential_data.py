from rydstate.species.potential import PotentialCoulomb, PotentialFei2009



class PotentialCoulombCalcium40(PotentialCoulomb):
    species = "Ca40"
    is_default = True

#class _PotentialFei2009CalciumAbstract(PotentialFei2009):
#    is_default = True
#
#    model_potential_parameter_fei_2009 = (0.9959, 16.9567, 0.2648, 0.1439)
#
#
#class PotentialFei2009Calcium40(_PotentialFei2009CalciumAbstract):
#    species = "Ca40"
