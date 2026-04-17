import pytest
from app.pagamentos import (
    calcular_desconto,
    aplicar_juros_atraso,
    validar_metodo_pagamento,
    processar_reembolso
)

def test_calcular_desconto():
    # Arrange
    valor = 300
    percentual = 10

    # Act
    resultado = calcular_desconto(valor, percentual)

    # Assert
    assert resultado == 270  # 10% de 300 = 30 → 300 - 30


def test_aplicar_juros_atraso():
    # Arrange
    valor_pago = 100
    dias_atraso = 5
    dias_sem_atraso = 0

    # Act
    resultado_com_atraso = aplicar_juros_atraso(valor_pago, dias_atraso)
    resultado_sem_atraso = aplicar_juros_atraso(valor_pago, dias_sem_atraso)

    # Assert
    assert resultado_com_atraso == 105.0  # 1% ao dia → 5% = +5
    assert resultado_sem_atraso == 100.0


def test_validar_metodo_pagamento():
    # Arrange
    metodo_pix = "pix"
    metodo_credito = "cartao_credito"
    metodo_debito = "cartao_debito"
    metodo_invalido = "cheque"
    metodo_vazio = ""

    # Act
    res_pix = validar_metodo_pagamento(metodo_pix)
    res_credito = validar_metodo_pagamento(metodo_credito)
    res_debito = validar_metodo_pagamento(metodo_debito)
    res_invalido = validar_metodo_pagamento(metodo_invalido)
    res_vazio = validar_metodo_pagamento(metodo_vazio)

    # Assert
    assert res_pix is True
    assert res_credito is True
    assert res_debito is True
    assert res_invalido is False
    assert res_vazio is False


def test_processar_reembolso():
    # Arrange
    valor_pago = 200.00
    valor_limite = 200.00       # Caso de Valor Limite
    valor_estourado = 201.00    # Caso de Valor Limite
    valor_valido = 50.00

    # Act
    resultado_limite = processar_reembolso(valor_pago, valor_limite)
    resultado_estourado = processar_reembolso(valor_pago, valor_estourado)
    resultado_valido = processar_reembolso(valor_pago, valor_valido)

    # Assert
    assert resultado_limite == 0.00
    assert resultado_estourado == -1
    assert resultado_valido == 150.00