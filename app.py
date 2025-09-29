# app.py

# Simulação do Sistema 2: Estoque atual da ONG
estoque_doacoes = {
    'Roupas': 50,
    'Alimentos': 120,
    'Higiene': 80
}

from flask import Flask, request, jsonify
from flask_restx import Api, Resource, fields

# --- Inicialização da Aplicação e Documentação ---
app = Flask(__name__)
# Configura o prefixo da documentação em /docs
api = Api(
    app,
    version='1.0',
    title='ONG Connect API',
    description='API de Integração de Doações e Estoque para uma ONG.',
    doc='/docs'
)

# Namespace para organizar as rotas
ns_doacao = api.namespace('integracao', description='Rotas de Doação e Estoque')

# --- Modelagem para Documentação (Requisito 6) ---
# Modelo para o corpo da requisição POST /doacao
modelo_doacao = api.model('Doacao', {
    'tipo': fields.String(required=True, description='O tipo da doação (Ex: Roupas, Alimentos).'),
    'quantidade': fields.Integer(required=True, description='A quantidade doada (deve ser maior que 0).')
})

# Modelo para a resposta GET /estoque
modelo_estoque = api.model('EstoqueItem', {
    'tipo': fields.String(description='O tipo de item no estoque.'),
    'quantidade': fields.Integer(description='A quantidade disponível.')
})


# --- Rotas da API (Requisito 1, 2, 3) ---

@ns_doacao.route('/estoque')
class Estoque(Resource):
    '''Retorna o estoque atual da ONG.'''
    @ns_doacao.doc('get_estoque')
    @ns_doacao.response(200, 'Sucesso', api.model('EstoqueTotal', {'estoque': fields.List(fields.Nested(modelo_estoque))}))
    def get(self):
        # Transforma o dicionário em uma lista de objetos para retornar
        lista_estoque = [{'tipo': k, 'quantidade': v} for k, v in estoque_doacoes.items()]
        return jsonify({'estoque': lista_estoque})


@ns_doacao.route('/doacao')
class NovaDoacao(Resource):
    '''Recebe e processa uma nova doação.'''
    @ns_doacao.doc('post_doacao')
    @ns_doacao.expect(modelo_doacao, validate=True)
    @ns_doacao.response(201, 'Doação processada com sucesso')
    @ns_doacao.response(400, 'Erro de validação')
    @ns_doacao.response(500, 'Erro interno no servidor')
    def post(self):
        dados = request.json
        tipo = dados.get('tipo')
        quantidade = dados.get('quantidade')

        # --- Tratamento de Erros e Exceções (Requisito 4) ---
        if not tipo or not isinstance(tipo, str) or not tipo.strip():
            # Retorna um erro 400 (Bad Request)
            return {'mensagem': 'O campo tipo é obrigatório e deve ser um texto válido.'}, 400

        if not isinstance(quantidade, int) or quantidade <= 0:
            return {'mensagem': 'O campo quantidade deve ser um número inteiro positivo.'}, 400
        
        tipo = tipo.strip().capitalize() # Formatação simples para padronizar
        
        # Lógica de Integração: Adiciona ao estoque
        estoque_doacoes[tipo] = estoque_doacoes.get(tipo, 0) + quantidade
        
        return {'mensagem': f'Doação de {quantidade} de {tipo} registrada e estoque atualizado.'}, 201

# --- Bloco de Execução Principal ---
if __name__ == '__main__':
    # Define o host e a porta para rodar a API (pode ser http://127.0.0.1:5000)
    app.run(debug=True)