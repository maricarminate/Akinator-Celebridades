import pandas as pd
import sys
import os

# Adicionar o diretório src ao path para importar o módulo
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from akinator import Akinator

class AkinatorDemo:
    """Versão demo do Akinator que simula respostas automaticamente"""
    
    def __init__(self, dataset_path: str):
        self.akinator = Akinator(dataset_path)
        self.df = pd.read_csv(dataset_path)
    
    def simular_jogo(self, celebridade_alvo: str):
        """Simula um jogo completo com respostas automáticas"""
        print("=" * 80)
        print(f"🎯 SIMULAÇÃO: Tentando adivinhar '{celebridade_alvo}'")
        print("=" * 80)
        
        # Encontrar a celebridade no dataset
        if celebridade_alvo not in self.df['nome'].values:
            print(f"❌ Erro: '{celebridade_alvo}' não está no dataset!")
            return False
        
        celebridade_data = self.df[self.df['nome'] == celebridade_alvo].iloc[0]
        print(f"\n📋 Atributos da celebridade escolhida:")
        print(f"   • Profissão: {celebridade_data['profissao']}")
        print(f"   • Gênero: {celebridade_data['genero']}")
        print(f"   • Nacionalidade: {celebridade_data['nacionalidade']}")
        print(f"   • Vivo: {celebridade_data['vivo']}")
        print(f"   • Área: {celebridade_data['area_atuacao']}")
        
        print("\n" + "=" * 80)
        print("🎮 INICIANDO JOGO...")
        print("=" * 80 + "\n")
        
        numero_pergunta = 1
        max_perguntas = 20
        
        while len(self.akinator.candidatos_possiveis) > 1 and numero_pergunta <= max_perguntas:
            print(f"\n📊 PERGUNTA #{numero_pergunta} | Candidatos: {len(self.akinator.candidatos_possiveis)}")
            
            # Escolher pergunta
            resultado = self.akinator.escolher_melhor_pergunta()
            if resultado[0] is None:
                # Não há mais perguntas úteis
                print("⚠️  Não há mais perguntas úteis disponíveis!")
                break
            
            atributo, valor = resultado
            pergunta = self.akinator.formatar_pergunta(atributo, valor)
            
            print(f"❓ {pergunta}")
            
            # Simular resposta baseada nos dados da celebridade
            if valor is None:  # Atributo binário
                resposta_correta = celebridade_data[atributo]
                resposta = 'sim' if resposta_correta == 'sim' else 'não'
            else:  # Atributo categórico
                resposta_correta = celebridade_data[atributo]
                resposta = 'sim' if resposta_correta == valor else 'não'
            
            print(f"✅ Resposta: {resposta}")
            
            # Filtrar candidatos
            self.akinator.filtrar_candidatos(atributo, resposta, valor)
            self.akinator.perguntas_feitas.append(atributo)
            
            # Mostrar alguns candidatos restantes
            if len(self.akinator.candidatos_possiveis) <= 10:
                print(f"   💭 Possibilidades: {', '.join(self.akinator.candidatos_possiveis['nome'].tolist()[:5])}")
            
            numero_pergunta += 1
        
        # Palpite final
        print("\n" + "=" * 80)
        print("🔮 FAZENDO PALPITE FINAL...")
        print("=" * 80)
        
        palpite = self.akinator.fazer_palpite()
        
        if palpite == celebridade_alvo:
            print(f"\n🎉 ACERTOU! Palpite: {palpite}")
            print(f"✨ Foram necessárias {numero_pergunta - 1} perguntas!")
            return True
        else:
            print(f"\n❌ ERROU! Palpite: {palpite} | Correto: {celebridade_alvo}")
            print(f"📊 Candidatos finais: {len(self.akinator.candidatos_possiveis)}")
            if len(self.akinator.candidatos_possiveis) > 0:
                print(f"   Opções: {', '.join(self.akinator.candidatos_possiveis['nome'].tolist()[:10])}")
            return False


def main():
    print("🎮 DEMONSTRAÇÃO DO ALGORITMO AKINATOR")
    print("=" * 80)
    
    dataset_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'celebridades_dataset.csv')
    demo = AkinatorDemo(dataset_path)
    
    # Testar com diferentes celebridades
    celebridades_teste = [
        'Lionel Messi',
        'Taylor Swift',
        'Leonardo DiCaprio',
        'Beyoncé',
        'Elon Musk',
        'Pelé',
        'Scarlett Johansson',
        'Michael Jackson',
        'Dwayne Johnson',
        'Rihanna'
    ]
    
    print(f"\n🧪 Testando com {len(celebridades_teste)} celebridades...\n")
    
    acertos = 0
    total_perguntas = 0
    
    for i, celebridade in enumerate(celebridades_teste, 1):
        print(f"\n{'#' * 80}")
        print(f"TESTE {i}/{len(celebridades_teste)}")
        print(f"{'#' * 80}")
        
        # Resetar Akinator
        demo.akinator = Akinator(dataset_path)
        
        # Simular jogo
        acertou = demo.simular_jogo(celebridade)
        perguntas_usadas = len(demo.akinator.perguntas_feitas)
        
        if acertou:
            acertos += 1
            total_perguntas += perguntas_usadas
    
    # Estatísticas finais
    print("\n\n" + "=" * 80)
    print("📈 ESTATÍSTICAS FINAIS")
    print("=" * 80)
    print(f"✅ Taxa de acerto: {acertos}/{len(celebridades_teste)} ({acertos/len(celebridades_teste)*100:.1f}%)")
    if acertos > 0:
        print(f"📊 Média de perguntas: {total_perguntas/acertos:.1f} perguntas")
    print("=" * 80)


if __name__ == "__main__":
    main()