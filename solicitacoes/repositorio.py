solicitacoes/repositorio.py — parte 1 (pronta)
# solicitacoes/repositorio.py — onde as solicitações de compra ficam guardadas
# Agora no MySQL, em três tabelas: solicitacoes (o pedido), solicitacao_itens
# e solicitacao_historico. As funções têm o mesmo nome de quando era lista.
from datetime import date
from banco.conexao import conectar
from solicitacoes.solicitacao import SolicitacaoCompra
# O começo de todo SELECT da tabela solicitacoes (para não repetir)
_COLUNAS = ("SELECT numero, unidade, solicitante, supervisor, status "
 "FROM solicitacoes")
# Próximo número no formato do sistema: 2026-0001, 2026-0002...
# Olha o maior número do ano que já está no banco e soma 1.
def proximo_numero():
 ano = str(date.today().year)
 with conectar() as conexao:
 with conexao.cursor() as cursor:
 cursor.execute("SELECT MAX(numero) FROM solicitacoes "
 "WHERE numero LIKE %s", (ano + "-%",))
 ultimo = cursor.fetchone()[0]
 if ultimo is None: # nenhum pedido neste ano
 sequencia = 1
 else: # "2026-0002" 2 3 → →
 sequencia = int(ultimo.split("-")[1]) + 1
 return ano + "-" + str(sequencia).zfill(4)
# Busca os itens e o histórico de uma linha e monta o objeto
def _montar(cursor, linha):
 cursor.execute("SELECT codigo, nome, quantidade FROM solicitacao_itens "
 "WHERE numero = %s ORDER BY ordem", (linha["numero"],))
 itens = cursor.fetchall()
 cursor.execute("SELECT status, quem, nota FROM solicitacao_historico "
 "WHERE numero = %s ORDER BY ordem", (linha["numero"],))
 historico = cursor.fetchall()
 return SolicitacaoCompra.do_banco(linha, itens, historico)
