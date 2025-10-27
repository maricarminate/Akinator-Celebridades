# 🎮 Akinator de Celebridades

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-active-success.svg)]()

Um jogo interativo que adivinha em qual celebridade você está pensando através de perguntas inteligentes baseadas em **Ganho de Informação** e **Árvores de Decisão**.

## 🎯 Performance

- ✅ **90% de taxa de acerto**
- 📊 **7.4 perguntas em média**
- 🎯 **51 celebridades no banco de dados**
- ⚡ **Resposta instantânea**

## 📁 Estrutura do Projeto

```
akinator_project/
├── src/                    # Código fonte principal
│   ├── __init__.py        # Inicializador do pacote
│   ├── akinator.py        # Classe principal do jogo
│   └── analise_dataset.py # Análise e visualizações
│
├── data/                   # Dados do projeto
│   └── celebridades_dataset.csv
│
├── docs/                   # Documentação
│   ├── README.md
│   ├── GUIA_USO.md
│   ├── PROJETO_COMPLETO.md
│   └── resultados_teste.txt
│
├── visualizations/         # Gráficos e visualizações
│   ├── distribuicao_profissao.png
│   ├── distribuicao_area.png
│   ├── correlacao_atributos.png
│   └── ... (8 gráficos)
│
├── examples/              # Exemplos de uso
│   └── demo_akinator.py
│
├── tests/                 # Testes unitários (em desenvolvimento)
│
├── notebooks/             # Jupyter notebooks (em desenvolvimento)
│
├── requirements.txt       # Dependências
├── .gitignore            # Arquivos ignorados pelo git
└── README.md             # Este arquivo
```

## 🚀 Instalação

### Pré-requisitos
- Python 3.8 ou superior
- pip

### Instalação das dependências

```bash
pip install -r requirements.txt
```

## 🎮 Como Usar

### 1. Jogar Interativamente

```bash
cd src
python akinator.py
```

Pense em uma celebridade e responda as perguntas com 'sim' ou 'não'!

### 2. Ver Demonstração

```bash
cd examples
python demo_akinator.py
```

Executa 10 testes automáticos e mostra as estatísticas.

### 3. Gerar Análises

```bash
cd src
python analise_dataset.py
```

Gera todos os gráficos e análises do dataset.

## 📊 Dataset

51 celebridades icônicas com 22 atributos cada:

### Categorias:
- 🎬 Cinema (45%)
- 🎵 Música (27%)
- ⚽ Esportes (12%)
- 💼 Tecnologia (8%)
- 📺 TV & Política (8%)

### Exemplos:
- **Esportes:** Messi, Cristiano Ronaldo, Michael Jordan
- **Música:** Beyoncé, Taylor Swift, Michael Jackson
- **Cinema:** Leonardo DiCaprio, Scarlett Johansson
- **Tecnologia:** Elon Musk, Bill Gates

## 🧠 Conceitos de IA

Este projeto demonstra:
- **Ganho de Informação**: Escolha ótima de perguntas
- **Árvore de Decisão**: Estrutura hierárquica
- **Filtragem Progressiva**: Eliminação de candidatos
- **Otimização de Busca**: Minimização de perguntas

## 📈 Resultados

```
Taxa de Acerto: 90% (9/10 testes)
Média de Perguntas: 7.4
Tempo por Jogo: ~2 minutos
```

## 📚 Documentação

Documentação completa disponível em `docs/`:
- `README.md` - Documentação técnica
- `GUIA_USO.md` - Guia rápido
- `PROJETO_COMPLETO.md` - Resumo executivo

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se livre para:
- Adicionar mais celebridades ao dataset
- Melhorar o algoritmo
- Adicionar novos recursos
- Reportar bugs

## 📝 Licença

Este projeto é de código aberto e está disponível para fins educacionais.

## 👥 Autores

Projeto desenvolvido como demonstração de conceitos de IA e Machine Learning.

## 🙏 Agradecimentos

- Inspirado no jogo Akinator original
- Dataset criado manualmente com celebridades icônicas
- Algoritmo baseado em teoria da informação

---

**Desenvolvido com ❤️ e Python**
