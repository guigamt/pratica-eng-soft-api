🧠 Projeto Flask e FastAPI – Hello World + API REST

Esse projeto foi feito pra aprender a diferença entre o Flask e o FastAPI, criando duas APIs bem simples.
A ideia foi começar com um Hello World, transformar em uma API REST, rodar localmente e testar tudo no Postman.

📂 Estrutura do projeto
api_project/
│
├── flask_app/
│   ├── app_flask.py               ← código da API Flask
│   └── requirements_flask.txt     ← dependências do Flask
│
├── fastapi_app/
│   ├── app_fastapi.py             ← código da API FastAPI
│   └── requirements_fastapi.txt   ← dependências do FastAPI
│
├── README.md
└── .gitignore

⚙️ Ambiente virtual

Antes de rodar, criei um ambiente virtual (pra não misturar os pacotes globais do Python):

# criar venv
python -m venv .venv

# ativar venv
# Windows
.\.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

🌶️ API com Flask
📦 Instalar dependências
pip install -r flask_app/requirements_flask.txt

▶️ Rodar o servidor
python flask_app/app_flask.py


O Flask roda em http://127.0.0.1:5000

🔗 Endpoints disponíveis
Método	Rota	Descrição
GET	/hello	retorna um "Hello, World!"
GET	/api/items	lista todos os itens
POST	/api/items	cria um novo item
GET	/api/items/{id}	retorna um item específico
PUT	/api/items/{id}	atualiza um item existente
DELETE	/api/items/{id}	deleta um item

📦 Exemplo de body (POST/PUT):

{
  "name": "meu primeiro item"
}

⚡ API com FastAPI
📦 Instalar dependências
pip install -r fastapi_app/requirements_fastapi.txt

▶️ Rodar com Uvicorn
uvicorn fastapi_app.app_fastapi:app --reload --host 127.0.0.1 --port 8000


O FastAPI roda em http://127.0.0.1:8000

🔗 Endpoints disponíveis
Método	Rota	Descrição
GET	/hello	retorna um "Hello, World!"
GET	/items	lista todos os itens
POST	/items	cria um novo item
GET	/items/{id}	busca um item
PUT	/items/{id}	atualiza um item
DELETE	/items/{id}	deleta um item

📦 Exemplo de body (POST/PUT):

{
  "name": "item atualizado"
}

📚 Interface automática do FastAPI

O FastAPI gera uma interface pronta pra testar os endpoints:

Swagger UI → http://127.0.0.1:8000/docs

ReDoc → http://127.0.0.1:8000/redoc

🧪 Testando com o Postman

Criei requisições no Postman pra testar todos os endpoints:

Flask

GET/POST/PUT/DELETE em http://127.0.0.1:5000/api/items

FastAPI

GET/POST/PUT/DELETE em http://127.0.0.1:8000/items

💡 Dica rápida: também dá pra testar pelo terminal com curl:

curl -X POST http://127.0.0.1:5000/api/items \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"primeiro item\"}"

🧾 Observações

As duas APIs usam dados em memória, então ao reiniciar o servidor os itens são apagados (ideal pra aprendizado).

O objetivo aqui foi entender o funcionamento básico de rotas, métodos HTTP e respostas JSON em Python.

Próximos passos seriam:

Conectar com banco de dados (ex: SQLite);

Adicionar CORS pro front-end;

Colocar tudo dentro de containers com Docker.

👨‍💻 Autor

Desenvolvido por Guilherme Piragibe,
aluno de Engenharia da Computação.
Feito no VS Code e testado no Postman.