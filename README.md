# MVP - Qualidade de Software, Segurança e Sistemas Inteligentes
## Desenvolvimento de Modelo de *Machine Learning* - Predição de Risco de Lesão Individual em Acidentes Rodoviários


## Sobre o Projeto

O objetivo deste projeto é treinar um **modelo de *Machine Learning* para um problema de classificação** capaz de prever se uma pessoa envolvida num acidente saiu **ilesa (sem ferimentos)** ou foi **vítima de lesões (leves, graves ou óbito)** a partir de características do período do dia, condições climáticas, infraestrutura da via, dinâmica do acidente, tipo de veículo, papel do envolvido e perfil etário do mesmo.

O presente projeto visa atender aos requisitos de entrega para o MVP da Sprint **Qualidade de Software, Segurança e Sistemas Inteligentes**, contemplando:
- Treinamento, comparação e exportação de modelo de machine learning para um problema de classificação (modelo selecionado: **SVM Otimizado**, atingindo **77,79% de acurácia**);
- Desenvolvimento de API RESTful em Python/Flask com persistência em banco de dados para registro do histórico de predições;
- Testes automatizados de qualidade e desempenho do(s) modelo(s) via **PyTest**;
- Interface web para consumo da API e gerenciamento do histórico.

Para esse estudo foi utilizado o banco de dados de acidentes da PRF disponível na base **Dados Abertos da PRF** (disponível em https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf - Documento CSV de Acidentes Agrupados por pessoa).

Apesar de bases semelhantes estarem disponíveis em plataformas como o **Kaggle** (*DATATRAN Brasil — Acidentes de Trânsito (2007–2024)*), optou-se por utilizar diretamente os dados abertos da **Polícia Rodoviária Federal (PRF)** ([Portal de Dados Abertos da PRF](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf)) afim de trabalhar inicialmente com um volume de dados mais contido e manejável. Foi utilizado o recorte de **2025 por pessoa envolvida** e ocorrências no **Estado de São Paulo**. Tanto os **dados brutos** quanto os **dados tratados** encontram-se disponíveis nesse repositório na pasta **datasets**. As etapas e considerações utilizadas no tratamento dos datasets encontram-se descritas no **Relatório do Projeto** (em formato ***Google Colab***) disponível na pasta **notebook** desse repositório.

---

## Notebook Google Colab

O notebook do projeto encontra-se na pasta `notebook/`, estando também disponível no [Google Colab](https://colab.research.google.com/drive/1pWWJ-9ZM3BOPrKZfV8aoEzXgGYjKVoUA?usp=sharing) e contém as etapas conforme solicitado nos requisitos do MVP:

- **Carga e preparação dos dados:** leitura do recorte da PRF (SP, 2025), seleção das 10 features, agrupamento por ocorrência (`id`) e separação *holdout* (80% treino / 20% teste) sem vazamento de ocorrências entre os conjuntos.
- **Transformações e *pipelines*:** *One-Hot Encoding* nas variáveis categóricas e uso de `Pipeline` testando dados originais, padronização (`StandardScaler`) e normalização (`MinMaxScaler`).
- **Modelagem, validação cruzada e otimização:** avaliação e ajuste de hiperparâmetros via validação cruzada e `GridSearchCV` para **KNN**, **Árvore de Decisão**, **Naive Bayes** e **SVM**.
- **Comparação e exportação:** comparação dos modelos no conjunto de teste inédito (com o **SVM** atingindo **77,79% de acurácia**) e exportação dos modelos serializados (`.pkl`) e dos arquivos de teste (`X_test` e `y_test`) utilizados na validação com `pytest` e na inferência da aplicação.

Você pode abrir o arquivo `.ipynb` diretamente no **Google Colab** para revisar o passo a passo, reproduzir os experimentos ou reexecutar a geração dos artefatos.



## Como executar o Projeto

Antes de começar, você vai precisar ter instalado em sua máquina o [Python 3.x](https://python.org) (recomendado versão 3.10 ou superior) e o [Git](https://git-scm.com) (opcional, para clonar o repositório).

Clone o repositório ou faça o download do arquivo compactado e extraia os arquivos. A pasta resultante deve apresentar a seguinte estrutura:

```text
/MVP_Qualidade_Software_PRF_SP/
├── README.md                                               # Documentação geral
├── datasets/                                               # Dados PRF (SP)
│   ├── acidentes2025_SP.csv                                # Dados brutos SP
│   └── acidentes_sp_risco_individual_tratado.csv           # Dados tratados                              
├── notebook/ 
│   └── Notebook_MVP_Qualidade_Versão_Final_Entrega.ipynb   # Notebook Google Colab (Relatório do Projeto)
├── backend/                                                # API Flask e testes
│   ├── README.md                                           # Docs do back-end
│   ├── app.py                                              # Rotas da API Flask
│   ├── pytest.ini                                          # Config do PyTest
│   ├── requirements.txt                                    # Dependências
│   ├── test_modelo.py                                      # Testes PyTest
│   ├── banco_de_dados/                                     # SQLite (disponível no repositório, mas pode ser gerado ao rodar a aplicação)
│   ├── ml_arquivos/                                        # .pkl, teste e artefatos (ao rodar o Notebook Google Colab é gerada uma versão zip de pasta com mesmos arquivos)
│   ├── model/                                              # Modelos SQLAlchemy
│   ├── predicao/                                           # Carrega o modelo (joblib), aplica encoding e faz inferência
│   └── schemas/                                            # Schemas Pydantic
└── frontend/                                               # Interface web
    ├── README.md                                           # Docs do front-end
    ├── index.html                                          # Página principal
    ├── style.css                                           # Estilos e layout
    └── script.js                                           # Consumo da API
```
O projeto foi desenvolvido com o uso de ambientes virtuais do tipo [virtualenv](https://virtualenv.pypa.io/en/latest/installation.html). Recomenda-se que se faça o mesmo.

### - Executando o Back-End (API)

Abra o terminal na raiz do projeto e entre na pasta do Back-End (`backend/`). Execute os comandos abaixo de acordo com o seu sistema operacional para criar e ativar o ambiente virtual:

- **No Windows (PowerShell):**

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
```

- **No Linux / macOS:**

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
```

Com o ambiente virtual ativado (`.venv`), instale as dependências necessárias:

```bash
pip install -r requirements.txt
```

Após a instalação, inicie a API:

```bash
python app.py
```

Acesse `[http://127.0.0.1:5000](http://127.0.0.1:5000)` no navegador (que redireciona para `/openapi`) para visualizar a documentação interativa das rotas.

As rotas integradas ao sistema são:

- `POST /predict` — Recebe os 10 atributos da ocorrência, executa a inferência no modelo SVM e salva o resultado no banco de dados.
- `GET /historico` — Retorna a lista de todas as predições registradas no histórico.
- `DELETE /del_historico/<id>` — Remove um registro específico do histórico pelo seu ID.

### - Executando os Testes Automatizados (PyTest)

Ainda dentro da pasta `backend/` com o ambiente virtual ativado, execute:

```bash
pytest -v
```

### - Executando o Front-End

Com o servidor Back-End em execução na porta `5000`, acesse a pasta `frontend/` e abra o arquivo `index.html` diretamente no navegador (ou utilize uma extensão como o *Live Server* no VS Code).

- Preencha os campos distribuídos nos 5 grupos de contexto da ocorrência;
- Clique em **Realizar Predição** para obter a classificação imediata (**Ileso** ou **Vítima**);
- Acompanhe, expanda ou exclua os registros na tabela **Histórico de Predições Salvas**.
