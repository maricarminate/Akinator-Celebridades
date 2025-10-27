# 📂 VISUALIZAÇÃO COMPLETA - TODAS AS PASTAS E ARQUIVOS

## 🎯 RESUMO RÁPIDO

**Total:** 33 arquivos em 7 pastas + raiz  
**Código Python:** 5 arquivos (~35KB)  
**Documentação:** 9 arquivos Markdown (~50KB)  
**Visualizações:** 8 gráficos PNG (~1.5MB)  
**Dataset:** 1 CSV (51 celebridades, 22 atributos)

---

## 🏠 RAIZ - akinator_project/ (12 arquivos)

```
akinator_project/
├── CHANGELOG.md (2.4KB)
├── CONTRIBUTING.md (4.1KB)
├── ESTRUTURA.md (6.3KB)
├── ESTRUTURA_VISUAL.txt (6.9KB)
├── INDEX.md (6.9KB)
├── LICENSE (1.1KB)
├── MAPA_ARQUIVOS.md (10KB)
├── README.md (3.9KB)
├── .gitignore
├── quick_start.bat (1.6KB)
├── quick_start.sh (1.6KB)
├── requirements.txt (62B)
└── setup.py (1.4KB)
```

### 📋 Descrição dos Arquivos da Raiz:

| Arquivo | Tamanho | Descrição |
|---------|---------|-----------|
| **README.md** ⭐⭐⭐ | 3.9KB | Documentação principal do projeto |
| **INDEX.md** | 6.9KB | Índice de navegação completo |
| **MAPA_ARQUIVOS.md** | 10KB | Detalhes de cada arquivo |
| **ESTRUTURA.md** | 6.3KB | Árvore de diretórios |
| **ESTRUTURA_VISUAL.txt** | 6.9KB | Visualização artística |
| **CHANGELOG.md** | 2.4KB | Histórico de versões (v1.0 → v2.0) |
| **CONTRIBUTING.md** | 4.1KB | Guia de contribuição |
| **LICENSE** | 1.1KB | Licença MIT |
| **requirements.txt** | 62B | Dependências (pandas, matplotlib, etc) |
| **setup.py** | 1.4KB | Instalação do pacote |
| **quick_start.sh** | 1.6KB | Setup automático Linux/Mac |
| **quick_start.bat** | 1.6KB | Setup automático Windows |

---

## 💻 PASTA 1: src/ (3 arquivos - CÓDIGO FONTE)

```
src/
├── __init__.py (465B)
├── akinator.py (13KB) ⭐⭐⭐
└── analise_dataset.py (11KB)
```

### 📋 Descrição:

| Arquivo | Tamanho | Descrição |
|---------|---------|-----------|
| **__init__.py** | 465B | Inicializador do pacote Python |
| **akinator.py** ⭐⭐⭐ | 13KB | **ARQUIVO PRINCIPAL DO PROJETO**<br>• Classe Akinator completa<br>• Algoritmo de ganho de informação<br>• Sistema de perguntas inteligentes<br>• Filtragem progressiva<br>• Interface CLI<br>• ~500 linhas de código |
| **analise_dataset.py** | 11KB | Script de análise completa<br>• Gera 8 visualizações<br>• Estatísticas descritivas<br>• Análise de correlação<br>• TOP 5 melhores perguntas |

**Funções principais em akinator.py:**
- `calcular_ganho_informacao()` - IA
- `escolher_melhor_pergunta()` - Otimização
- `filtrar_candidatos()` - Filtragem
- `fazer_palpite()` - Decisão final
- `jogar()` - Loop do jogo

---

## 📊 PASTA 2: data/ (1 arquivo - DATASET)

```
data/
└── celebridades_dataset.csv (5.9KB)
```

### 📋 Descrição:

| Arquivo | Tamanho | Descrição |
|---------|---------|-----------|
| **celebridades_dataset.csv** | 5.9KB | **DATASET PRINCIPAL**<br>• 51 celebridades icônicas<br>• 22 atributos por pessoa<br>• Formato CSV com cabeçalho<br>• UTF-8 encoding |

**Conteúdo do dataset:**
- **Atores/Atrizes:** 23 (45%)
- **Cantores/Cantoras:** 14 (27%)
- **Atletas:** 6 (12%)
- **Empresários:** 4 (8%)
- **Outros:** 4 (8%)

**Atributos (22 colunas):**
1. nome
2. profissao
3. genero
4. nacionalidade
5. vivo
6. decada_nascimento
7. area_atuacao
8. premio_oscar
9. premio_grammy
10. premio_mundial
11. cabelo_loiro
12. barba
13. tatuagens
14. comedia
15. acao
16. romance
17. musica_pop
18. musica_rock
19. musica_rap
20. esporte_futebol
21. esporte_basquete
22. politica

---

## 📚 PASTA 3: docs/ (4 arquivos - DOCUMENTAÇÃO)

```
docs/
├── GUIA_USO.md (5.8KB)
├── PROJETO_COMPLETO.md (5.5KB)
├── README.md (4.2KB)
└── resultados_teste.txt (4.1KB)
```

### 📋 Descrição:

| Arquivo | Tamanho | Descrição |
|---------|---------|-----------|
| **README.md** | 4.2KB | Documentação técnica completa<br>• Explicação do algoritmo<br>• Conceitos de IA aplicados<br>• Detalhes do dataset |
| **GUIA_USO.md** | 5.8KB | Tutorial passo a passo<br>• Como jogar<br>• Como rodar demo<br>• Como gerar análises<br>• Exemplos práticos |
| **PROJETO_COMPLETO.md** | 5.5KB | Resumo executivo<br>• O que foi criado<br>• Resultados alcançados<br>• TOP 5 perguntas<br>• Lições aprendidas |
| **resultados_teste.txt** | 4.1KB | Métricas e resultados<br>• Taxa de acerto: 90%<br>• Média: 7.4 perguntas<br>• 10 testes detalhados<br>• Análise de performance |

---

## 🎨 PASTA 4: visualizations/ (8 arquivos - GRÁFICOS)

```
visualizations/
├── caracteristicas.png (99KB)
├── correlacao_atributos.png (670KB) ⭐ MAIOR
├── distribuicao_area.png (192KB)
├── distribuicao_decada.png (97KB)
├── distribuicao_genero.png (117KB)
├── distribuicao_profissao.png (111KB)
├── nacionalidades.png (111KB)
└── premios.png (93KB)
```

### 📋 Descrição:

| Arquivo | Tamanho | Tipo | Descrição |
|---------|---------|------|-----------|
| **distribuicao_profissao.png** | 111KB | Barras | Distribuição por profissão |
| **distribuicao_area.png** | 192KB | Pizza | Distribuição por área (Cinema 45%, Música 27%) |
| **distribuicao_genero.png** | 117KB | Pizza | Masculino 67%, Feminino 33% |
| **distribuicao_decada.png** | 97KB | Barras | Décadas de nascimento (1930s-1990s) |
| **nacionalidades.png** | 111KB | Barras | Top 10 países (EUA: 36, Inglaterra: 3) |
| **premios.png** | 93KB | Barras | Oscar: 11, Grammy: 12, Copa: 3 |
| **caracteristicas.png** | 99KB | Barras | Físicas: loiro 14, barba 16, tatuagens 18 |
| **correlacao_atributos.png** ⭐ | 670KB | Heatmap | Correlação 14x14 (300 DPI) |

**Total:** ~1.5MB de visualizações profissionais

---

## 🎯 PASTA 5: examples/ (1 arquivo - DEMONSTRAÇÃO)

```
examples/
└── demo_akinator.py (5.3KB)
```

### 📋 Descrição:

| Arquivo | Tamanho | Descrição |
|---------|---------|-----------|
| **demo_akinator.py** | 5.3KB | Demonstração automática<br>• Classe AkinatorDemo<br>• 10 testes automáticos<br>• Estatísticas finais<br>• Validação do algoritmo |

**Celebridades testadas:**
1. Lionel Messi ✅
2. Taylor Swift ❌
3. Leonardo DiCaprio ✅
4. Beyoncé ❌
5. Elon Musk ✅
6. Pelé ✅
7. Scarlett Johansson ✅
8. Michael Jackson ✅
9. Dwayne Johnson ✅
10. Rihanna ✅

**Resultado:** 9/10 acertos (90%)

---

## 🧪 PASTA 6: tests/ (2 arquivos - TESTES UNITÁRIOS)

```
tests/
├── __init__.py (0B)
└── test_akinator.py (6.7KB)
```

### 📋 Descrição:

| Arquivo | Tamanho | Descrição |
|---------|---------|-----------|
| **__init__.py** | 0B | Marca a pasta como pacote Python |
| **test_akinator.py** | 6.7KB | **TESTES COMPLETOS**<br>• 10+ testes unitários<br>• Framework: unittest<br>• 2 classes de teste<br>• Cobertura completa |

**Testes incluídos:**
1. ✅ test_dataset_carregado
2. ✅ test_colunas_dataset
3. ✅ test_candidatos_iniciais
4. ✅ test_ganho_informacao
5. ✅ test_escolher_pergunta
6. ✅ test_filtrar_candidatos_sim
7. ✅ test_filtrar_candidatos_nao
8. ✅ test_fazer_palpite_unico_candidato
9. ✅ test_perguntas_texto
10. ✅ test_diversidade_dataset
11. ✅ test_atributo_50_50_melhor
12. ✅ test_atributo_desequilibrado_pior

---

## 📓 PASTA 7: notebooks/ (1 arquivo - JUPYTER)

```
notebooks/
└── README.md (2.3KB)
```

### 📋 Descrição:

| Arquivo | Tamanho | Descrição |
|---------|---------|-----------|
| **README.md** | 2.3KB | Guia de notebooks (planejado)<br>• EDA - Análise exploratória<br>• Otimização do algoritmo<br>• ML avançado<br>• Expansão do dataset |

**Notebooks futuros:**
1. 01_exploratory_data_analysis.ipynb
2. 02_algorithm_optimization.ipynb
3. 03_machine_learning.ipynb
4. 04_dataset_expansion.ipynb

---

## 📊 ESTATÍSTICAS COMPLETAS

### Por Tipo de Arquivo:

| Tipo | Quantidade | Tamanho | Exemplos |
|------|-----------|---------|----------|
| **Python (.py)** | 5 | ~35KB | akinator.py, test_akinator.py |
| **Markdown (.md)** | 9 | ~50KB | README.md, INDEX.md |
| **Imagens (.png)** | 8 | ~1.5MB | correlacao_atributos.png |
| **Dados (.csv)** | 1 | 5.9KB | celebridades_dataset.csv |
| **Config (.txt, .py)** | 4 | ~3KB | requirements.txt, setup.py |
| **Scripts (.sh, .bat)** | 2 | ~3KB | quick_start.sh |
| **Licença** | 1 | 1.1KB | LICENSE |
| **Texto (.txt)** | 2 | ~11KB | resultados_teste.txt |

### Por Pasta:

| Pasta | Arquivos | Tamanho | % Total |
|-------|----------|---------|---------|
| **Raiz** | 12 | ~35KB | 2% |
| **src/** | 3 | ~24KB | 1.5% |
| **data/** | 1 | 5.9KB | 0.3% |
| **docs/** | 4 | ~20KB | 1.2% |
| **visualizations/** | 8 | ~1.5MB | 94% |
| **examples/** | 1 | 5.3KB | 0.3% |
| **tests/** | 2 | 6.7KB | 0.4% |
| **notebooks/** | 1 | 2.3KB | 0.1% |
| **TOTAL** | **33** | **~1.6MB** | **100%** |

---

## 🎯 ARQUIVOS ESSENCIAIS (TOP 10)

### ⭐⭐⭐ Imperdíveis:

1. **src/akinator.py** (13KB) - Código principal
2. **README.md** (3.9KB) - Documentação
3. **data/celebridades_dataset.csv** (5.9KB) - Dataset

### ⭐⭐ Muito Importantes:

4. **docs/GUIA_USO.md** (5.8KB) - Tutorial
5. **examples/demo_akinator.py** (5.3KB) - Demo
6. **tests/test_akinator.py** (6.7KB) - Testes

### ⭐ Importantes:

7. **INDEX.md** (6.9KB) - Navegação
8. **MAPA_ARQUIVOS.md** (10KB) - Detalhes
9. **src/analise_dataset.py** (11KB) - Análises
10. **CONTRIBUTING.md** (4.1KB) - Contribuir

---

## 🚀 COMANDOS RÁPIDOS

### Setup Inicial:
```bash
./quick_start.sh  # Linux/Mac
quick_start.bat   # Windows
```

### Executar:
```bash
# Jogar
cd src && python akinator.py

# Demo
cd examples && python demo_akinator.py

# Testes
cd tests && python test_akinator.py

# Análises
cd src && python analise_dataset.py
```

---

## 📦 DOWNLOAD

**Acesse o projeto completo:**
- [📁 akinator_project (pasta completa)](/)
- 33 arquivos prontos para uso
- 1.6MB total
- 100% funcional

---

**Criado em:** 27 de Outubro de 2025  
**Versão:** 2.0  
**Status:** ✅ Completo e Testado  
**Licença:** MIT (Open Source)
