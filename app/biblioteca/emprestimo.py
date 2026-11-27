def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    if dias_atraso <= 0:
        return 0.00

    if dias_atraso == 1 or dias_atraso <= 7:
        return dias_atraso * 1.5

    if dias_atraso > 7 :
        return dias_atraso * 3.0
    else:
        return (dias_atraso * 3.0) + 5

    