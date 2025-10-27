<div align="center">

# 🎮 Akinator de Celebridades

**Um jogo interativo que adivinha em qual celebridade você está pensando usando Inteligência Artificial**

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-active-success.svg)]()
[![Contributions Welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Características](#-características) •
[Demo](#-demonstração) •
[Instalação](#-instalação) •
[Como Usar](#-como-usar) •
[Tecnologias](#-tecnologias) •
[Contribuir](#-como-contribuir)

---

### 🎯 Performance

```
Taxa de Acerto: 90% (9/10 testes)
Média de Perguntas: 7.4
Tempo de Resposta: < 0.1s
Celebridades: 51
```

</div>

---

## 🎬 Demonstração

```
🎮 BEM-VINDO AO AKINATOR DE CELEBRIDADES!

Pense em uma celebridade e responda as perguntas com 'sim' ou 'não'.

❓ A pessoa está viva? sim
❓ É do gênero masculino? sim
❓ Ganhou prêmio mundial? sim
❓ É jogador de futebol? sim
❓ É brasileiro? não
❓ Joga na Europa? sim
❓ Tem tatuagens? sim

💡 Eu acho que é... LIONEL MESSI!
✅ Acertei!

📊 Perguntas feitas: 7
🎯 Candidatos restantes: 1
```

---

## ✨ Características

🧠 **Inteligência Artificial**
- Algoritmo de Ganho de Informação (Information Gain)
- Árvore de Decisão otimizada
- Filtragem progressiva de candidatos

📊 **Alta Performance**
- 90% de taxa de acerto
- Média de apenas 7.4 perguntas
- Resposta instantânea

🎮 **Interativo**
- Interface CLI amigável
- Feedback em tempo real
- Modo demonstração automática

📈 **Análise de Dados**
- 8 visualizações profissionais
- Estatísticas descritivas
- Matriz de correlação

🧪 **Testado**
- 10+ testes unitários
- Cobertura completa
- Validação automática

📚 **Documentação Completa**
- Guias detalhados
- Exemplos de uso
- API documentada

---

## 📂 Estrutura do Projeto

```
akinator_project/
├── 📂 src/              # Código fonte
│   ├── akinator.py      # Classe principal (⭐)
│   └── analise_dataset.py
├── 📂 data/             # Dataset
│   └── celebridades_dataset.csv (51 celebridades)
├── 📂 docs/             # Documentação
├── 📂 visualizations/   # Gráficos (8 arquivos PNG)
├── 📂 examples/         # Exemplos e demo
├── 📂 tests/            # Testes unitários
└── 📂 notebooks/        # Jupyter notebooks
```

---

## 🚀 Instalação

### Pré-requisitos

- Python 3.8 ou superior
- pip

### Instalação Rápida

```bash
# Clone o repositório
git clone https://github.com/SEU-USUARIO/akinator-celebridades.git
cd akinator-celebridades

# Instale as dependências
pip install -r requirements.txt

# Ou use o setup automático
./quick_start.sh  # Linux/Mac
quick_start.bat   # Windows
```

### Dependências

```
pandas >= 2.0.0
matplotlib >= 3.7.0
seaborn >= 0.12.0
numpy >= 1.24.0
```

---

## 🎮 Como Usar

### 1. Jogar Interativamente

```bash
cd src
python akinator.py
```

Pense em uma celebridade e responda as perguntas com 'sim' ou 'não'!

### 2. Ver Demonstração Automática

```bash
cd examples
python demo_akinator.py
```

Executa 10 testes automáticos e mostra estatísticas.

### 3. Gerar Análises e Gráficos

```bash
cd src
python analise_dataset.py
```

Gera 8 visualizações na pasta `visualizations/`.

### 4. Executar Testes

```bash
cd tests
python test_akinator.py
```

Executa 10+ testes unitários.

---

## 📊 Dataset

O projeto inclui um dataset cuidadosamente curado com **51 celebridades icônicas**:

### Categorias

| Categoria | Quantidade | % |
|-----------|------------|---|
| 🎬 Cinema | 23 | 45% |
| 🎵 Música | 14 | 27% |
| ⚽ Esportes | 6 | 12% |
| 💼 Tecnologia | 4 | 8% |
| 📺 TV & Política | 4 | 8% |

### Atributos (22 por celebridade)

- **Demográficos:** nome, profissão, gênero, nacionalidade, vivo, década de nascimento
- **Área:** área de atuação
- **Prêmios:** Oscar, Grammy, Mundial
- **Físicos:** cabelo loiro, barba, tatuagens
- **Gêneros:** comédia, ação, romance
- **Música:** pop, rock, rap
- **Esportes:** futebol, basquete
- **Outros:** política

### Exemplos de Celebridades

**Esportes:** Lionel Messi, Cristiano Ronaldo, Michael Jordan, Pelé  
**Música:** Taylor Swift, Beyoncé, Michael Jackson, Rihanna  
**Cinema:** Leonardo DiCaprio, Scarlett Johansson, Dwayne Johnson  
**Tecnologia:** Elon Musk, Bill Gates, Mark Zuckerberg

---

## 🧠 Como Funciona

### Algoritmo de Ganho de Informação

O Akinator usa o conceito de **Ganho de Informação** da Teoria da Informação:

1. **Calcular Entropia:** Para cada atributo, calcula quão bem ele divide o conjunto
2. **Escolher Melhor Pergunta:** Seleciona o atributo que mais reduz a incerteza
3. **Filtrar Candidatos:** Remove celebridades que não correspondem à resposta
4. **Repetir:** Continua até encontrar a celebridade

```python
def calcular_ganho_informacao(self, atributo: str) -> float:
    """
    Quanto menor o valor, melhor a pergunta!
    Valor ideal: próximo de 0 (divide 50/50)
    """
    # Calcula proporção de sim/não
    # Retorna distância do ponto ideal
```

### Árvore de Decisão

O algoritmo constrói implicitamente uma árvore de decisão:

```
                    [51 celebridades]
                           |
                    Está vivo?
                   /           \
              [45 vivos]    [6 falecidos]
                  |              |
            Gênero M?        Gênero M?
              /    \           /    \
           [30]    [15]      [4]    [2]
            ...     ...      ...     ...
```

---

## 🛠️ Tecnologias

### Linguagem
- **Python 3.8+** - Linguagem principal

### Bibliotecas
- **Pandas** - Manipulação de dados
- **Matplotlib** - Visualizações
- **Seaborn** - Gráficos estatísticos
- **NumPy** - Operações numéricas

### Conceitos de IA
- **Information Gain** - Seleção de perguntas
- **Decision Trees** - Estrutura de decisão
- **Entropy** - Medida de incerteza
- **Binary Classification** - Classificação binária

---

## 📈 Resultados

### Métricas de Performance

| Métrica | Valor |
|---------|-------|
| Taxa de Acerto | 90% (9/10) |
| Média de Perguntas | 7.4 |
| Tempo por Pergunta | < 0.1s |
| Candidatos | 51 |
| Atributos | 22 |

### Top 5 Melhores Perguntas

1. **Gênero** - Divide 67%/33%
2. **Área de Atuação** - Alta discriminação
3. **Nacionalidade** - EUA vs Outros
4. **Prêmios** - Oscar/Grammy/Mundial
5. **Está Vivo** - 88%/12%

---

## 📸 Visualizações

O projeto inclui 8 visualizações profissionais:

| Visualização | Tipo | Descrição |
|--------------|------|-----------|
| Distribuição por Profissão | Barras | Atores, Cantores, Atletas |
| Distribuição por Área | Pizza | Cinema 45%, Música 27% |
| Distribuição por Gênero | Pizza | M 67%, F 33% |
| Distribuição Temporal | Barras | Por década (1930s-1990s) |
| Top Nacionalidades | Barras | EUA domina com 36 |
| Prêmios | Barras | Oscar, Grammy, Copa |
| Características Físicas | Barras | Loiro, Barba, Tatuagens |
| Correlação de Atributos | Heatmap | Matriz 14x14 |

---

## 🧪 Testes

### Executar Todos os Testes

```bash
cd tests
python test_akinator.py
```

### Cobertura de Testes

- ✅ Carregamento de dataset
- ✅ Validação de colunas
- ✅ Cálculo de ganho de informação
- ✅ Seleção de perguntas
- ✅ Filtragem de candidatos
- ✅ Sistema de palpites
- ✅ Diversidade de dados
- ✅ Casos extremos (50/50, 90/10)

---

## 🤝 Como Contribuir

Contribuições são muito bem-vindas! 🎉

### Formas de Contribuir

1. 🐛 **Reportar bugs** - Abra uma issue
2. 💡 **Sugerir features** - Compartilhe suas ideias
3. 🌟 **Adicionar celebridades** - Expanda o dataset
4. 📝 **Melhorar documentação** - Corrija ou adicione docs
5. 🧪 **Adicionar testes** - Aumente a cobertura
6. 🎨 **Criar visualizações** - Novos gráficos

### Processo

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/NovaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/NovaFeature`)
5. Abra um Pull Request

Leia [CONTRIBUTING.md](CONTRIBUTING.md) para mais detalhes.

---

## 📋 Roadmap

### v2.1 (Próxima versão)
- [ ] Adicionar 50+ novas celebridades
- [ ] Interface web com Flask
- [ ] Modo de aprendizado online
- [ ] API REST

### v3.0 (Futuro)
- [ ] Machine Learning avançado (Random Forest)
- [ ] Banco de dados PostgreSQL
- [ ] Sistema de ranking
- [ ] Modo multiplayer
- [ ] App mobile

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja [LICENSE](LICENSE) para mais detalhes.

```
MIT License - Você pode usar, copiar, modificar, distribuir livremente!
```

---

## 👥 Autores

**Projeto Akinator de Celebridades**

Desenvolvido como demonstração de conceitos de IA e Machine Learning.

---

## 🙏 Agradecimentos

- Inspirado no [Akinator](https://en.akinator.com/) original
- Dataset criado manualmente
- Algoritmo baseado em teoria da informação
- Comunidade Python

---

## 📞 Contato

- **Issues:** [GitHub Issues](https://github.com/maricarminate/akinator-celebridades/issues)
- **Pull Requests:** [GitHub PRs](https://github.com/maricarminate/akinator-celebridades/pulls)
- **Discussões:** [GitHub Discussions](https://github.com/maricarminate/akinator-celebridades/discussions)

---

## ⭐ Mostre seu Apoio

Se este projeto te ajudou, dê uma ⭐ no GitHub!

[![Star on GitHub](https://img.shields.io/github/stars/SEU-USUARIO/akinator-celebridades.svg?style=social)](https://github.com/SEU-USUARIO/akinator-celebridades/stargazers)

---

## 📊 Estatísticas

![GitHub last commit](https://img.shields.io/github/last-commit/SEU-USUARIO/akinator-celebridades)
![GitHub issues](https://img.shields.io/github/issues/SEU-USUARIO/akinator-celebridades)
![GitHub pull requests](https://img.shields.io/github/issues-pr/SEU-USUARIO/akinator-celebridades)
![GitHub](https://img.shields.io/github/license/SEU-USUARIO/akinator-celebridades)

---

<div align="center">

**Desenvolvido com ❤️ e Python**

[⬆ Voltar ao topo](#-akinator-de-celebridades)

</div>
