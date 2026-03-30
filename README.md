🎮 API de Catálogo de Jogos
📌 Sobre o Projeto

Esta é uma API REST desenvolvida com Django e Django REST Framework, com o objetivo de gerenciar um catálogo de jogos.

O sistema permite cadastrar, visualizar e filtrar jogos, aplicando conceitos fundamentais de desenvolvimento backend, arquitetura MTV e consumo de dados em JSON.

🚀 Funcionalidades
📋 Listar todos os jogos
🔍 Filtrar jogos por status (Jogando, Zerado, Quero Jogar)
🛠️ Gerenciamento via Django Admin
📦 Retorno de dados em formato JSON
🧠 Modelo de Dados
Campo	Tipo	Descrição
nome	CharField	Nome do jogo
descricao	TextField	Descrição
genero	CharField	Gênero do jogo
status	CharField	Status (choices)
nota	FloatField	Avaliação (0-10)
data_criacao	DateTime	Data de criação
🛠️ Tecnologias
Python 🐍
Django
Django REST Framework
SQLite
Git e GitHub
⚙️ Como rodar o projeto
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt

# Rodar migrações
python manage.py migrate

# Criar superuser
python manage.py createsuperuser

# Rodar servidor
python manage.py runserver
🌐 Endpoints da API
Método	Rota	Descrição
GET	/api/jogos/	Lista todos os jogos
GET	/api/jogos/jogando/	Lista jogos em andamento
📷 Exemplos de resposta
[
  {
    "id": 1,
    "nome": "GTA V",
    "genero": "Ação",
    "status": "zerado",
    "nota": 9.5
  }
]
👨‍💻 Autor

Projeto desenvolvido por Samir Gedeon
📚 Engenharia de Software
