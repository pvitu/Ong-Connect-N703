Documentação da API: ONG Connect
# Ong-Connect-N703

O desenvolvimento do projeto ONG Connect API foi uma atividade colaborativa, com a responsabilidade de cada etapa claramente definida entre os membros da equipe para garantir o sucesso e a qualidade do software.

PAULO VITOR TEMOTEO ARAÚJO (Matrícula: 2326178) foi o responsável pelo Desenvolvimento Core e Lógica de Negócio, atuando na implementação da lógica central de integração (POST /doacao) e assegurando que o estoque simulado fosse corretamente somado e atualizado, além de definir a estrutura inicial do framework Flask. Para a Garantia de Qualidade (Testes) e Versionamento, ANTONIA TAYNARA MACIEL PAULO (Matrícula: 2323818) liderou a criação do test_api.py e de todos os testes unitários, focando especialmente na validação de cenários de sucesso e erro (como quantidade <= 0), sendo também responsável pela organização e versionamento do repositório Git/GitHub.

O Design de API e Endpoints ficou sob responsabilidade de ARLEY KEVIN TEIXEIRA RABELO (Matrícula: 2326223), que atuou na Análise e Design da API, definindo as rotas lógicas (/integracao/doacao e /integracao/estoque) e a estrutura de dados (JSON) de entrada e saída, além de implementar o método GET /estoque para consulta do inventário. Já FRANCISCA JOSIANA DOS SANTOS OLIVEIRA (Matrícula: 2323835) focou na Documentação Técnica e Middleware, implementando o flask-restx para gerar a documentação Swagger e os modelos de dados, garantindo também o Tratamento de Erros HTTP 400 nas validações da API.

Por fim, GABRIELLA CASTRO DE MOURA MOREIRA (Matrícula: 2326182) cuidou da Configuração e Suporte à Execução, sendo encarregada da criação e ativação do Ambiente Virtual (venv), da exportação da Coleção do Postman/Insomnia para facilitar os testes, e da documentação das instruções de execução detalhadas para o README.md.
 


Este documento detalha a API de Integração de Doações e Estoque (ONG Connect API), projetada para atuar como middleware entre sistemas de registro de doação e o sistema de estoque interno da ONG.

1. Visão Geral e Protocolo
Protocolo: REST (Representational State Transfer)

Base URL: http://127.0.0.1:5000 (Durante o desenvolvimento)

Formato de Dados: JSON (JavaScript Object Notation)

Documentação Interativa (Swagger): A documentação técnica detalhada, gerada automaticamente pelo flask-restx, está disponível em: http://127.0.0.1:5000/docs

2. Endpoints da API
A API possui um único namespace (/integracao) com duas rotas principais: uma para consulta e outra para inserção/atualização de dados.

2.1. GET /integracao/estoque
Rota utilizada para consultar o estado atualizado do estoque da ONG.

Parâmetro

Tipo

Descrição

Método

GET

Não requer corpo (body) na requisição.

Resposta de Sucesso (Status 200 OK)
Retorna a lista completa de itens, seus tipos e quantidades atuais.

{
  "estoque": [
    {
      "tipo": "Roupas",
      "quantidade": 50
    },
    {
      "tipo": "Alimentos",
      "quantidade": 120
    },
    {
      "tipo": "Higiene",
      "quantidade": 80
    }
  ]
}

2.2. POST /integracao/doacao
Rota utilizada para registrar uma nova doação e atualizar o estoque automaticamente.

Parâmetro

Tipo

Descrição

Método

POST

Requer um corpo (body) no formato JSON.

Corpo da Requisição (Input)
O objeto JSON enviado deve conter dois campos obrigatórios:

Campo

Tipo

Obrigatório

Exemplo

Descrição

tipo

String

Sim

"Livros"

O tipo de item doado.

quantidade

Integer

Sim

15

A quantidade doada (deve ser um inteiro maior que zero).

Exemplo de Requisição (JSON Body):

{
  "tipo": "Produtos de Inverno",
  "quantidade": 45
}

Respostas da API
Status HTTP

Descrição

Corpo da Resposta

201 Created

Doação processada e estoque atualizado com sucesso.

{"mensagem": "Doação de 45 de Produtos de Inverno registrada e estoque atualizado."}

400 Bad Request

Erro de validação nos dados de entrada (ex: campo faltando ou quantidade <= 0).

{"mensagem": "O campo quantidade deve ser um número inteiro positivo."}

3. Lógica de Integração
A lógica do POST /doacao é aditiva.

Se o tipo de doação já existir no estoque (ex: "Roupas"), a nova quantidade será somada à quantidade existente.

Se o tipo não existir (ex: "Livros"), um novo item será criado no estoque com a quantidade fornecida.

Esta documentação fornece todas as informações necessárias para que um sistema externo possa se conectar e interagir com a ONG Connect API de forma eficiente.
