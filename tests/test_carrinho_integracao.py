import sqlite3
import pytest
from app.carrinho_db import criar_tabela, adicionar_item, listar_itens, calcular_total, limpar_carrinho

# ──────────────────────────────────────────
# FIXTURE: cria um banco em memória para cada teste
# ──────────────────────────────────────────
@pytest.fixture
def db():
    conn = sqlite3.connect(":memory:")  # banco vive só na RAM
    criar_tabela(conn)                  # cria a estrutura
    yield conn                          # entrega para o teste
    conn.close()                        # destrói o banco ao fim


# ══════════════════════════════════════════
# MISSÃO 1 — Inserção e persistência
# ══════════════════════════════════════════

def test_item_persiste_no_banco(db):
    # Arrange: insere um item
    adicionar_item(db, "Notebook", 3500.00, 1)

    # Act: recupera os itens
    itens = listar_itens(db)

    # Assert: o item está lá com os dados corretos
    assert len(itens) == 1
    assert itens[0]["nome"] == "Notebook"
    assert itens[0]["preco"] == 3500.00
    assert itens[0]["quantidade"] == 1


def test_multiplos_itens_persistem(db):
    # Arrange: insere 3 itens distintos
    adicionar_item(db, "Mouse", 150.00, 1)
    adicionar_item(db, "Teclado", 300.00, 1)
    adicionar_item(db, "Monitor", 1200.00, 1)

    # Act: lista os itens
    itens = listar_itens(db)

    # Assert: exatamente 3 itens retornados
    assert len(itens) == 3


def test_preco_negativo_lanca_value_error(db):
    # Assert: ValueError deve ser lançado ao inserir preço negativo
    with pytest.raises(ValueError):
        adicionar_item(db, "Produto Inválido", -10.00, 1)


# ══════════════════════════════════════════
# MISSÃO 2 — Cálculo de total
# ══════════════════════════════════════════

def test_carrinho_vazio_retorna_zero(db):
    # Arrange: banco vazio (nenhum insert)
    # Act + Assert: calcular_total retorna 0.0
    assert calcular_total(db) == 0.0


def test_total_considera_quantidade(db):
    # Arrange: insere 3 unidades de R$ 50,00
    adicionar_item(db, "Caneta", 50.00, 3)

    # Assert: total == 150.0 (preco × quantidade)
    assert calcular_total(db) == 150.0


def test_total_multiplos_itens(db):
    # Arrange: 3 itens com preços e quantidades diferentes
    adicionar_item(db, "Caderno", 25.00, 2)   # 50.00
    adicionar_item(db, "Mochila", 200.00, 1)  # 200.00
    adicionar_item(db, "Régua", 5.00, 4)      # 20.00

    # Assert: total == soma correta (270.0)
    assert calcular_total(db) == 270.0


# ══════════════════════════════════════════
# MISSÃO 3 — Limpeza do carrinho
# ══════════════════════════════════════════

def test_limpar_remove_todos_os_itens(db):
    # Arrange: adiciona 2 itens
    adicionar_item(db, "Produto A", 100.00, 1)
    adicionar_item(db, "Produto B", 200.00, 1)

    # Act: limpa o carrinho
    limpar_carrinho(db)

    # Assert: lista vazia e total zero
    assert listar_itens(db) == []
    assert calcular_total(db) == 0.0


def test_pode_adicionar_apos_limpar(db):
    # Arrange: adiciona, limpa, adiciona de novo
    adicionar_item(db, "Item Antigo", 500.00, 1)
    limpar_carrinho(db)
    adicionar_item(db, "Item Novo", 99.00, 1)

    # Assert: somente o último item existe
    itens = listar_itens(db)
    assert len(itens) == 1
    assert itens[0]["nome"] == "Item Novo"