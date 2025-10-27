import pandas as pd
import random
from typing import List, Dict, Tuple
import os

class Akinator:
    def __init__(self, dataset_path: str):
        """Inicializa o Akinator com o dataset de celebridades"""
        self.df = pd.read_csv(dataset_path)
        self.candidatos_possiveis = self.df.copy()
        self.perguntas_feitas = []
        self.respostas = {}
        
        # Atributos que podem ser perguntados
        self.atributos_binarios = [
            'vivo', 'premio_oscar', 'premio_grammy', 'premio_mundial',
            'cabelo_loiro', 'barba', 'tatuagens', 'comedia', 'acao', 
            'romance', 'musica_pop', 'musica_rock', 'musica_rap',
            'esporte_futebol', 'esporte_basquete', 'politica'
        ]
        
        self.atributos_categoricos = {
            'profissao': ['ator', 'atriz', 'cantor', 'cantora', 'atleta', 'empresario', 'apresentadora', 'politico'],
            'genero': ['masculino', 'feminino'],
            'area_atuacao': ['cinema', 'musica', 'futebol', 'basquete', 'tecnologia', 'televisao', 'politica'],
            'decada_nascimento': ['1930s', '1940s', '1950s', '1960s', '1970s', '1980s', '1990s'],
            'nacionalidade': ['eua', 'brasil', 'inglaterra', 'argentina', 'portugal', 'canada', 'africa_do_sul']
        }
        
        # Mapeamento de perguntas amigáveis
        self.perguntas_texto = {
            'vivo': 'A pessoa está viva?',
            'genero_masculino': 'A pessoa é do gênero masculino?',
            'premio_oscar': 'A pessoa já ganhou um Oscar?',
            'premio_grammy': 'A pessoa já ganhou um Grammy?',
            'premio_mundial': 'A pessoa já ganhou uma Copa do Mundo?',
            'cabelo_loiro': 'A pessoa tem cabelo loiro?',
            'barba': 'A pessoa usa barba?',
            'tatuagens': 'A pessoa tem tatuagens visíveis?',
            'comedia': 'A pessoa atua em comédias?',
            'acao': 'A pessoa atua em filmes de ação?',
            'romance': 'A pessoa atua em filmes de romance?',
            'musica_pop': 'A pessoa canta música pop?',
            'musica_rock': 'A pessoa canta rock?',
            'musica_rap': 'A pessoa canta rap/hip-hop?',
            'esporte_futebol': 'A pessoa joga ou jogou futebol profissionalmente?',
            'esporte_basquete': 'A pessoa joga ou jogou basquete profissionalmente?',
            'politica': 'A pessoa está envolvida com política?',
            'profissao_ator': 'A pessoa é ator?',
            'profissao_atriz': 'A pessoa é atriz?',
            'profissao_cantor': 'A pessoa é cantor?',
            'profissao_cantora': 'A pessoa é cantora?',
            'profissao_atleta': 'A pessoa é atleta profissional?',
            'profissao_empresario': 'A pessoa é empresário(a)?',
            'area_atuacao_cinema': 'A pessoa trabalha no cinema?',
            'area_atuacao_musica': 'A pessoa trabalha com música?',
            'area_atuacao_futebol': 'A área de atuação da pessoa é futebol?',
            'area_atuacao_basquete': 'A área de atuação da pessoa é basquete?',
            'area_atuacao_tecnologia': 'A pessoa trabalha com tecnologia?',
            'decada_nascimento_1980s': 'A pessoa nasceu nos anos 1980?',
            'decada_nascimento_1990s': 'A pessoa nasceu nos anos 1990?',
            'decada_nascimento_1970s': 'A pessoa nasceu nos anos 1970?',
            'decada_nascimento_1960s': 'A pessoa nasceu nos anos 1960?',
            'decada_nascimento_1950s': 'A pessoa nasceu nos anos 1950 ou antes?',
            'nacionalidade_eua': 'A pessoa é americana?',
            'nacionalidade_brasil': 'A pessoa é brasileira?',
            'nacionalidade_inglaterra': 'A pessoa é inglesa?',
        }
    
    def calcular_ganho_informacao(self, atributo: str, valor: str = None) -> float:
        """
        Calcula o ganho de informação de uma pergunta.
        Quanto mais próximo de 0.5, melhor a pergunta divide os candidatos.
        """
        if len(self.candidatos_possiveis) <= 1:
            return 0
        
        if valor is None:  # Atributo binário
            total = len(self.candidatos_possiveis)
            sim = len(self.candidatos_possiveis[self.candidatos_possiveis[atributo] == 'sim'])
            proporcao = sim / total if total > 0 else 0
        else:  # Atributo categórico
            total = len(self.candidatos_possiveis)
            match = len(self.candidatos_possiveis[self.candidatos_possiveis[atributo] == valor])
            proporcao = match / total if total > 0 else 0
        
        # Quanto mais próximo de 0.5, melhor divide o conjunto
        return abs(0.5 - proporcao)
    
    def escolher_melhor_pergunta(self) -> Tuple[str, str]:
        """Escolhe a pergunta que melhor divide os candidatos restantes"""
        melhores_perguntas = []
        
        # Avaliar atributos binários
        for atributo in self.atributos_binarios:
            if atributo not in self.perguntas_feitas:
                ganho = self.calcular_ganho_informacao(atributo)
                if ganho < 0.4:  # Só considerar se dividir razoavelmente bem
                    melhores_perguntas.append((ganho, atributo, None))
        
        # Avaliar atributos categóricos
        for atributo, valores in self.atributos_categoricos.items():
            if atributo not in self.perguntas_feitas:
                for valor in valores:
                    ganho = self.calcular_ganho_informacao(atributo, valor)
                    if ganho < 0.4:
                        melhores_perguntas.append((ganho, atributo, valor))
        
        if not melhores_perguntas:
            # Se não houver boas perguntas, pegar qualquer uma não feita
            for atributo in self.atributos_binarios:
                if atributo not in self.perguntas_feitas:
                    return (atributo, None)
            for atributo in self.atributos_categoricos.keys():
                if atributo not in self.perguntas_feitas:
                    valores_possiveis = self.candidatos_possiveis[atributo].unique()
                    if len(valores_possiveis) > 0:
                        return (atributo, valores_possiveis[0])
            # Se realmente não houver mais perguntas, retornar None
            return (None, None)
        
        # Ordenar por ganho e escolher a melhor
        melhores_perguntas.sort(key=lambda x: x[0])
        return (melhores_perguntas[0][1], melhores_perguntas[0][2])
    
    def formatar_pergunta(self, atributo: str, valor: str = None) -> str:
        """Formata a pergunta de forma amigável"""
        if valor is None:
            return self.perguntas_texto.get(atributo, f"A pessoa tem o atributo {atributo}?")
        else:
            chave = f"{atributo}_{valor}"
            return self.perguntas_texto.get(chave, f"A pessoa é {valor}?")
    
    def filtrar_candidatos(self, atributo: str, resposta: str, valor: str = None):
        """Filtra os candidatos baseado na resposta"""
        if valor is None:  # Atributo binário
            if resposta.lower() in ['sim', 's', 'yes', 'y']:
                self.candidatos_possiveis = self.candidatos_possiveis[
                    self.candidatos_possiveis[atributo] == 'sim'
                ]
                self.respostas[atributo] = 'sim'
            else:
                self.candidatos_possiveis = self.candidatos_possiveis[
                    self.candidatos_possiveis[atributo] == 'nao'
                ]
                self.respostas[atributo] = 'nao'
        else:  # Atributo categórico
            if resposta.lower() in ['sim', 's', 'yes', 'y']:
                self.candidatos_possiveis = self.candidatos_possiveis[
                    self.candidatos_possiveis[atributo] == valor
                ]
                self.respostas[atributo] = valor
            else:
                self.candidatos_possiveis = self.candidatos_possiveis[
                    self.candidatos_possiveis[atributo] != valor
                ]
    
    def fazer_palpite(self) -> str:
        """Faz o palpite final"""
        if len(self.candidatos_possiveis) == 1:
            return self.candidatos_possiveis.iloc[0]['nome']
        elif len(self.candidatos_possiveis) > 0:
            # Se houver mais de um, escolher aleatório
            return self.candidatos_possiveis.sample(1).iloc[0]['nome']
        return None
    
    def jogar(self):
        """Loop principal do jogo"""
        self.limpar_tela()
        print("=" * 80)
        print("🎮 BEM-VINDO AO AKINATOR DE CELEBRIDADES! 🎮")
        print("=" * 80)
        print("\n📝 Pense em uma celebridade famosa e eu vou tentar adivinhar!")
        print("💡 Responda as perguntas com 'sim' (s) ou 'não' (n)")
        print("\n" + "=" * 80)
        input("\n🎯 Já pensou? Pressione ENTER para começar...")
        
        numero_pergunta = 1
        max_perguntas = 20
        
        while len(self.candidatos_possiveis) > 1 and numero_pergunta <= max_perguntas:
            self.limpar_tela()
            print(f"\n{'='*80}")
            print(f"📊 PERGUNTA #{numero_pergunta} | Candidatos restantes: {len(self.candidatos_possiveis)}")
            print(f"{'='*80}")
            
            # Escolher melhor pergunta
            resultado = self.escolher_melhor_pergunta()
            if resultado[0] is None:
                # Não há mais perguntas úteis
                break
            
            atributo, valor = resultado
            pergunta = self.formatar_pergunta(atributo, valor)
            
            print(f"\n❓ {pergunta}")
            resposta = input("➤ Sua resposta (sim/não): ").strip()
            
            while resposta.lower() not in ['sim', 's', 'não', 'nao', 'n', 'yes', 'y', 'no']:
                print("⚠️  Por favor, responda com 'sim' ou 'não'")
                resposta = input("➤ Sua resposta (sim/não): ").strip()
            
            # Filtrar candidatos
            self.filtrar_candidatos(atributo, resposta, valor)
            self.perguntas_feitas.append(atributo)
            
            numero_pergunta += 1
        
        # Fazer palpite final
        self.limpar_tela()
        print("\n" + "=" * 80)
        print("🔮 MOMENTO DA VERDADE!")
        print("=" * 80)
        
        if len(self.candidatos_possiveis) == 0:
            print("\n❌ Hmm... Não consegui encontrar ninguém com essas características!")
            print("🤔 Talvez a pessoa não esteja no meu banco de dados ainda.")
        else:
            palpite = self.fazer_palpite()
            print(f"\n💭 Deixa eu pensar...")
            input("⏳ Pressione ENTER para ver meu palpite...")
            print(f"\n✨ Você está pensando em: {palpite}! ✨")
            
            print("\n" + "=" * 80)
            confirmacao = input("🎯 Acertei? (sim/não): ").strip()
            
            if confirmacao.lower() in ['sim', 's', 'yes', 'y']:
                print("\n🎉 YESSS! EU SOU INCRÍVEL! 🎉")
                print("🏆 Mais uma vitória para o Akinator!")
            else:
                print("\n😅 Ahh, que pena! Mas quase lá!")
                print("📚 Vou aprender mais sobre celebridades!")
                if len(self.candidatos_possiveis) > 1:
                    print("\n🤔 Outras possibilidades que pensei:")
                    for _, candidato in self.candidatos_possiveis.head(5).iterrows():
                        print(f"   • {candidato['nome']}")
        
        print("\n" + "=" * 80)
        print("Obrigado por jogar! 🎮")
        print("=" * 80)
    
    def limpar_tela(self):
        """Limpa a tela do terminal"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def mostrar_estatisticas(self):
        """Mostra estatísticas do jogo"""
        print(f"\n📊 Perguntas feitas: {len(self.perguntas_feitas)}")
        print(f"🎯 Candidatos restantes: {len(self.candidatos_possiveis)}")


def main():
    # Inicializar o jogo
    import os
    dataset_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'celebridades_dataset.csv')
    akinator = Akinator(dataset_path)
    
    while True:
        akinator.jogar()
        
        print("\n")
        jogar_novamente = input("🔄 Quer jogar novamente? (sim/não): ").strip()
        if jogar_novamente.lower() not in ['sim', 's', 'yes', 'y']:
            print("\n👋 Até a próxima! Volte sempre!")
            break
        
        # Resetar para novo jogo
        akinator = Akinator('celebridades_dataset.csv')


if __name__ == "__main__":
    main()