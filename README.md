# Predição de Severidade de Acidentes de Trânsito em Pernambuco (2020)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1dPlw0mQnS0zQcSmA0Rp5wxuh3flr3srw?usp=sharing)

MVP desenvolvido para a pós-graduação em Engenharia de Software (**Pós PUC-Rio Digital**), integrando um pipeline completo de Machine Learning clássico (Scikit-Learn), testes automatizados de desempenho (PyTest), API REST em FastAPI e interface web interativa.

A aplicação prevê a **severidade provável de uma ocorrência de trânsito em Pernambuco** — classificando se o envolvido tende a sair **Com ferimentos (`1`)** ou **Sem ferimentos (`0`)** — a partir do perfil do envolvido e das condições do acidente.

---
### 1. Criar o ambiente virtual e instalar as dependências

```bash
python -m venv env
```

Ative o ambiente:

```bash
# Windows
env\Scripts\activate

# Linux/macOS
source env/bin/activate
```

Depois, instale as dependências:

```bash
pip install -r requirements.txt
```

### 2. Clonar o repositório e acessar o back-end

```bash
cd acidentes-pe-ml/backend
```

### 3. Rodar os testes

```bash
pytest -v
```

### 4. Iniciar a API

```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

A documentação interativa fica em http://127.0.0.1:8000/docs.

---

## Arquitetura do Projeto

```text
├── backend/
│   ├── app/
│   │   ├── domain/
│   │   │   ├── repository.py         # Interface do repositório de predição
│   │   │   └── schemas.py            # Validação de entrada/saída (Pydantic + regras de domínio)
│   │   ├── infra/
│   │   │   └── sklearn_repository.py # Carregamento do pipeline .pkl e inferência
│   │   └── main.py                   # Aplicação FastAPI (/health e /predict)
│   ├── ml_model/
│   │   ├── modelo_acidentes_svm.pkl  # Pipeline treinado (Imputer + MinMaxScaler + OneHotEncoder + SVC)
│   │   └── dados_teste_acidentes.csv # Conjunto holdout (20%) utilizado no PyTest
│   ├── tests/
│   │   └── test_modelo.py            # Testes automatizados de limiares mínimos de desempenho
│   └── requirements.txt
├── frontend/
│   ├── index.html                    # Simulador de severidade com cenários rápidos
│   ├── styles.css                    # Estilização e feedback visual por nível de risco
│   └── script.js                     # Integração com a API e regras dinâmicas de formulário
└── notebook/
    └── acidentes_pe_ml.ipynb         # Notebook (EDA, pré-processamento, GridSearchCV e exportação)
