#!/bin/bash

echo "🔧 Configurando sistema de perfis de usuários..."
echo ""

cd /workspaces/BFD_APP_PONTO_CERTO

echo "1️⃣ Executando migrações..."
python manage.py migrate

echo ""
echo "2️⃣ Criando perfis (roles) padrão..."
python manage.py create_roles

echo ""
echo "3️⃣ Resetando usuário admin..."
python manage.py reset_admin_password

echo ""
echo "✅ Sistema de perfis configurado com sucesso!"
echo ""
echo "📋 Usuários criados:"
echo "  • Admin: admin / 123456 (Acesso total - Dashboard Administrativo)"
echo ""
echo "🎯 Próximos passos:"
echo "  1. Reinicie o servidor: docker-compose restart web"
echo "  2. Acesse http://localhost:8000/login/"
echo "  3. Faça login com admin / 123456"
echo "  4. Crie novos usuários através de: Ajustes → Criar Usuário"
echo "  5. Atribua perfis (Operador, Gerente, etc.) aos usuários"
