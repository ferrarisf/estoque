
# produtos/servico.py — as regras de produtos e estoque

from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as repo


# Qualquer pessoa logada vê o estoque
def listar(quem):
    if not quem.pode("ver_produtos"):
        raise proibido()
    return repo.almoxarifado().listar()


# Dar entrada no estoque
def entrada(quem, codigo, qtd):
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")

    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")

    almoxarifado = repo.almoxarifado()

    if not almoxarifado.entrada(codigo, qtd):
        raise nao_encontrado("Produto não encontrado.")

    return almoxarifado.listar()


# Dar saída no estoque
def saida(quem, codigo, qtd):
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")

    produto = repo.buscar(codigo)

    if not produto:
        raise nao_encontrado("Produto não encontrado.")

    if not produto.saida(qtd):
        raise recusado(
            "Saldo insuficiente: há "
            + str(produto.quantidade)
            + " em estoque."
        )

    return repo.almoxarifado().listar()


# produtos/servico.py — as regras de produtos e estoque

from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as repo


# Qualquer pessoa logada vê o estoque
def listar(quem):
    if not quem.pode("ver_produtos"):
        raise proibido()
    return repo.almoxarifado().listar()


# Registra a entrada de produtos
def entrada(quem, codigo, qtd):
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")

    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")

    almoxarifado = repo.almoxarifado()

    if not almoxarifado.entrada(codigo, qtd):
        raise nao_encontrado("Produto não encontrado.")

    produto = repo.buscar(codigo)
    return produto.listar_produtos()


# Registra a saída de produtos
def saida(quem, codigo, qtd):
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")

    produto = repo.buscar(codigo)

    if produto is None:
        raise nao_encontrado("Produto não encontrado.")

    if not produto.saida(qtd):
        raise recusado(
            "Saldo insuficiente: há "
            + str(produto.quantidade)
            + " em estoque."
        )

    return produto.listar_produtos()




from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as repo


# Qualquer pessoa logada vê o estoque
def listar(quem):
    if not quem.pode("ver_produtos"):
        raise proibido()
    return repo.almoxarifado().listar()
