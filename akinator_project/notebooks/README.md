# 📓 Jupyter Notebooks

Esta pasta contém notebooks interativos para análise exploratória e experimentação.

## Notebooks Planejados

### 1. Análise Exploratória de Dados (EDA)
- **Arquivo:** `01_exploratory_data_analysis.ipynb`
- **Conteúdo:**
  - Carregamento e inspeção do dataset
  - Estatísticas descritivas
  - Visualizações interativas
  - Identificação de padrões

### 2. Otimização do Algoritmo
- **Arquivo:** `02_algorithm_optimization.ipynb`
- **Conteúdo:**
  - Teste de diferentes estratégias
  - Comparação de ganho de informação
  - Visualização da árvore de decisão
  - Benchmarking

### 3. Machine Learning Avançado
- **Arquivo:** `03_machine_learning.ipynb`
- **Conteúdo:**
  - Decision Trees com scikit-learn
  - Random Forest
  - Comparação de modelos
  - Feature importance

### 4. Expansão do Dataset
- **Arquivo:** `04_dataset_expansion.ipynb`
- **Conteúdo:**
  - Web scraping de dados de celebridades
  - Limpeza e processamento
  - Validação de novos dados
  - Integração ao dataset existente

## Como Usar

### Instalação do Jupyter

```bash
pip install jupyter notebook
```

### Executando um Notebook

```bash
cd notebooks
jupyter notebook
```

Então abra o notebook desejado no navegador.

## Requisitos Adicionais

Para executar os notebooks, você pode precisar de:

```bash
pip install jupyter
pip install ipywidgets
pip install plotly  # Para gráficos interativos
pip install scikit-learn  # Para ML avançado
```

## Exemplos de Código

### Carregando o Dataset

```python
import pandas as pd
import sys
sys.path.append('..')

from src.akinator import Akinator

# Carregar dataset
df = pd.read_csv('../data/celebridades_dataset.csv')
df.head()
```

### Visualizando Ganho de Informação

```python
import matplotlib.pyplot as plt

akinator = Akinator('../data/celebridades_dataset.csv')

atributos = ['vivo', 'premio_oscar', 'cabelo_loiro', 'barba', 'tatuagens']
ganhos = [akinator.calcular_ganho_informacao(attr) for attr in atributos]

plt.barh(atributos, ganhos)
plt.xlabel('Ganho de Informação')
plt.title('Qualidade das Perguntas')
plt.show()
```

## Contribuindo

Se você criar um notebook interessante:
1. Adicione-o a esta pasta
2. Atualize este README
3. Faça um pull request!

---

**Em desenvolvimento...** 🚧
