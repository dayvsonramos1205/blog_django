#!/bin/bash

# Script para setup inicial do Ponto Certo com admin interface melhorado

echo "🚀 Iniciando setup do Ponto Certo com Admin Interface Melhorado..."

# Ativar ambiente virtual
source .PONTO_CERTO/bin/activate

# Instalar dependências
echo "📦 Instalando dependências..."
pip install -r requirements.txt -q

# Executar migrações
echo "🗄️  Executando migrações..."
python manage.py migrate

# Coletar arquivos estáticos
echo "📁 Coletando arquivos estáticos..."
python manage.py collectstatic --noinput

# Criar superusuário padrão
echo "👤 Criando superusuário padrão..."
python manage.py shell << END
from django.contrib.auth.models import User

# Criar usuário se não existir
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@ponto-certo.local', 'admin123')
    print("✅ Superusuário 'admin' criado com sucesso!")
    print("   Usuário: admin")
    print("   Senha: admin123")
else:
    print("ℹ️  Superusuário 'admin' já existe.")
END

echo ""
echo "✅ Setup concluído com sucesso!"
echo ""
echo "📌 Próximos passos:"
echo "   1. Iniciar o servidor: python manage.py runserver"
echo "   2. Acessar admin: http://localhost:8000/admin/"
echo "   3. Usuário: admin | Senha: admin123"
