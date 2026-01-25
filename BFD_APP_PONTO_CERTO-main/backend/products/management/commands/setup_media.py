import os
import stat
from django.core.management.base import BaseCommand
from django.conf import settings

class Command(BaseCommand):
    help = 'Cria diretórios de mídia com as permissões corretas'

    def handle(self, *args, **options):
        media_root = settings.MEDIA_ROOT
        products_dir = os.path.join(media_root, 'products')
        
        try:
            # Criar o diretório products se não existir
            if not os.path.exists(products_dir):
                os.makedirs(products_dir, exist_ok=True)
                self.stdout.write(
                    self.style.SUCCESS(f'✅ Diretório criado: {products_dir}')
                )
            
            # Tentar mudar permissões do diretório media se existir
            if os.path.exists(media_root):
                try:
                    os.chmod(media_root, stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)
                    self.stdout.write(
                        self.style.SUCCESS(f'✅ Permissões ajustadas: {media_root}')
                    )
                except Exception as e:
                    self.stdout.write(
                        self.style.WARNING(f'⚠️  Não foi possível ajustar permissões de {media_root}: {e}')
                    )
            
            # Tentar mudar permissões do diretório products
            if os.path.exists(products_dir):
                try:
                    os.chmod(products_dir, stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)
                    self.stdout.write(
                        self.style.SUCCESS(f'✅ Permissões ajustadas: {products_dir}')
                    )
                except Exception as e:
                    self.stdout.write(
                        self.style.WARNING(f'⚠️  Não foi possível ajustar permissões de {products_dir}: {e}')
                    )
                    
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ Erro ao criar diretório: {e}')
            )

