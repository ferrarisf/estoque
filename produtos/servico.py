
# produtos/servico.py — as regras de produtos e estoque

from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as repo
# Qualquer pessoa logada vê o estoque
def listar(quem):
    if not quem.pode("ver_produtos"):
        raise proibido()
    return repo.almoxarifado().listar()


# Entrada de produtos no estoque
def entrada(quem, codigo, qtd):
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")

    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")

    if not repo.almoxarifado().entrada(codigo, qtd):
        raise nao_encontrado("Produto não encontrado.")

    produto = repo.buscar(codigo)

    return produto.listar_produtos()


# Saída de produtos do estoque
def saida(quem, codigo, qtd):
    if not quem.pode("movimentar_estoque"):
        raise proibido("almoxarifado movimenta o estoque.")

    produto = repo.buscar(codigo)

    if produto is None:
        raise nao_encontrado("Produto não")

    if not produto.saida(qtd):
        raise recusado(
            "Saldo insuficiente: há "
            + str(produto.quantidade)
            + " em estoque."
        )

    return produto.listar_produtos()
