#!/usr/bin/env bash
# Exit on error
set -o errexit


# Modify this line as needed for your package manager (pip, poetry, etc.)
pip install -r requirements.txt

# Convert static asset files
python manage.py collectstatic --no-input

# Apply any outstanding database migrations
python manage.py migrate


# Adicione esta linha para atualizar as imagens no deploy
python manage.py update_product_images || true
python manage.py seed_pdv_products || true
python manage.py load_100_products || true
python manage.py create_roles || true
python manage.py create_test_users || true