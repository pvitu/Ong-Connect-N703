# test_api.py

import unittest
import json
from app import app, estoque_doacoes # Importa a aplicação e o estoque simulado

class TestOngConnectAPI(unittest.TestCase):
    
    # Executado antes de CADA teste
    def setUp(self):
        # Configura a aplicação para modo de teste
        self.app = app.test_client()
        # Garante que o estoque simulado volte ao estado inicial antes de cada teste
        # ATENÇÃO: Em um projeto real, você usaria um banco de dados de teste
        global estoque_doacoes
        estoque_doacoes = {'Roupas': 50, 'Alimentos': 120}

    # --- Teste para GET /estoque (Endpoint principal 1) ---
    def test_get_estoque_sucesso(self):
        """Testa se o GET /estoque retorna status 200 e os dados corretos."""
        
        # 1. Faz a requisição GET
        response = self.app.get('/integracao/estoque')
        
        # 2. Verifica o status HTTP
        self.assertEqual(response.status_code, 200)
        
        # 3. Decodifica o JSON da resposta
        data = json.loads(response.data.decode('utf-8'))
        
        # 4. Verifica se a estrutura e o conteúdo estão corretos
        self.assertIn('estoque', data)
        self.assertEqual(len(data['estoque']), 2) # Verifica o número de itens
        self.assertTrue(any(item['tipo'] == 'Roupas' and item['quantidade'] == 50 for item in data['estoque']))


    # --- Teste para POST /doacao (Endpoint principal 2) ---
    def test_post_doacao_sucesso_novo_item(self):
        """Testa se o POST /doacao registra um item novo e retorna 201."""
        
        nova_doacao = {'tipo': 'Brinquedos', 'quantidade': 10}
        
        # 1. Faz a requisição POST
        response = self.app.post(
            '/integracao/doacao',
            data=json.dumps(nova_doacao),
            content_type='application/json'
        )
        
        # 2. Verifica o status HTTP 
        self.assertEqual(response.status_code, 201)
        
        # 3. Verifica se o estoque foi atualizado (Integração)
        self.assertEqual(estoque_doacoes.get('Brinquedos'), 10)


    # --- Teste para Tratamento de Erro (Requisito 4) ---
    def test_post_doacao_erro_quantidade_invalida(self):
        """Testa se o POST /doacao retorna erro 400 para quantidade inválida."""
        
        doacao_invalida = {'tipo': 'Roupas', 'quantidade': 0}
        
        response = self.app.post(
            '/integracao/doacao',
            data=json.dumps(doacao_invalida),
            content_type='application/json'
        )
        
        # Verifica se retornou 400 (Bad Request)
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data.decode('utf-8'))
        self.assertIn('quantidade deve ser um número inteiro positivo', data['mensagem'])
        # Verifica se o estoque NÃO foi alterado
        self.assertEqual(estoque_doacoes.get('Roupas'), 50) 
        

if __name__ == '__main__':
    unittest.main()