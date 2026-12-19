# MVP - Qualidade de Software, Segurança e Sistemas Inteligentes
## Desenvolvimento de Modelo de *Machine Learning* - Predição de Risco de Lesão Individual em Acidentes Rodoviários - Back-End

## Sobre o Projeto

O objetivo deste projeto é treinar um **modelo de *Machine Learning* para um problema de classificação** capaz de prever se uma pessoa envolvida em um acidente saiu **ilesa (sem ferimentos)** ou foi **vítima de lesões (leves, graves ou óbito)** a partir de características do período do dia, condições climáticas, infraestrutura da via, dinâmica do acidente, tipo de veículo, papel do envolvido e perfil etário.

O presente módulo visa atender aos requisitos de entrega para o MVP da Sprint **Qualidade de Software, Segurança e Sistemas Inteligentes**, especificamente para a camada de **Back-End**:

- Desenvolvimento de API RESTful em Python/Flask integrada a um modelo de *Machine Learning* e com persistência em banco de dados para registro do histórico de predições;
- Implementação de testes automatizados com **PyTest** para avaliação de métricas mínimas de desempenho dos modelos exportados.

A camada de **Front-End** está disponível em `../frontend/`.

---

## Como executar o Projeto

Antes de começar, você vai precisar ter instalado em sua máquina o [Python 3.x](https://python.org) (recomendado versão 3.10 ou superior) e o [Git](https://git-scm.com) (opcional, para clonar o repositório).

Clone o repositório ou faça o download do mesmo e navegue até a pasta `backend/`. A estrutura esperada deve seguir o padrão abaixo:

~~~text
/backend/
├── README.md          # Documentação do Back-End
├── app.py             # Servidor Flask-OpenAPI3 e definição das rotas da API
├── pytest.ini         # Configurações de execução do PyTest
├── requirements.txt   # Lista de dependências e bibliotecas
├── test_modelo.py     # Testes automatizados com PyTest
├── banco_de_dados/    # Armazenamento do banco SQLite (criado ao rodar app.py)
├── ml_arquivos/       # Modelos (.pkl) e conjuntos de teste (X_test / y_test) - exportados pelo notebook do Google Colab
├── model/             # Modelos e configuração do banco de dados (SQLite / SQLAlchemy)
├── predicao/          # Carregamento do artefato e inferência do modelo
└── schemas/           # Schemas de validação (Pydantic)
~~~

Este projeto foi desenvolvido com o uso de ambientes virtuais do tipo [virtualenv](https://virtualenv.pypa.io/en/latest/installation.html). Recomenda-se que se faça o mesmo.

Abra o terminal e vá até a pasta `backend/`. Execute os comandos abaixo de acordo com seu sistema operacional para criar e ativar o ambiente virtual:

- **No Windows (PowerShell):**

~~~powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
~~~

- **No Linux / macOS:**

~~~bash
python3 -m venv .venv
source .venv/bin/activate
~~~

Com o ambiente virtual ativo (`.venv`), instale as dependências necessárias:

~~~bash
pip install -r requirements.txt
~~~

### Iniciando a API

Após o término da instalação das bibliotecas, execute o comando abaixo para iniciar o servidor Flask:

~~~bash
python app.py
~~~

Abra o navegador e acesse `http://127.0.0.1:5000` (que redireciona para `/openapi`) para consultar a documentação interativa das rotas (Swagger/OpenAPI).

As rotas integradas ao sistema são:

- `POST /predict` — Recebe os 10 atributos da ocorrência em formato JSON, executa a predição no modelo de Machine Learning implementado e grava o registro no banco de dados.
- `GET /historico` — Retorna a lista completa das predições armazenadas no banco de dados.
- `DELETE /del_historico/<id>` — Exclui um registro específico do histórico a partir de seu identificador (`id`).

### Executando os Testes Automatizados (PyTest)

Com o ambiente virtual ativo na pasta `backend/`, execute a suíte de testes de qualidade e acurácia dos modelos:

~~~bash
pytest -v
~~~

