# SmartTech — loja demonstrativa de smartphones

Projeto didático feito com Python, Django, templates HTML e Bootstrap.

## 1. Criar e ativar o ambiente virtual (Windows PowerShell)

```powershell
python -m venv venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1
```

## 2. Instalar dependências

```powershell
pip install -r requirements.txt
```

## 3. Criar o banco de dados

```powershell
python manage.py makemigrations catalogo
python manage.py migrate
```

## 4. Criar usuário administrador

```powershell
python manage.py createsuperuser
```

## 5. Iniciar o site

```powershell
python manage.py runserver
```

Abra http://127.0.0.1:8000/ no navegador.
Painel administrativo: http://127.0.0.1:8000/admin/

## 6. Cadastrar smartphones

Entre no painel `/admin/` com o usuário criado e cadastre os produtos.
Você pode informar uma URL de imagem ou enviar uma imagem do computador.

## Estrutura

- `projetofinal/`: configurações e URLs principais do Django.
- `catalogo/`: aplicação, modelo Smartphone, views e URLs.
- `templates/catalogo/`: páginas HTML.
- `templates/admin/`: personalização da tela de login.
- `static/`: arquivos estáticos.
- `media/`: imagens enviadas pelo administrador (criada automaticamente).

## Hospedagem

Este projeto usa Django. A hospedagem compartilhada tradicional da Hostinger não executa aplicações Django; para hospedar na Hostinger, é necessário um VPS com Python e acesso SSH. O procedimento de produção depende do plano contratado. Não publique `SECRET_KEY`, senhas ou o banco de dados em repositórios públicos.

A loja é demonstrativa: não processa pagamentos nem cria pedidos reais.
