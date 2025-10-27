# Guia de Contribuição

Obrigado por considerar contribuir para o Akinator de Celebridades! 🎉

## 🤝 Como Contribuir

### Reportando Bugs

Se você encontrou um bug, por favor abra uma issue incluindo:
- Descrição clara do problema
- Passos para reproduzir
- Comportamento esperado vs. atual
- Screenshots (se aplicável)
- Informações do ambiente (Python version, OS, etc.)

### Sugerindo Melhorias

Adoramos sugestões! Para propor uma nova feature:
- Verifique se já não existe uma issue similar
- Descreva claramente a funcionalidade
- Explique por que seria útil
- Se possível, sugira uma implementação

### Adicionando Celebridades

Para adicionar novas celebridades ao dataset:

1. Edite `data/celebridades_dataset.csv`
2. Mantenha o formato consistente
3. Preencha todos os 22 atributos
4. Certifique-se de que a celebridade é amplamente conhecida
5. Teste o jogo após a adição

**Formato do CSV:**
```csv
nome,profissao,genero,nacionalidade,vivo,decada_nascimento,area_atuacao,premio_oscar,premio_grammy,premio_mundial,cabelo_loiro,barba,tatuagens,comedia,acao,romance,musica_pop,musica_rock,musica_rap,esporte_futebol,esporte_basquete,politica
```

### Pull Requests

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/NovaFeature`)
5. Abra um Pull Request

#### Checklist para Pull Requests:
- [ ] O código segue o estilo do projeto
- [ ] Comentários foram adicionados onde necessário
- [ ] A documentação foi atualizada
- [ ] Os testes passam
- [ ] Novas funcionalidades têm testes

## 💻 Configuração do Ambiente de Desenvolvimento

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/akinator-celebridades.git
cd akinator-celebridades

# Crie um ambiente virtual
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate

# Instale as dependências
pip install -r requirements.txt

# Execute os testes
python examples/demo_akinator.py
```

## 📝 Estilo de Código

- Use **PEP 8** para Python
- Docstrings para funções e classes
- Comentários em português
- Nomes de variáveis descritivos

**Exemplo:**
```python
def calcular_ganho_informacao(self, atributo: str) -> float:
    """
    Calcula o ganho de informação de uma pergunta.
    
    Args:
        atributo: Nome do atributo a ser avaliado
        
    Returns:
        Valor do ganho de informação (quanto menor, melhor)
    """
    # Implementação...
```

## 🧪 Testes

Antes de submeter um PR:

```bash
# Execute a demonstração
cd examples
python demo_akinator.py

# Execute a análise
cd ../src
python analise_dataset.py

# Verifique se não há erros
```

## 📚 Áreas que Precisam de Ajuda

Estamos especialmente interessados em contribuições nas seguintes áreas:

### 🌟 Alta Prioridade
- [ ] Adicionar mais celebridades (objetivo: 100+)
- [ ] Criar testes unitários (pasta `tests/`)
- [ ] Melhorar algoritmo de seleção de perguntas
- [ ] Adicionar mais atributos discriminantes

### 🎯 Média Prioridade
- [ ] Interface web com Flask/Streamlit
- [ ] Jupyter notebooks com análises (pasta `notebooks/`)
- [ ] Modo de jogo em equipe
- [ ] Sistema de ranking

### 💡 Baixa Prioridade
- [ ] Internacionalização (i18n)
- [ ] Suporte a múltiplos idiomas
- [ ] Mobile app
- [ ] API REST

## 🎨 Adicionando Visualizações

Para adicionar novas visualizações ao `analise_dataset.py`:

1. Importe as bibliotecas necessárias
2. Crie a visualização usando matplotlib/seaborn
3. Salve como PNG em `visualizations/`
4. Adicione descrição na documentação

## 📖 Documentação

Ao adicionar novas features:
- Atualize o `README.md`
- Adicione exemplos no `GUIA_USO.md`
- Documente mudanças no `CHANGELOG.md`

## ❓ Dúvidas?

Se tiver dúvidas sobre como contribuir:
- Abra uma issue com a tag "question"
- Entre em contato com os mantenedores

## 🎉 Reconhecimento

Todos os contribuidores serão reconhecidos no README e terão seus nomes
adicionados à lista de contribuidores.

---

**Obrigado por tornar este projeto melhor!** ❤️
