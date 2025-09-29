import unittest
import json

# Importa o objeto 'app' do seu arquivo principal (app.py).
# Certifique-se de que a importação do seu app está correta.
from app import app, estoque_doacoes

class TestONGConnectAPI(unittest.TestCase):
    """
    Classe de Testes Unitários para a ONG Connect API.
    Utiliza o cliente de teste do Flask para simular requisições HTTP.
    """

    def setUp(self):
        """
        Configura o ambiente antes de cada teste.
        1. Configura o Flask para modo de teste.
        2. Cria um cliente de teste para simular as requisições.
        3. Define o estoque inicial (limpo) para garantir a isolação dos testes.
        """
        self.app = app.test_client()
        self.app.testing = True

        # Limpa o estoque e define um estado inicial consistente
        estoque_doacoes.clear()
        estoque_doacoes.update({
            "Roupas": 50,
            "Alimentos": 100
        })

    def test_1_post_doacao_sucesso_novo_item(self):
        """
        Testa o registro de uma nova doação para um item que não existe (ex: Livros).
        Espera-se o status 201 Created e a confirmação do novo item no estoque.
        """
        # Dados da nova doação
        nova_doacao = {
            "tipo": "Livros",
            "quantidade": 15
        }
        
        # Envia a requisição POST simulada
        response = self.app.post(
            '/integracao/doacao',
            data=json.dumps(nova_doacao),
            content_type='application/json'
        )
        
        # 1. Verifica o status HTTP
        self.assertEqual(response.status_code, 201)
        
        # 2. Verifica a mensagem de resposta
        response_data = json.loads(response.data.decode('utf-8'))
        self.assertIn("registrada e estoque atualizado", response_data['mensagem'])

        # 3. Verifica se o estoque foi atualizado (Lógica de Negócio)
        self.assertEqual(estoque_doacoes.get("Livros"), 15)

    def test_2_post_doacao_sucesso_soma_aditiva(self):
        """
        Testa a lógica de soma aditiva para um item existente (ex: Roupas).
        O estoque inicial de Roupas é 50. Espera-se que 10 unidades sejam somadas, totalizando 60.
        """
        doacao_existente = {
            "tipo": "Roupas",
            "quantidade": 10
        }
        
        # Envia a requisição POST simulada
        response = self.app.post(
            '/integracao/doacao',
            data=json.dumps(doacao_existente),
            content_type='application/json'
        )
        
        # Verifica o status HTTP
        self.assertEqual(response.status_code, 201)

        # Verifica se o estoque foi somado corretamente (50 + 10 = 60)
        self.assertEqual(estoque_doacoes.get("Roupas"), 60)

    def test_3_post_doacao_erro_validacao_quantidade(self):
        """
        Testa o tratamento de erro para uma quantidade inválida (<= 0).
        Espera-se o status 400 Bad Request.
        """
        doacao_invalida = {
            "tipo": "Alimentos",
            "quantidade": 0  # Quantidade inválida
        }
        
        # Envia a requisição POST simulada
        response = self.app.post(
            '/integracao/doacao',
            data=json.dumps(doacao_invalida),
            content_type='application/json'
        )
        
        # 1. Verifica o status HTTP (Tratamento de Erros)
        self.assertEqual(response.status_code, 400)
        
        # 2. Verifica a mensagem de erro
        response_data = json.loads(response.data.decode('utf-8'))
        self.assertIn("deve ser um número inteiro positivo", response_data['mensagem'])
        
        # 3. Verifica se o estoque não foi alterado (Alimentos deve continuar 100)
        self.assertEqual(estoque_doacoes.get("Alimentos"), 100)


    def test_4_get_consultar_estoque(self):
        """
        Testa a consulta GET /integracao/estoque.
        Espera-se o status 200 OK e a estrutura correta dos dados de estoque.
        """
        # Envia a requisição GET simulada
        response = self.app.get('/integracao/estoque')
        
        # 1. Verifica o status HTTP
        self.assertEqual(response.status_code, 200)
        
        # 2. Converte a resposta para JSON
        response_data = json.loads(response.data.decode('utf-8'))
        
        # 3. Verifica a estrutura da resposta
        self.assertIn('estoque', response_data)
        self.assertTrue(isinstance(response_data['estoque'], list))
        
        # 4. Verifica se o estoque inicial está presente
        self.assertTrue(any(item['tipo'] == 'Roupas' for item in response_data['estoque']))


if __name__ == '__main__':
    unittest.main()
