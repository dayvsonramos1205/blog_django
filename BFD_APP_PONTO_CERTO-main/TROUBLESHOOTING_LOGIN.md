# 🔧 Solução: Problemas de Login do Admin

## ❌ Problema: Não consigo logar com o usuário admin mesmo com a senha correta

Existem várias causas possíveis e soluções para este problema.

---

## ✅ Solução 1: Usar o Comando Management (RECOMENDADO)

### Passo 1: Parar o servidor
```bash
# Se o servidor está rodando, interrompa com Ctrl+C
```

### Passo 2: Executar o comando para resetar a senha
```bash
python manage.py reset_admin_password
```

### Saída esperada:
```
✅ Senha do usuário admin resetada com sucesso!
   Usuário: admin
   Senha: 123456
```

### Passo 3: Reiniciar o servidor
```bash
python manage.py runserver
```

### Passo 4: Fazer login
- **URL**: http://localhost:8000/login/
- **Usuário**: `admin`
- **Senha**: `123456`

---

## ✅ Solução 2: Usar o Shell do Django

### Passo 1: Abrir o shell do Django
```bash
python manage.py shell
```

### Passo 2: Executar os comandos
```python
from django.contrib.auth.models import User

# Obter o usuário admin
admin = User.objects.get(username='admin')

# Resetar a senha para 123456
admin.set_password('123456')

# Garantir que está ativo
admin.is_active = True

# Salvar as mudanças
admin.save()

# Confirmar
print(f"✅ Senha resetada para: 123456")
print(f"   Ativo: {admin.is_active}")
```

### Passo 3: Sair do shell
```python
exit()
```

---

## ✅ Solução 3: Se o usuário admin não existir

### No Shell do Django:
```python
from django.contrib.auth.models import User

# Criar novo superusuário
User.objects.create_superuser(
    username='admin',
    email='admin@pontocerto.com',
    password='123456'
)

print("✅ Novo usuário admin criado!")
```

---

## 🔍 Checklist de Diagnóstico

### 1. Verificar se o usuário existe
```python
from django.contrib.auth.models import User

# Listar todos os usuários
users = User.objects.all()
for user in users:
    print(f"- {user.username} (ativo: {user.is_active})")
```

### 2. Verificar se o usuário está ativo
```python
admin = User.objects.get(username='admin')
print(f"Ativo: {admin.is_active}")
print(f"Superusuário: {admin.is_superuser}")
print(f"Staff: {admin.is_staff}")
```

### 3. Testar a autenticação diretamente
```python
from django.contrib.auth import authenticate

user = authenticate(username='admin', password='123456')
if user is not None:
    print("✅ Autenticação bem-sucedida!")
else:
    print("❌ Falha na autenticação")
```

---

## 🚨 Problemas Comuns

### Problema: "Usuário admin não encontrado"
**Solução**: Criar novo admin com Solução 3

### Problema: Usuário admin está inativo (is_active=False)
**Solução**: Executar no shell:
```python
admin = User.objects.get(username='admin')
admin.is_active = True
admin.save()
```

### Problema: Não é superusuário (is_superuser=False)
**Solução**: Executar no shell:
```python
admin = User.objects.get(username='admin')
admin.is_superuser = True
admin.is_staff = True
admin.save()
```

### Problema: Cache do navegador
**Solução**: Limpar cookies do navegador
1. Pressione `F12` para abrir DevTools
2. Vá em `Application` > `Cookies`
3. Selecione localhost
4. Delete todos os cookies
5. Atualize a página

---

## ✨ Dicas

1. **Depois de resetar a senha**, sempre reinicie o servidor Django
2. **Limpe o cache** do navegador se tiver problema
3. **Use incógnito** para testar em uma sessão limpa
4. **Verifique** se não há erro de digitação na senha

---

## 📝 Resumo Rápido

```bash
# Para resetar admin em uma linha:
python manage.py shell -c "from django.contrib.auth.models import User; u = User.objects.get(username='admin'); u.set_password('123456'); u.is_active=True; u.save(); print('✅ Senha resetada para: 123456')"
```

---

**Se ainda tiver problema, verifique:**
- [ ] Servidor Django está rodando?
- [ ] Está acessando http://localhost:8000/login/?
- [ ] Está digitando `admin` e `123456`?
- [ ] Já executou o comando `reset_admin_password`?
- [ ] Limpou o cache do navegador?

**Se nenhuma solução funcionar**, contate o suporte!
