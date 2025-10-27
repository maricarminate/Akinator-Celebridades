
#!/bin/bash

# Script de inicialização rápida para o Akinator de Celebridades

echo "=========================================="
echo "🎮 AKINATOR DE CELEBRIDADES - QUICK START"
echo "=========================================="
echo ""

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Por favor, instale o Python 3.8 ou superior."
    exit 1
fi

echo "✅ Python encontrado: $(python3 --version)"
echo ""

# Criar ambiente virtual se não existir
if [ ! -d "venv" ]; then
    echo "📦 Criando ambiente virtual..."
    python3 -m venv venv
    echo "✅ Ambiente virtual criado!"
else
    echo "✅ Ambiente virtual já existe"
fi

echo ""

# Ativar ambiente virtual
echo "🔧 Ativando ambiente virtual..."
source venv/bin/activate

echo ""

# Instalar dependências
echo "📥 Instalando dependências..."
pip install -q -r requirements.txt
echo "✅ Dependências instaladas!"

echo ""
echo "=========================================="
echo "🎉 CONFIGURAÇÃO CONCLUÍDA!"
echo "=========================================="
echo ""
echo "Você pode agora:"
echo ""
echo "1️⃣  Jogar o Akinator:"
echo "   cd src && python akinator.py"
echo ""
echo "2️⃣  Ver demonstração:"
echo "   cd examples && python demo_akinator.py"
echo ""
echo "3️⃣  Gerar análises:"
echo "   cd src && python analise_dataset.py"
echo ""
echo "4️⃣  Executar testes:"
echo "   cd tests && python test_akinator.py"
echo ""
echo "=========================================="
echo "Divirta-se! 🎮"
echo "=========================================="
