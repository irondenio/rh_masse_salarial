TAUX_CNPS_EMPLOYE = 0.042
TAUX_CNPS_EMPLOYEUR = 0.082
TAUX_CCF = 0.01
TAUX_TDL = 0.01

def calcul_irpp(salaire_imposable):
    if salaire_imposable <= 62000:
        return 0
    elif salaire_imposable <= 166667:
        return salaire_imposable * 0.10
    elif salaire_imposable <= 250000:
        return salaire_imposable * 0.15
    elif salaire_imposable <= 416667:
        return salaire_imposable * 0.25
    else:
        return salaire_imposable * 0.35
