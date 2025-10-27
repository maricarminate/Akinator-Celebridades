# 🗺️ Índice de Navegação - Akinator de Celebridades

Bem-vindo ao projeto! Este índice vai te guiar para encontrar exatamente o que você precisa.

## 🎯 Estou Procurando Por...

### 🎮 "Quero Jogar!"
→ Vá para: [`src/akinator.py`](src/akinator.py)  
→ Como executar: `cd src && python akinator.py`

### 📖 "Quero Entender o Projeto"
→ Leia: [`README.md`](README.md) (visão geral)  
→ Depois: [`docs/README.md`](docs/README.md) (detalhes técnicos)

### 🚀 "Quero Começar Rápido"
→ Execute: `./quick_start.sh` (Linux/Mac) ou `quick_start.bat` (Windows)  
→ Leia: [`docs/GUIA_USO.md`](docs/GUIA_USO.md)

### 📊 "Quero Ver Análises e Gráficos"
→ Execute: `cd src && python analise_dataset.py`  
→ Veja: [`visualizations/`](visualizations/)  
→ Resultados: [`docs/resultados_teste.txt`](docs/resultados_teste.txt)

### 💻 "Quero Contribuir com Código"
→ Leia: [`CONTRIBUTING.md`](CONTRIBUTING.md)  
→ Veja: [`CHANGELOG.md`](CHANGELOG.md)  
→ Código: [`src/`](src/)

### 🧪 "Quero Executar os Testes"
→ Vá para: [`tests/test_akinator.py`](tests/test_akinator.py)  
→ Como executar: `cd tests && python test_akinator.py`

### 📚 "Quero Estudar o Dataset"
→ Dataset: [`data/celebridades_dataset.csv`](data/celebridades_dataset.csv)  
→ Análise: [`src/analise_dataset.py`](src/analise_dataset.py)

### 🎓 "Quero Aprender Como Funciona"
→ Algoritmo: [`src/akinator.py`](src/akinator.py) (linhas 45-110)  
→ Demo: [`examples/demo_akinator.py`](examples/demo_akinator.py)  
→ Documentação: [`docs/PROJETO_COMPLETO.md`](docs/PROJETO_COMPLETO.md)

## 📂 Mapa do Projeto

### Documentação 📖
```
├── README.md                    → Comece aqui!
├── docs/
│   ├── README.md                → Documentação técnica
│   ├── GUIA_USO.md              → Tutorial rápido
│   ├── PROJETO_COMPLETO.md      → Resumo executivo
│   └── resultados_teste.txt     → Resultados e métricas
├── ESTRUTURA.md                 → Árvore de diretórios
├── CONTRIBUTING.md              → Como contribuir
├── CHANGELOG.md                 → Histórico de versões
└── LICENSE                      → Licença MIT
```

### Código 💻
```
├── src/
│   ├── akinator.py              → Classe principal (⭐ IMPORTANTE)
│   └── analise_dataset.py       → Análise e gráficos
└── examples/
    └── demo_akinator.py         → Demonstração automática
```

### Dados 📊
```
├── data/
│   └── celebridades_dataset.csv → 51 celebridades, 22 atributos
└── visualizations/              → 8 gráficos PNG
    ├── distribuicao_profissao.png
    ├── distribuicao_area.png
    ├── correlacao_atributos.png
    └── ... (5 outros gráficos)
```

### Testes 🧪
```
└── tests/
    ├── test_akinator.py         → 10+ testes unitários
    └── __init__.py
```

### Configuração ⚙️
```
├── requirements.txt             → Dependências
├── setup.py                     → Instalação
├── .gitignore                   → Git config
├── quick_start.sh               → Setup Linux/Mac
└── quick_start.bat              → Setup Windows
```

## 🎯 Fluxos de Trabalho Comuns

### 1️⃣ Primeiro Uso
```bash
# 1. Configurar ambiente
./quick_start.sh  # ou quick_start.bat no Windows

# 2. Jogar
cd src
python akinator.py

# 3. Ver demo
cd ../examples
python demo_akinator.py
```

### 2️⃣ Desenvolvimento
```bash
# 1. Ler guia de contribuição
cat CONTRIBUTING.md

# 2. Fazer mudanças no código
cd src
# Editar akinator.py

# 3. Executar testes
cd ../tests
python test_akinator.py

# 4. Atualizar documentação
# Editar README.md ou docs/
```

### 3️⃣ Análise de Dados
```bash
# 1. Ver dataset
cat data/celebridades_dataset.csv

# 2. Executar análise
cd src
python analise_dataset.py

# 3. Ver gráficos gerados
cd ../visualizations
ls -lh
```

### 4️⃣ Adicionar Celebridade
```bash
# 1. Editar dataset
nano data/celebridades_dataset.csv
# Adicionar nova linha com 22 atributos

# 2. Validar
cd src
python akinator.py

# 3. Testar
cd ../tests
python test_akinator.py
```

## 📚 Documentos por Público

### 👨‍💻 Para Desenvolvedores
1. [`CONTRIBUTING.md`](CONTRIBUTING.md) - Como contribuir
2. [`src/akinator.py`](src/akinator.py) - Código principal
3. [`tests/test_akinator.py`](tests/test_akinator.py) - Testes
4. [`setup.py`](setup.py) - Configuração

### 👨‍🎓 Para Estudantes
1. [`README.md`](README.md) - Visão geral
2. [`docs/README.md`](docs/README.md) - Conceitos de IA
3. [`examples/demo_akinator.py`](examples/demo_akinator.py) - Exemplo prático
4. [`docs/PROJETO_COMPLETO.md`](docs/PROJETO_COMPLETO.md) - Análise completa

### 🎮 Para Usuários
1. [`docs/GUIA_USO.md`](docs/GUIA_USO.md) - Como usar
2. `quick_start.sh` / `quick_start.bat` - Início rápido
3. [`src/akinator.py`](src/akinator.py) - Jogo
4. [`examples/demo_akinator.py`](examples/demo_akinator.py) - Demo

### 🔬 Para Pesquisadores
1. [`docs/resultados_teste.txt`](docs/resultados_teste.txt) - Métricas
2. [`visualizations/`](visualizations/) - Gráficos
3. [`src/analise_dataset.py`](src/analise_dataset.py) - Análise
4. [`data/celebridades_dataset.csv`](data/celebridades_dataset.csv) - Dados

## 🔗 Links Externos

### Recursos
- [Python Official Docs](https://docs.python.org/3/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Decision Trees (Wikipedia)](https://en.wikipedia.org/wiki/Decision_tree)
- [Information Gain](https://en.wikipedia.org/wiki/Information_gain_in_decision_trees)

### Inspiração
- [Akinator Original](https://en.akinator.com/)
- [ID3 Algorithm](https://en.wikipedia.org/wiki/ID3_algorithm)

## ❓ FAQ - Perguntas Frequentes

**Q: Como adiciono mais celebridades?**  
A: Edite `data/celebridades_dataset.csv` e adicione novas linhas com todos os 22 atributos.

**Q: Como executo os testes?**  
A: `cd tests && python test_akinator.py`

**Q: Onde estão os gráficos?**  
A: Na pasta `visualizations/` (gerados por `analise_dataset.py`)

**Q: Como posso contribuir?**  
A: Leia [`CONTRIBUTING.md`](CONTRIBUTING.md) para o guia completo.

**Q: Qual a taxa de acerto?**  
A: 90% com média de 7.4 perguntas. Veja [`docs/resultados_teste.txt`](docs/resultados_teste.txt)

**Q: Posso usar comercialmente?**  
A: Sim! Licença MIT. Veja [`LICENSE`](LICENSE)

## 📞 Suporte

- **Issues**: Reporte bugs ou sugira features
- **Pull Requests**: Contribua com código
- **Discussões**: Faça perguntas

## ⭐ Arquivos Essenciais (Must Read)

1. ⭐⭐⭐ [`README.md`](README.md)
2. ⭐⭐⭐ [`src/akinator.py`](src/akinator.py)
3. ⭐⭐ [`docs/GUIA_USO.md`](docs/GUIA_USO.md)
4. ⭐⭐ [`CONTRIBUTING.md`](CONTRIBUTING.md)
5. ⭐ [`docs/PROJETO_COMPLETO.md`](docs/PROJETO_COMPLETO.md)

---

**Última atualização:** 27 de Outubro de 2025  
**Versão do Índice:** 1.0  
**Projeto:** Akinator de Celebridades v2.0
