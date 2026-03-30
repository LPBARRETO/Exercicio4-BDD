class CheckoutService:
    # O serviço recebe as integrações prontas (Top-Down)
    def __init__(self, banco_dados, gateway_pagamento):
        self.db = banco_dados
        self.pagamento = gateway_pagamento

    def finalizar_compra(self, id_livro, metodo_pagamento):
        # 1. Consulta o estoque (Top-Down: chamando o método de baixo)
        livro = self.db.consultar_estoque(id_livro)

        if not livro or livro["quantidade"] < 1:
            return {"status": "Erro: Livro indisponível"}

        # 2. Processa o pagamento
        pagamento_aprovado = False
        if metodo_pagamento == "PIX":
            pagamento_aprovado = self.pagamento.processar_pix(livro["preco"])

        # 3. Finaliza a transação
        if pagamento_aprovado:
            self.db.reduzir_estoque(id_livro)
            return {"status": "Compra Aprovada"}
        else:
            return {"status": "Erro no pagamento"}