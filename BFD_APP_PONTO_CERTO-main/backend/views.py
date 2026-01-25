from django.shortcuts import redirect
from django.http import HttpResponse
from django.views.decorators.http import require_http_methods


@require_http_methods(["GET"])
def home(request):
    """Página inicial que redireciona para o admin."""
    return redirect('admin:index')


@require_http_methods(["GET"])
def welcome(request):
    """Página de boas-vindas simples."""
    html = """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Ponto Certo - PDV</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #0ea5e9 0%, #0284c7 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            .container {
                text-align: center;
                background: white;
                padding: 60px 40px;
                border-radius: 10px;
                box-shadow: 0 10px 40px rgba(0,0,0,0.3);
                max-width: 500px;
            }
            h1 {
                color: #0ea5e9;
                margin-bottom: 20px;
                font-size: 2.5em;
            }
            p {
                color: #666;
                margin-bottom: 30px;
                font-size: 1.1em;
            }
            .button {
                display: inline-block;
                padding: 12px 40px;
                background: #0ea5e9;
                color: white;
                text-decoration: none;
                border-radius: 5px;
                margin: 10px;
                font-weight: bold;
                transition: background 0.3s;
            }
            .button:hover {
                background: #0284c7;
            }
            .button.secondary {
                background: #64748b;
            }
            .button.secondary:hover {
                background: #475569;
            }
            .info {
                margin-top: 40px;
                padding-top: 30px;
                border-top: 1px solid #e5e7eb;
                font-size: 0.9em;
                color: #888;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🏪 Ponto Certo</h1>
            <p>Sistema de Ponto de Venda</p>
            
            <p style="font-size: 0.95em; color: #999;">
                Bem-vindo ao Ponto Certo! Sistema moderno de PDV com Django.
            </p>
            
            <div style="margin: 30px 0;">
                <a href="/admin/" class="button">Acessar Admin</a>
                <a href="/admin/auth/user/" class="button secondary">Gerenciar Usuários</a>
            </div>
            
            <div class="info">
                <p>✅ Django Unfold ativado</p>
                <p>✅ Admin Interface melhorado</p>
                <p>✅ Banco de dados configurado</p>
            </div>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)
