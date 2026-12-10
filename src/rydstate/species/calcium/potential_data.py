from rydstate.species.potential import PotentialCoulomb, PotentialFei2009



class PotentialCoulombCalcium40(PotentialCoulomb):
    species = "Ca40"

class PotentialFei2009Calcium40(PotentialFei2009):
    species = "Ca40"
    is_default = True

    # fei 2009 delta, alpha, beta, gamma
    model_potential_parameter_fei_2009 = (0.9110, 4.667, 0.5935, 0.164)
