# ==============================================================================
# PROVA PRATICA DE QTS (4 BIMESTRE): DESENVOLVIMENTO GUIADO POR TESTES (TDD)
#
# Ciclo 1: Escreva primeiro os testes para as regras base de dias de atraso
#          (Fase Red), implemente a funcao em app/biblioteca/emprestimo.py
#          (Fase Green) e refatore com constantes (Fase Refactor).
#
# Ciclo 2: Adicione os novos testes para os descontos por perfil_leitor e
#          teto maximo de 60.0 reais (Fase Novo Red), implemente a regra
#          (Fase Novo Green) e refatore com dicionario (Fase Novo Refactor).
# ==============================================================================

from app.biblioteca.emprestimo import calcular_multa_atraso

def test_entrada_invalida():
    assert calcular_multa_atraso(0) == 0.00

def test_multa_atraso_leve_de_1_a_7_dias():
    assert calcular_multa_atraso(4) == 6.00

def test_atraso_prolongado_de_7_dias():
    assert calcular_multa_atraso(15) == 50.0

#  calculo: (8 * 3.00) + 5.00 = 29.010


