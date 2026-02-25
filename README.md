# Projeto de guia comercial simples para estudo do framework Django, inclui:

- Generic Views
- Bootstrap 5
- Django Admin (Jazzmin)
- Slug + Paginação

## Funcionalidades

- Listagem pública com filtro por nome e categoria
- Paginação
- URLs amigáveis com slug
- Upload de logotipo
- CRUD restrito ao Admin

## Como rodar

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
