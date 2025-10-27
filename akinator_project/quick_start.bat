@echo off
REM Script de inicialização rápida para Windows

echo ==========================================
echo 🎮 AKINATOR DE CELEBRIDADES - QUICK START
echo ==========================================
echo.

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python não encontrado. Por favor, instale o Python 3.8 ou superior.
    pause
    exit /b 1
)

echo ✅ Python encontrado
python --version
echo.

REM Criar ambiente virtual se não existir
if not exist "venv" (
    echo 📦 Criando ambiente virtual...
    python -m venv venv
    echo ✅ Ambiente virtual criado!
) else (
    echo ✅ Ambiente virtual já existe
)

echo.

REM Ativar ambiente virtual
echo 🔧 Ativando ambiente virtual...
call venv\Scripts\activate.bat

echo.

REM Instalar dependências
echo 📥 Instalando dependências...
pip install -q -r requirements.txt
echo ✅ Dependências instaladas!

echo.
echo ==========================================
echo 🎉 CONFIGURAÇÃO CONCLUÍDA!
echo ==========================================
echo.
echo Você pode agora:
echo.
echo 1️⃣  Jogar o Akinator:
echo    cd src ^&^& python akinator.py
echo.
echo 2️⃣  Ver demonstração:
echo    cd examples ^&^& python demo_akinator.py
echo.
echo 3️⃣  Gerar análises:
echo    cd src ^&^& python analise_dataset.py
echo.
echo 4️⃣  Executar testes:
echo    cd tests ^&^& python test_akinator.py
echo.
echo ==========================================
echo Divirta-se! 🎮
echo ==========================================
echo.
pause
