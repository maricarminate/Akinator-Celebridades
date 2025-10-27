import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import numpy as np

# Configurar estilo dos gráficos
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Carregar dataset
import os
dataset_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'celebridades_dataset.csv')
df = pd.read_csv(dataset_path)

print("=" * 80)
print("📊 ANÁLISE COMPLETA DO DATASET AKINATOR")
print("=" * 80)

# ============================================================================
# 1. ESTATÍSTICAS GERAIS
# ============================================================================
print("\n" + "=" * 80)
print("1️⃣ ESTATÍSTICAS GERAIS")
print("=" * 80)

print(f"\n📌 Total de celebridades: {len(df)}")
print(f"📌 Total de atributos: {len(df.columns)}")
print(f"📌 Atributos binários: 16")
print(f"📌 Atributos categóricos: 6")

# ============================================================================
# 2. DISTRIBUIÇÃO POR PROFISSÃO
# ============================================================================
print("\n" + "=" * 80)
print("2️⃣ DISTRIBUIÇÃO POR PROFISSÃO")
print("=" * 80)

profissao_counts = df['profissao'].value_counts()
print("\n", profissao_counts)

plt.figure(figsize=(10, 6))
profissao_counts.plot(kind='barh', color='skyblue')
plt.title('Distribuição de Celebridades por Profissão', fontsize=16, fontweight='bold')
plt.xlabel('Quantidade', fontsize=12)
plt.ylabel('Profissão', fontsize=12)
plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/distribuicao_profissao.png', dpi=300, bbox_inches='tight')
print("\n✅ Gráfico salvo: distribuicao_profissao.png")
plt.close()

# ============================================================================
# 3. DISTRIBUIÇÃO POR ÁREA DE ATUAÇÃO
# ============================================================================
print("\n" + "=" * 80)
print("3️⃣ DISTRIBUIÇÃO POR ÁREA DE ATUAÇÃO")
print("=" * 80)

area_counts = df['area_atuacao'].value_counts()
print("\n", area_counts)

plt.figure(figsize=(10, 6))
colors = plt.cm.Set3(np.linspace(0, 1, len(area_counts)))
plt.pie(area_counts, labels=area_counts.index, autopct='%1.1f%%', colors=colors, startangle=90)
plt.title('Distribuição por Área de Atuação', fontsize=16, fontweight='bold')
plt.axis('equal')
plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/distribuicao_area.png', dpi=300, bbox_inches='tight')
print("\n✅ Gráfico salvo: distribuicao_area.png")
plt.close()

# ============================================================================
# 4. PRÊMIOS E CONQUISTAS
# ============================================================================
print("\n" + "=" * 80)
print("4️⃣ PRÊMIOS E CONQUISTAS")
print("=" * 80)

premios = {
    'Oscar': df['premio_oscar'].value_counts().get('sim', 0),
    'Grammy': df['premio_grammy'].value_counts().get('sim', 0),
    'Copa do Mundo': df['premio_mundial'].value_counts().get('sim', 0)
}

print(f"\n🏆 Com Oscar: {premios['Oscar']} ({premios['Oscar']/len(df)*100:.1f}%)")
print(f"🎵 Com Grammy: {premios['Grammy']} ({premios['Grammy']/len(df)*100:.1f}%)")
print(f"⚽ Com Copa do Mundo: {premios['Copa do Mundo']} ({premios['Copa do Mundo']/len(df)*100:.1f}%)")

plt.figure(figsize=(10, 6))
plt.bar(premios.keys(), premios.values(), color=['gold', 'purple', 'green'])
plt.title('Quantidade de Celebridades com Prêmios', fontsize=16, fontweight='bold')
plt.xlabel('Tipo de Prêmio', fontsize=12)
plt.ylabel('Quantidade', fontsize=12)
plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/premios.png', dpi=300, bbox_inches='tight')
print("\n✅ Gráfico salvo: premios.png")
plt.close()

# ============================================================================
# 5. CARACTERÍSTICAS FÍSICAS
# ============================================================================
print("\n" + "=" * 80)
print("5️⃣ CARACTERÍSTICAS FÍSICAS")
print("=" * 80)

caracteristicas = {
    'Cabelo Loiro': df['cabelo_loiro'].value_counts().get('sim', 0),
    'Barba': df['barba'].value_counts().get('sim', 0),
    'Tatuagens': df['tatuagens'].value_counts().get('sim', 0)
}

for nome, qtd in caracteristicas.items():
    print(f"{nome}: {qtd} ({qtd/len(df)*100:.1f}%)")

plt.figure(figsize=(10, 6))
plt.bar(caracteristicas.keys(), caracteristicas.values(), color=['yellow', 'brown', 'blue'])
plt.title('Características Físicas das Celebridades', fontsize=16, fontweight='bold')
plt.xlabel('Característica', fontsize=12)
plt.ylabel('Quantidade', fontsize=12)
plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/caracteristicas.png', dpi=300, bbox_inches='tight')
print("\n✅ Gráfico salvo: caracteristicas.png")
plt.close()

# ============================================================================
# 6. DISTRIBUIÇÃO POR GÊNERO
# ============================================================================
print("\n" + "=" * 80)
print("6️⃣ DISTRIBUIÇÃO POR GÊNERO")
print("=" * 80)

genero_counts = df['genero'].value_counts()
print("\n", genero_counts)

plt.figure(figsize=(8, 8))
colors = ['lightblue', 'pink']
plt.pie(genero_counts, labels=genero_counts.index, autopct='%1.1f%%', colors=colors, startangle=90)
plt.title('Distribuição por Gênero', fontsize=16, fontweight='bold')
plt.axis('equal')
plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/distribuicao_genero.png', dpi=300, bbox_inches='tight')
print("\n✅ Gráfico salvo: distribuicao_genero.png")
plt.close()

# ============================================================================
# 7. DISTRIBUIÇÃO POR DÉCADA DE NASCIMENTO
# ============================================================================
print("\n" + "=" * 80)
print("7️⃣ DISTRIBUIÇÃO POR DÉCADA DE NASCIMENTO")
print("=" * 80)

decada_counts = df['decada_nascimento'].value_counts().sort_index()
print("\n", decada_counts)

plt.figure(figsize=(10, 6))
decada_counts.plot(kind='bar', color='coral')
plt.title('Distribuição por Década de Nascimento', fontsize=16, fontweight='bold')
plt.xlabel('Década', fontsize=12)
plt.ylabel('Quantidade', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/distribuicao_decada.png', dpi=300, bbox_inches='tight')
print("\n✅ Gráfico salvo: distribuicao_decada.png")
plt.close()

# ============================================================================
# 8. TOP 10 NACIONALIDADES
# ============================================================================
print("\n" + "=" * 80)
print("8️⃣ TOP 10 NACIONALIDADES")
print("=" * 80)

nacionalidade_counts = df['nacionalidade'].value_counts().head(10)
print("\n", nacionalidade_counts)

plt.figure(figsize=(10, 6))
nacionalidade_counts.plot(kind='barh', color='lightgreen')
plt.title('Top 10 Nacionalidades', fontsize=16, fontweight='bold')
plt.xlabel('Quantidade', fontsize=12)
plt.ylabel('Nacionalidade', fontsize=12)
plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/nacionalidades.png', dpi=300, bbox_inches='tight')
print("\n✅ Gráfico salvo: nacionalidades.png")
plt.close()

# ============================================================================
# 9. STATUS VIVO/FALECIDO
# ============================================================================
print("\n" + "=" * 80)
print("9️⃣ STATUS VIVO/FALECIDO")
print("=" * 80)

vivo_counts = df['vivo'].value_counts()
print("\n", vivo_counts)

falecidos = df[df['vivo'] == 'nao']['nome'].tolist()
print(f"\n💀 Celebridades falecidas no dataset:")
for nome in falecidos:
    print(f"   • {nome}")

# ============================================================================
# 10. MATRIZ DE CORRELAÇÃO (ATRIBUTOS BINÁRIOS)
# ============================================================================
print("\n" + "=" * 80)
print("🔟 ANÁLISE DE CORRELAÇÃO ENTRE ATRIBUTOS")
print("=" * 80)

# Converter atributos binários para numérico
atributos_binarios = [
    'premio_oscar', 'premio_grammy', 'premio_mundial',
    'cabelo_loiro', 'barba', 'tatuagens',
    'comedia', 'acao', 'romance',
    'musica_pop', 'musica_rock', 'musica_rap',
    'esporte_futebol', 'esporte_basquete'
]

df_numeric = df[atributos_binarios].apply(lambda x: x.map({'sim': 1, 'nao': 0}))
correlation = df_numeric.corr()

plt.figure(figsize=(14, 12))
sns.heatmap(correlation, annot=True, fmt='.2f', cmap='coolwarm', center=0,
            square=True, linewidths=1, cbar_kws={"shrink": 0.8})
plt.title('Correlação Entre Atributos Binários', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/correlacao_atributos.png', dpi=300, bbox_inches='tight')
print("\n✅ Gráfico salvo: correlacao_atributos.png")
plt.close()

# ============================================================================
# 11. ANÁLISE DE GANHO DE INFORMAÇÃO
# ============================================================================
print("\n" + "=" * 80)
print("1️⃣1️⃣ ANÁLISE DE GANHO DE INFORMAÇÃO (QUALIDADE DAS PERGUNTAS)")
print("=" * 80)

def calcular_ganho_info(atributo):
    total = len(df)
    sim = len(df[df[atributo] == 'sim'])
    proporcao = sim / total
    # Quanto mais próximo de 0.5, melhor divide
    ganho = abs(0.5 - proporcao)
    return proporcao, ganho

print("\n📊 Atributos ordenados por qualidade (quanto menor o valor, melhor divide):\n")
ganhos = {}
for attr in atributos_binarios:
    prop, ganho = calcular_ganho_info(attr)
    ganhos[attr] = (prop, ganho)
    print(f"{attr:20s} | Proporção: {prop:.2f} | Ganho: {ganho:.3f}")

# Ordenar por ganho
melhores = sorted(ganhos.items(), key=lambda x: x[1][1])
print("\n🏆 TOP 5 MELHORES PERGUNTAS (melhor divisão):")
for i, (attr, (prop, ganho)) in enumerate(melhores[:5], 1):
    print(f"{i}. {attr} (ganho: {ganho:.3f})")

# ============================================================================
# RESUMO FINAL
# ============================================================================
print("\n" + "=" * 80)
print("📈 RESUMO FINAL")
print("=" * 80)
print(f"""
✅ Dataset completo com {len(df)} celebridades
✅ {len(df.columns)} atributos por pessoa
✅ Diversidade geográfica: {len(df['nacionalidade'].unique())} países
✅ Cobertura temporal: {len(df['decada_nascimento'].unique())} décadas
✅ {len(df[df['vivo'] == 'sim'])} celebridades vivas, {len(df[df['vivo'] == 'nao'])} falecidas

🎯 Dataset otimizado para o algoritmo Akinator!
📊 Todos os gráficos foram salvos em: /mnt/user-data/outputs/
""")
print("=" * 80)