from decimal import Decimal, ROUND_HALF_UP

def calcular_imc(peso, altura):
    if altura == 0:
        raise ValueError("Altura deve ser maior que zero!")
    

    imc = Decimal(peso) / (Decimal(altura) ** 2)
    

    imc = imc.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    
    return float(imc)


def classificar_imc(imc):
    if imc < 18.5:
        return "abaixo do peso"
    elif 18.5 <= imc < 25:
        return "peso normal"
    elif 25 <= imc < 30:
        return "SOBREPESO"
    elif 30 <= imc < 35:
        return "OBESIDADE GRAU I"
    elif 35 <= imc < 40:
        return "OBESIDADE GRAU II"
    else:
        return "Obesidade grau III"
