# MVP - Qualidade de Software, Segurança e Sistemas Inteligentes
## Desenvolvimento de Modelo de *Machine Learning* - Predição de Risco de Lesão Individual em Acidentes Rodoviários - Front-End

## Sobre o Projeto

O objetivo deste projeto é treinar um **modelo de *Machine Learning* para um problema de classificação** capaz de prever se uma pessoa envolvida em um acidente saiu **ilesa (sem ferimentos)** ou foi **vítima de lesões (leves, graves ou óbito)** a partir de características do período do dia, condições climáticas, infraestrutura da via, dinâmica do acidente, tipo de veículo, papel do envolvido e perfil etário.

O presente módulo visa atender aos requisitos de entrega para o MVP da Sprint **Qualidade de Software, Segurança e Sistemas Inteligentes**, especificamente da camada de **Front-End**, sendo a interface web desenvolvida em **HTML5, CSS3 e JavaScript**.

O **Back-End** em API Flask e modelo de predição embarcado está disponível em `../backend/` e deve estar em execução para o funcionamento completo da aplicação.

---

## Como executar o Projeto

Por se tratar de uma aplicação estática em HTML, CSS e JavaScript, **não é necessária nenhuma instalação de pacotes ou processo de build** no Front-End.

Certifique-se apenas de que a pasta `frontend/` contém os seguintes arquivos:

```text
/frontend/
├── README.md   # Documentação do Front-End
├── index.html  # Estrutura principal da interface
├── style.css   # Estilos, grid responsivo e pop-up
└── script.js   # Integração com a API e histórico
```

### Passo a passo para execução

1. **Inicie o Back-End:** certifique-se de que o servidor Flask esteja rodando localmente em `http://127.0.0.1:5000` (consulte `../backend/README.md`).
2. **Abra a interface no navegador:**
   - **Opção A (Direta):** dê um duplo clique no arquivo `index.html` dentro da pasta `frontend/` para abri-lo no navegador padrão.
   - **Opção B (Servidor Local / VS Code):** abra a pasta `frontend/` no Visual Studio Code e clique em **Go Live** (extensão *Live Server*) para servir a página em `http://127.0.0.1:5500` (recomendado caso haja restrições de *CORS* ao abrir arquivos diretamente pelo sistema de arquivos).
