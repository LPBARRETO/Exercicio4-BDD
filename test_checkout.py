# Cenário: Cliente realiza pagamento via Pix com sucesso para evitar a fila.
# Dado que o cliente escaneou o livro "Engenharia de Software" que custa R$ 50,00
# E o livro está disponível no estoque
# Quando o cliente escolhe pagar via "PIX"
# Então o sistema deve aprovar a compra
# E o estoque do livro deve ser reduzido em 1

import unittest

#biblioteca unittest.mock embutida no Python para simular o banco de dados e o gateway de pagamento
#(já que estamos no topo e essas bases ainda não existem)
from unittest.mock import MagicMock

from checkout import CheckoutService


class TestCheckoutBDD(unittest.TestCase):

    def test_pagamento_pix_com_sucesso(self):
        # DADO (Given) que o cliente escaneou o livro e ele está no estoque
        banco_dados_mock = MagicMock()
        banco_dados_mock.consultar_estoque.return_value = {"titulo": "Engenharia de Software", "preco": 50.00,
                                                           "quantidade": 1}

        # E (And) o sistema de pagamento via Pix está operante
        pagamento_mock = MagicMock()
        pagamento_mock.processar_pix.return_value = True

        # Inicializo o nosso serviço principal (Top-level) injetando as dependências falsas (Mocks)
        servico = CheckoutService(banco_dados_mock, pagamento_mock)

        # QUANDO (When) o cliente finaliza a compra via PIX
        resultado = servico.finalizar_compra(id_livro=1, metodo_pagamento="PIX")

        # ENTÃO (Then) o sistema deve aprovar a compra
        self.assertEqual(resultado["status"], "Compra Aprovada")

        # E (And) verificar se o sistema tentou dar baixa no estoque
        banco_dados_mock.reduzir_estoque.assert_called_once_with(1)

        # E (And) verificar se o pagamento foi chamado com o valor correto
        pagamento_mock.processar_pix.assert_called_once_with(50.00)


if __name__ == '__main__':
    unittest.main()
