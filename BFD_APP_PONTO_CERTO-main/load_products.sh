#!/bin/bash

echo "📦 Adicionando 100 produtos com fotos ao banco de dados..."
echo ""

cd /workspaces/BFD_APP_PONTO_CERTO

echo "1️⃣ Criando migração para o campo de imagem..."
python manage.py makemigrations

echo ""
echo "2️⃣ Aplicando migração..."
python manage.py migrate

echo ""
echo "3️⃣ Carregando 100 produtos com fotos..."
python manage.py load_100_products

echo ""
echo "✅ Tudo pronto! Os produtos foram adicionados ao banco de dados."
echo ""
echo "📝 Próximas ações:"
echo "  1. Reinicie o servidor: docker-compose restart web"
echo "  2. Acesse http://localhost:8000/login/"
echo "  3. Faça login e navegue para Produtos para ver os 100 produtos"
