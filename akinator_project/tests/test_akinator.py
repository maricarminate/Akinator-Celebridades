"""
Testes unitários para o Akinator de Celebridades
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

import unittest
import pandas as pd
from src.akinator import Akinator


class TestAkinator(unittest.TestCase):
    """Testes para a classe Akinator"""
    
    def setUp(self):
        """Configuração executada antes de cada teste"""
        self.dataset_path = os.path.join(
            os.path.dirname(__file__), 
            '..', 
            'data', 
            'celebridades_dataset.csv'
        )
        self.akinator = Akinator(self.dataset_path)
    
    def test_dataset_carregado(self):
        """Testa se o dataset foi carregado corretamente"""
        self.assertIsNotNone(self.akinator.df)
        self.assertGreater(len(self.akinator.df), 0)
        print(f"✅ Dataset carregado com {len(self.akinator.df)} celebridades")
    
    def test_colunas_dataset(self):
        """Testa se todas as colunas necessárias existem"""
        colunas_esperadas = [
            'nome', 'profissao', 'genero', 'nacionalidade', 'vivo',
            'decada_nascimento', 'area_atuacao', 'premio_oscar',
            'premio_grammy', 'premio_mundial'
        ]
        for coluna in colunas_esperadas:
            self.assertIn(coluna, self.akinator.df.columns)
        print("✅ Todas as colunas necessárias estão presentes")
    
    def test_candidatos_iniciais(self):
        """Testa se todos os candidatos estão disponíveis no início"""
        self.assertEqual(
            len(self.akinator.candidatos_possiveis),
            len(self.akinator.df)
        )
        print(f"✅ {len(self.akinator.candidatos_possiveis)} candidatos iniciais")
    
    def test_ganho_informacao(self):
        """Testa o cálculo de ganho de informação"""
        ganho = self.akinator.calcular_ganho_informacao('vivo')
        self.assertIsInstance(ganho, float)
        self.assertGreaterEqual(ganho, 0)
        self.assertLessEqual(ganho, 0.5)
        print(f"✅ Ganho de informação calculado: {ganho:.3f}")
    
    def test_escolher_pergunta(self):
        """Testa a seleção de perguntas"""
        atributo, valor = self.akinator.escolher_melhor_pergunta()
        self.assertIsNotNone(atributo)
        print(f"✅ Primeira pergunta selecionada: {atributo}")
    
    def test_filtrar_candidatos_sim(self):
        """Testa a filtragem com resposta 'sim'"""
        inicial = len(self.akinator.candidatos_possiveis)
        self.akinator.filtrar_candidatos('vivo', 'sim')
        final = len(self.akinator.candidatos_possiveis)
        self.assertLess(final, inicial)
        print(f"✅ Filtragem: {inicial} → {final} candidatos")
    
    def test_filtrar_candidatos_nao(self):
        """Testa a filtragem com resposta 'não'"""
        akinator2 = Akinator(self.dataset_path)
        inicial = len(akinator2.candidatos_possiveis)
        akinator2.filtrar_candidatos('vivo', 'não')
        final = len(akinator2.candidatos_possiveis)
        self.assertLess(final, inicial)
        print(f"✅ Filtragem negativa: {inicial} → {final} candidatos")
    
    def test_fazer_palpite_unico_candidato(self):
        """Testa o palpite quando há apenas um candidato"""
        # Filtrar até sobrar apenas um
        self.akinator.candidatos_possiveis = self.akinator.df.head(1)
        palpite = self.akinator.fazer_palpite()
        self.assertIsNotNone(palpite)
        self.assertIn(palpite, self.akinator.df['nome'].values)
        print(f"✅ Palpite com 1 candidato: {palpite}")
    
    def test_perguntas_texto(self):
        """Testa se as perguntas têm texto formatado"""
        pergunta = self.akinator.formatar_pergunta('vivo')
        self.assertIsInstance(pergunta, str)
        self.assertGreater(len(pergunta), 0)
        print(f"✅ Pergunta formatada: '{pergunta}'")
    
    def test_diversidade_dataset(self):
        """Testa a diversidade do dataset"""
        profissoes = self.akinator.df['profissao'].nunique()
        areas = self.akinator.df['area_atuacao'].nunique()
        nacionalidades = self.akinator.df['nacionalidade'].nunique()
        
        self.assertGreater(profissoes, 3)
        self.assertGreater(areas, 3)
        self.assertGreater(nacionalidades, 5)
        
        print(f"✅ Diversidade: {profissoes} profissões, "
              f"{areas} áreas, {nacionalidades} nacionalidades")


class TestGanhoInformacao(unittest.TestCase):
    """Testes específicos para ganho de informação"""
    
    def setUp(self):
        """Configuração executada antes de cada teste"""
        dataset_path = os.path.join(
            os.path.dirname(__file__), 
            '..', 
            'data', 
            'celebridades_dataset.csv'
        )
        self.akinator = Akinator(dataset_path)
    
    def test_atributo_50_50_melhor(self):
        """Testa se atributos 50/50 têm melhor ganho"""
        # Criar atributo artificial 50/50
        df_test = self.akinator.df.copy()
        meio = len(df_test) // 2
        df_test['teste_50_50'] = ['sim'] * meio + ['nao'] * (len(df_test) - meio)
        
        # Calcular ganho
        self.akinator.candidatos_possiveis = df_test
        ganho_50_50 = self.akinator.calcular_ganho_informacao('teste_50_50')
        
        self.assertLess(ganho_50_50, 0.1)
        print(f"✅ Ganho 50/50: {ganho_50_50:.3f} (próximo de 0)")
    
    def test_atributo_desequilibrado_pior(self):
        """Testa se atributos desequilibrados têm pior ganho"""
        # Atributo muito desequilibrado
        df_test = self.akinator.df.copy()
        df_test['teste_90_10'] = ['sim'] * int(len(df_test) * 0.9) + \
                                 ['nao'] * int(len(df_test) * 0.1)
        
        self.akinator.candidatos_possiveis = df_test
        ganho_90_10 = self.akinator.calcular_ganho_informacao('teste_90_10')
        
        self.assertGreater(ganho_90_10, 0.3)
        print(f"✅ Ganho 90/10: {ganho_90_10:.3f} (longe de 0)")


def suite():
    """Cria suite de testes"""
    test_suite = unittest.TestSuite()
    test_suite.addTest(unittest.makeSuite(TestAkinator))
    test_suite.addTest(unittest.makeSuite(TestGanhoInformacao))
    return test_suite


if __name__ == '__main__':
    print("=" * 80)
    print("🧪 EXECUTANDO TESTES DO AKINATOR")
    print("=" * 80)
    print()
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite())
    
    print()
    print("=" * 80)
    print("📊 RESULTADOS DOS TESTES")
    print("=" * 80)
    print(f"✅ Testes executados: {result.testsRun}")
    print(f"✅ Sucessos: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"❌ Falhas: {len(result.failures)}")
    print(f"❌ Erros: {len(result.errors)}")
    print("=" * 80)
    
    # Exit code
    sys.exit(0 if result.wasSuccessful() else 1)
