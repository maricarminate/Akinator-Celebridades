# 🎮 GUIA RÁPIDO - AKINATOR DE CELEBRIDADES

## 🚀 Como Usar

### 1. Jogar Interativamente

```bash
python3 akinator.py
```

**Como jogar:**
1. Pense em uma celebridade do dataset
2. Responda as perguntas com 'sim' (s) ou 'não' (n)
3. O Akinator vai tentar adivinhar!

**Exemplo de sessão:**
```
🎮 BEM-VINDO AO AKINATOR DE CELEBRIDADES! 🎮

📝 Pense em uma celebridade famosa e eu vou tentar adivinhar!
💡 Responda as perguntas com 'sim' (s) ou 'não' (n)

🎯 Já pensou? Pressione ENTER para começar...

📊 PERGUNTA #1 | Candidatos restantes: 51
❓ A pessoa trabalha no cinema?
➤ Sua resposta (sim/não): não

📊 PERGUNTA #2 | Candidatos restantes: 28
❓ A pessoa já ganhou um Grammy?
➤ Sua resposta (sim/não): sim

📊 PERGUNTA #3 | Candidatos restantes: 12
❓ A pessoa tem tatuagens visíveis?
➤ Sua resposta (sim/não): sim

...

🔮 MOMENTO DA VERDADE!
✨ Você está pensando em: Rihanna! ✨

🎯 Acertei? (sim/não): sim
🎉 YESSS! EU SOU INCRÍVEL! 🎉
```

---

### 2. Demonstração Automática

```bash
python3 demo_akinator.py
```

Este script roda 10 testes automatizados e mostra:
- Cada pergunta feita
- Candidatos restantes a cada etapa
- Taxa de acerto final
- Média de perguntas necessárias

**Exemplo de saída:**
```
🎮 DEMONSTRAÇÃO DO ALGORITMO AKINATOR

🧪 Testando com 10 celebridades...

TESTE 1/10
🎯 SIMULAÇÃO: Tentando adivinhar 'Lionel Messi'

📋 Atributos da celebridade escolhida:
   • Profissão: atleta
   • Gênero: masculino
   • Nacionalidade: argentina
   • Vivo: sim
   • Área: futebol

🎮 INICIANDO JOGO...

📊 PERGUNTA #1 | Candidatos: 51
❓ A pessoa trabalha no cinema?
✅ Resposta: não

...

🎉 ACERTOU! Palpite: Lionel Messi
✨ Foram necessárias 4 perguntas!

================================================================================
📈 ESTATÍSTICAS FINAIS
================================================================================
✅ Taxa de acerto: 9/10 (90.0%)
📊 Média de perguntas: 7.4 perguntas
```

---

### 3. Análise do Dataset

```bash
python3 analise_dataset.py
```

Gera análises completas com gráficos:
- Distribuição por profissão
- Distribuição por área de atuação
- Prêmios e conquistas
- Características físicas
- Distribuição por gênero
- Distribuição temporal
- Nacionalidades
- Correlação entre atributos
- Análise de ganho de informação

**Todos os gráficos são salvos como PNG!**

---

## 📊 Arquivos do Projeto

```
outputs/
├── README.md                      # Documentação completa
├── celebridades_dataset.csv       # Dataset com 51 celebridades
├── akinator.py                    # Jogo interativo
├── demo_akinator.py               # Demonstração automática
├── analise_dataset.py             # Script de análise
│
├── distribuicao_profissao.png     # Gráfico de profissões
├── distribuicao_area.png          # Gráfico de áreas
├── premios.png                    # Gráfico de prêmios
├── caracteristicas.png            # Características físicas
├── distribuicao_genero.png        # Distribuição de gênero
├── distribuicao_decada.png        # Distribuição temporal
├── nacionalidades.png             # Top nacionalidades
└── correlacao_atributos.png       # Matriz de correlação
```

---

## 🎯 Celebridades no Dataset

### Esportes ⚽🏀
- **Futebol:** Lionel Messi, Cristiano Ronaldo, Neymar Jr, Pelé
- **Basquete:** Michael Jordan, LeBron James

### Música 🎵
- **Pop:** Beyoncé, Taylor Swift, Rihanna, Ariana Grande, Madonna
- **Rock:** Freddie Mercury, Elvis Presley
- **Rap:** Eminem, Drake, Post Malone
- **Outros:** Ed Sheeran, Bruno Mars, Michael Jackson, Bob Marley

### Cinema 🎬
- **Atores:** Leonardo DiCaprio, Brad Pitt, Tom Cruise, Johnny Depp, 
  Robert Downey Jr, Dwayne Johnson, Will Smith, Denzel Washington, 
  Morgan Freeman, Jim Carrey, Adam Sandler, Kevin Hart, Robin Williams
- **Atrizes:** Angelina Jolie, Scarlett Johansson, Jennifer Lawrence, 
  Emma Watson, Meryl Streep, Julia Roberts, Charlize Theron, 
  Zendaya, Margot Robbie, Gal Gadot

### Tecnologia 💻
- Elon Musk, Mark Zuckerberg, Bill Gates, Steve Jobs

### Televisão 📺
- Oprah Winfrey, Ellen DeGeneres

### Política 🏛️
- Barack Obama, Donald Trump

---

## 📈 Performance do Algoritmo

### Métricas Atuais:
- ✅ **Taxa de Acerto: 90%**
- 📊 **Média de Perguntas: 7.4**
- 🎯 **51 Celebridades no banco**
- 🔢 **22 Atributos por pessoa**

### Como Funciona:

1. **Ganho de Informação**
   - Calcula qual pergunta melhor divide os candidatos
   - Prioriza perguntas que dividem ~50/50

2. **Eliminação Progressiva**
   - A cada resposta, elimina candidatos incompatíveis
   - Continua até restar 1 candidato

3. **Atributos Inteligentes**
   - Usa características discriminantes
   - Prioriza atributos com maior ganho de informação

---

## 🔧 Requisitos

```bash
pip install pandas matplotlib seaborn numpy
```

---

## 💡 Dicas para Jogar

1. **Seja honesto nas respostas** - O algoritmo depende de respostas corretas!
2. **Pense em celebridades famosas** - Quanto mais conhecida, melhor
3. **Se errar:** O algoritmo mostra outras possibilidades que considerou

---

## 🎓 Conceitos de IA Aplicados

- **Árvore de Decisão**: Estrutura lógica de perguntas
- **Ganho de Informação**: Otimização de perguntas
- **Filtragem Progressiva**: Eliminação de candidatos
- **Entropia**: Medida de incerteza do sistema

---

## 🚀 Próximas Melhorias

- [ ] Adicionar mais celebridades (100+)
- [ ] Interface web com Flask/Streamlit
- [ ] Sistema de aprendizado online
- [ ] Visualização da árvore de decisão
- [ ] Modo multiplayer

---

**Desenvolvido com ❤️ usando Python, Pandas e conceitos de Machine Learning!**
