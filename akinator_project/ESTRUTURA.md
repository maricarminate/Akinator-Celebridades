# 📁 Estrutura Completa do Projeto

```
akinator_project/
│
├── 📄 README.md                    # Documentação principal do projeto
├── 📄 LICENSE                      # Licença MIT
├── 📄 CHANGELOG.md                 # Histórico de versões
├── 📄 CONTRIBUTING.md              # Guia de contribuição
├── 📄 requirements.txt             # Dependências Python
├── 📄 setup.py                     # Configuração de instalação
├── 📄 .gitignore                   # Arquivos ignorados pelo Git
├── 🚀 quick_start.sh               # Script de início rápido (Linux/Mac)
├── 🚀 quick_start.bat              # Script de início rápido (Windows)
│
├── 📂 src/                         # Código fonte principal
│   ├── __init__.py                 # Inicializador do pacote
│   ├── akinator.py                 # Classe principal do jogo (13KB)
│   └── analise_dataset.py          # Análise e visualizações (11KB)
│
├── 📂 data/                        # Dados do projeto
│   └── celebridades_dataset.csv    # Dataset com 51 celebridades (5.9KB)
│
├── 📂 docs/                        # Documentação
│   ├── README.md                   # Documentação técnica completa
│   ├── GUIA_USO.md                 # Guia de uso rápido
│   ├── PROJETO_COMPLETO.md         # Resumo executivo
│   └── resultados_teste.txt        # Resultados dos testes
│
├── 📂 visualizations/              # Gráficos e visualizações (8 arquivos PNG)
│   ├── distribuicao_profissao.png  # Distribuição por profissão (111KB)
│   ├── distribuicao_area.png       # Distribuição por área (192KB)
│   ├── distribuicao_genero.png     # Distribuição por gênero (117KB)
│   ├── distribuicao_decada.png     # Distribuição temporal (97KB)
│   ├── nacionalidades.png          # Top nacionalidades (111KB)
│   ├── premios.png                 # Prêmios e conquistas (93KB)
│   ├── caracteristicas.png         # Características físicas (99KB)
│   └── correlacao_atributos.png    # Matriz de correlação (670KB)
│
├── 📂 examples/                    # Exemplos de uso
│   └── demo_akinator.py            # Demonstração automática (5.3KB)
│
├── 📂 tests/                       # Testes unitários
│   ├── __init__.py                 # Inicializador
│   └── test_akinator.py            # Testes do algoritmo
│
└── 📂 notebooks/                   # Jupyter notebooks (planejado)
    └── README.md                   # Guia dos notebooks

```

## 📊 Estatísticas do Projeto

### Arquivos por Tipo
- **Python (.py)**: 5 arquivos (~35KB de código)
- **Markdown (.md)**: 7 arquivos (documentação)
- **Imagens (.png)**: 8 arquivos (~1.5MB total)
- **Dados (.csv)**: 1 arquivo (5.9KB)
- **Config**: 5 arquivos (setup, requirements, gitignore, etc.)

### Total
- **26 arquivos**
- **7 diretórios**
- **~1.6MB** de tamanho total

## 🎯 Navegação Rápida

### Para Usuários
1. **Começar** → Leia `README.md`
2. **Jogar** → Execute `src/akinator.py`
3. **Aprender** → Veja `examples/demo_akinator.py`

### Para Desenvolvedores
1. **Contribuir** → Leia `CONTRIBUTING.md`
2. **Código** → Explore `src/`
3. **Testes** → Execute `tests/test_akinator.py`
4. **Dados** → Veja `data/celebridades_dataset.csv`

### Para Pesquisadores
1. **Análise** → Execute `src/analise_dataset.py`
2. **Visualizações** → Veja `visualizations/`
3. **Resultados** → Leia `docs/resultados_teste.txt`
4. **Notebooks** → Planejado em `notebooks/`

## 🔍 Descrição dos Principais Arquivos

### Código Principal

**`src/akinator.py`** (13KB)
- Classe `Akinator` completa
- Algoritmo de ganho de informação
- Sistema de perguntas inteligentes
- Interface CLI interativa
- ~500 linhas de código

**`src/analise_dataset.py`** (11KB)
- Análise exploratória completa
- Geração de 8 visualizações
- Estatísticas descritivas
- Análise de correlação

### Dataset

**`data/celebridades_dataset.csv`** (5.9KB)
- 51 celebridades icônicas
- 22 atributos por pessoa
- Formato: CSV com header
- Codificação: UTF-8

### Documentação

**`README.md`** (raiz)
- Overview do projeto
- Instalação e uso
- Estrutura completa
- Links úteis

**`docs/README.md`**
- Documentação técnica detalhada
- Explicação do algoritmo
- Conceitos de IA aplicados

**`docs/GUIA_USO.md`**
- Tutorial passo a passo
- Exemplos de uso
- Comandos principais

**`docs/PROJETO_COMPLETO.md`**
- Resumo executivo
- Resultados alcançados
- Métricas de performance

### Testes

**`tests/test_akinator.py`**
- 10+ testes unitários
- Cobertura do algoritmo principal
- Testes de ganho de informação
- Validação do dataset

### Exemplos

**`examples/demo_akinator.py`**
- Demonstração automática
- Simula 10 jogos
- Mostra estatísticas
- Valida o algoritmo

### Visualizações

8 gráficos PNG profissionais:
1. Distribuição por profissão (gráfico de barras)
2. Distribuição por área (gráfico de pizza)
3. Distribuição por gênero (gráfico de pizza)
4. Distribuição temporal (gráfico de barras)
5. Top nacionalidades (gráfico de barras)
6. Prêmios (gráfico de barras)
7. Características físicas (gráfico de barras)
8. Correlação entre atributos (heatmap)

## 📝 Arquivos de Configuração

**`requirements.txt`**
```
pandas>=2.0.0
matplotlib>=3.7.0
seaborn>=0.12.0
numpy>=1.24.0
```

**`setup.py`**
- Configuração para instalação via pip
- Metadados do projeto
- Entry points

**`.gitignore`**
- Ignora __pycache__, venv, .pyc
- Ignora arquivos de IDE
- Mantém estrutura limpa

**`LICENSE`**
- Licença MIT
- Uso livre para educação

## 🚀 Scripts de Automação

**`quick_start.sh`** (Linux/Mac)
- Cria ambiente virtual
- Instala dependências
- Guia de uso

**`quick_start.bat`** (Windows)
- Mesma funcionalidade
- Adaptado para Windows

## 📈 Crescimento do Projeto

### Versão 2.0 (Atual)
- ✅ 26 arquivos
- ✅ Estrutura profissional
- ✅ Documentação completa
- ✅ Testes implementados

### Futuras Expansões
- 📚 Jupyter notebooks
- 🌐 Interface web
- 📱 Mobile app
- 🔌 API REST

---

**Estrutura criada em:** 27 de Outubro de 2025  
**Última atualização:** 27 de Outubro de 2025  
**Versão:** 2.0
