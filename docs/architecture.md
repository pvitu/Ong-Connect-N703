Arquitetura do Sistema: ONG Connect API
A ONG Connect API foi desenvolvida seguindo o padrão de Arquitetura de Três Camadas, um modelo fundamental que separa a aplicação em unidades lógicas e distintas. Esta abordagem aumenta a modularidade, facilita a manutenção e permite que cada parte do sistema evolua de forma independente.

Neste projeto, a API atua como a Camada de Serviço (Middleware), garantindo a comunicação segura e validada entre o cliente e os dados de estoque.

Detalhamento das Camadas
1. Camada Cliente (Apresentação)
Esta é a camada mais externa, responsável por iniciar a interação.

Função: Coletar dados da doação e enviar requisições HTTP (POST ou GET).

Exemplo no Projeto: Um Formulário Web hospedado no site da ONG ou um sistema de terceiros que envia as informações de doação (tipo e quantidade) para a Base URL da API.

2. Camada de Serviço (Middleware/ONG Connect API)
Esta é a camada central do projeto, implementada em Python com o framework Flask. Ela lida com toda a lógica de negócio e validação.

Função: Atuar como um tradutor e processador de regras.

Atividades Chave:

Roteamento: Receber as requisições nas rotas /integracao/doacao e /integracao/estoque.

Validação: Garantir que os dados de entrada (JSON) estejam corretos (ex: quantidade deve ser um número inteiro positivo). Se os dados forem inválidos, a API retorna um erro 400 Bad Request.

Lógica de Negócio: Executar a regra de soma aditiva (estoque_doacoes[tipo] += quantidade) para atualizar os dados de estoque.

Resposta: Formatar e enviar a resposta adequada (status 201 Created ou 200 OK) de volta para o Cliente.

3. Camada de Dados (Estoque)
Esta camada é responsável pela persistência e gerenciamento do estado dos recursos da ONG.

Função: Armazenar e consultar o inventário de doações.

Implementação no Projeto: Para simplificação e escopo deste trabalho, o estoque é simulado por um dicionário Python (estoque_doacoes).

Ambiente de Produção: Em uma implementação real, esta camada seria um banco de dados persistente e robusto (como PostgreSQL, MongoDB ou Firebase Firestore).

Fluxo de Integração
O fluxo de dados segue uma comunicação unidirecional: O Cliente envia dados para a API, que os processa e os manipula na Camada de Dados. A API então reporta o resultado ao Cliente.