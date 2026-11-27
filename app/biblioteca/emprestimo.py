# def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
#     if dias_atraso <= 0:
#         return 0.00

#     if dias_atraso <= 7:
#         return dias_atraso * 1.5

#     if dias_atraso == 1 or dias_atraso <= 7:
#         return dias_atraso * 3.0
#     else:
#         return (dias_atraso * 3.0) + 5
# def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:

#     LIMITE_ATRASO_LEVE = 7
#     VALOR_DIARIE_LEVE = 1.50
#     VALOR_DIARIE__GRAVE = 3.00
#     TAXA_FIXA_GRAVE = 5.00

#     if dias_atraso <= 0:
#         return 0.00
#     elif dias_atraso <= LIMITE_ATRASO_LEVE:
#         valor = dias_atraso * VALOR_DIARIE_LEVE
#     else:
#         valor = (dias_atraso * VALOR_DIARIE__GRAVE) + TAXA_FIXA_GRAVE
    
#     return round(valor,2)
    



 
VALOR_HORA_CURTA = 4.0
VALOR_HORA_LONGA = 2.5
TAXA_CONSERVACAO = 6.0
TETO_MAXIMO_DIARIO = 50.0

FATORES_PERFIL = {
    "visitante": 1.0,
    "aluno": 0.5,
    "professor": 0.7
}
def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    if perfil_leitor == "PROFESSOR":
        if valor == perfil_leitor * 0.5
   

    return round(valor, 2)

    # TETO_MAXIMO_DIARIO = 60.0
 