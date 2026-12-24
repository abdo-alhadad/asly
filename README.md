# ASLY

Clothing, denim, sneakers, watches and accessories. A Django store with cash-on-delivery
orders and an admin for the owner.

Django 5 · PostgreSQL · Django templates · plain CSS and JavaScript.

Run it locally:

```
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # then put your DATABASE_URL in it
python manage.py migrate
python manage.py seed
python manage.py createsuperuser
python manage.py runserver
```

Store: http://127.0.0.1:8000/ · Admin: http://127.0.0.1:8000/admin/ · Tests: `python manage.py test`
