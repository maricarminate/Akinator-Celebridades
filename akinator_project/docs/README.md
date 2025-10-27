# 🎮 AKINATOR DE CELEBRIDADES

Projeto de recriação do famoso jogo Akinator usando Python e técnicas de Machine Learning!

## 📋 Descrição do Projeto

Este projeto recria o Akinator - um jogo que adivinha em qual celebridade você está pensando através de uma série de perguntas inteligentes. O algoritmo usa técnicas de **ganho de informação** para escolher as melhores perguntas que dividem o conjunto de candidatos de forma otimizada.

## 🎯 Resultados

**Taxa de acerto: 90%**  
**Média de perguntas: 7.4 perguntas**

## 📊 Dataset

O dataset contém **51 celebridades famosas** com **22 atributos** cada:

### Categorias de Celebridades:
- 🎬 **23 atores/atrizes de cinema**
- 🎵 **14 cantores/cantoras**
- ⚽ **6 atletas (futebol e basquete)**
- 💼 **4 empresários de tecnologia**
- 📺 **2 apresentadores**
- 🏛️ **2 políticos**

### Atributos Utilizados:

#### Informações Básicas:
- Nome
- Profissão
- Gênero
- Nacionalidade
- Vivo/Falecido
- Década de nascimento
- Área de atuação

#### Prêmios:
- Oscar
- Grammy
- Copa do Mundo

#### Características Físicas:
- Cabelo loiro
- Barba
- Tatuagens

#### Estilos e Especialidades:
- Comédia, Ação, Romance (atores)
- Pop, Rock, Rap (cantores)
- Futebol, Basquete (atletas)
- Política

## 🧠 Como Funciona o Algoritmo

### 1. Ganho de Informação
O algoritmo calcula o **ganho de informação** de cada possível pergunta. Perguntas que dividem os candidatos aproximadamente pela metade (50/50) são priorizadas.

```python
def calcular_ganho_informacao(self, atributo: str, valor: str = None) -> float:
    total = len(self.candidatos_possiveis)
    sim = len(self.candidatos_possiveis[self.candidatos_possiveis[atributo] == 'sim'])
    proporcao = sim / total
    # Quanto mais próximo de 0.5, melhor
    return abs(0.5 - proporcao)
```

### 2. Seleção Inteligente de Perguntas
- Avalia todos os atributos disponíveis
- Escolhe aqueles que melhor dividem o conjunto
- Prioriza perguntas que não foram feitas ainda
- Para quando resta apenas 1 candidato

### 3. Filtragem Progressiva
A cada resposta, o algoritmo:
- Elimina candidatos incompatíveis
- Recalcula as melhores perguntas
- Continua até ter certeza ou esgotar perguntas

## 🎮 Como Usar

### Jogar Interativamente:
```bash
python3 akinator.py
```

### Rodar Demonstração Automática:
```bash
python3 demo_akinator.py
```

## 📁 Arquivos do Projeto

- **celebridades_dataset.csv** - Dataset com 51 celebridades
- **akinator.py** - Algoritmo principal do jogo
- **demo_akinator.py** - Demonstração automática com estatísticas

## 🌟 Exemplos de Celebridades no Dataset

### Esportes:
- Lionel Messi, Cristiano Ronaldo, Neymar Jr, Pelé
- Michael Jordan, LeBron James

### Música:
- Beyoncé, Taylor Swift, Rihanna, Ariana Grande
- Ed Sheeran, Bruno Mars, Eminem, Drake
- Michael Jackson, Madonna, Freddie Mercury

### Cinema:
- Leonardo DiCaprio, Brad Pitt, Tom Cruise
- Scarlett Johansson, Jennifer Lawrence, Meryl Streep
- Dwayne Johnson, Will Smith, Robert Downey Jr

### Tecnologia:
- Elon Musk, Mark Zuckerberg, Bill Gates, Steve Jobs

## 📈 Métricas de Performance

- ✅ **90% de taxa de acerto** em testes automatizados
- 📊 **7.4 perguntas em média** para identificar a celebridade
- 🎯 **51 celebridades** no banco de dados
- 🔢 **22 atributos** discriminantes por pessoa

## 🚀 Possíveis Melhorias Futuras

1. **Expandir o Dataset**
   - Adicionar mais celebridades (100+)
   - Incluir mais atributos específicos

2. **Interface Web**
   - Criar interface HTML/CSS/JS
   - Deploy na nuvem

3. **Machine Learning Avançado**
   - Usar Decision Trees do scikit-learn
   - Implementar Random Forest para maior precisão

4. **Modo de Aprendizado**
   - Permitir adicionar novas celebridades
   - Sistema de feedback para melhorar

5. **Análises Visuais**
   - Gráficos da árvore de decisão
   - Visualização do processo de eliminação

## 🤝 Contribuições

Este é um projeto educacional demonstrando:
- Algoritmos de busca e filtragem
- Conceitos de ganho de informação
- Manipulação de dados com Pandas
- Lógica de jogos interativos

## 📝 Licença

Projeto educacional - Livre para uso e modificação!

---

**Desenvolvido com ❤️ e Python 🐍**
