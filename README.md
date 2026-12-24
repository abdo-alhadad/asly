# ASLY

A clothing store in Damietta: clothing, jeans and trousers, sneakers, watches and
accessories - Egyptian labels next to the imported ones. Django 5, PostgreSQL, Django templates, plain CSS and JavaScript.

- Storefront: home with a three-slide hero, five categories, "Our Collection"
- Collection page: category / origin / price / availability filters, sorting, 3-across grid
- Egyptian and imported: every piece carries its brand, and a badge on the card
  says مصري (Egyptian) or مستورد (imported) - filterable from the sidebar
- Product page: sizes, sale prices, related pieces
- Cart in the session, cash-on-delivery checkout, order tracking by order number + phone
- Admin at `/admin/`: catalogue, stock, photos and orders with their status
- Arabic mode: the toggle in the header flips the whole layout RTL with Arabic copy

Everything is in Egyptian pounds and the delivery rules live in settings, not in code.

---

## Photos ship with the repo

Every image is a local file committed in `store/static/store/img/` - the three
hero shots, the five category tiles, and one photo per product in
`store/static/store/img/products/`. Nothing is loaded from a remote URL, so the
store renders the same with no internet connection. `manage.py seed` copies each
photo into `media/products/`, and from there the admin can replace any of them
with an upload.

## Run it

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env            # then edit it (see below)
python manage.py migrate
python manage.py seed           # 5 categories, 67 products, photos copied into media/
python manage.py createsuperuser
python manage.py runserver
```

Store: http://127.0.0.1:8000/ · Admin: http://127.0.0.1:8000/admin/

## The database

**PostgreSQL, nothing else.** There is no SQLite fallback in this project.

Neon (free, no card): create a project, copy the connection string, put it in `.env`:

```
DATABASE_URL=postgresql://user:password@ep-xxxx.eu-central-1.aws.neon.tech/asly?sslmode=require
```

Any other PostgreSQL works the same way, either as `DATABASE_URL` or as the separate
`POSTGRES_*` values in `.env.example`. `.env` is git-ignored; `.env.example` is the
template and holds no real secrets.

## Going live

```bash
python manage.py collectstatic --noinput   # whitenoise serves them from STATIC_ROOT
python manage.py migrate
gunicorn config.wsgi:application           # any WSGI host
```

Set `DJANGO_DEBUG=0`, a real `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS` and
`DJANGO_CSRF_TRUSTED_ORIGINS` in the environment. Uploaded product photos are served
by the app itself (`/media/<path>` → `store.views.serve_media`), so no extra web-server
rule is needed; `MEDIA_ROOT` just has to be a folder that survives restarts.

## Orders

1. Customer adds pieces to the cart (session based, no account needed).
2. Checkout asks for name, mobile, city and address. Nothing is charged: it is cash on
   delivery, and the price rules are the ones in `store/pricing.py` (delivery is free
   over `STORE_FREE_SHIPPING_FROM`).
3. Placing the order writes an `Order` plus its `OrderItem` rows inside one transaction
   and gives it a number like `ASLY-1001`.
4. The owner sees it in `/admin/store/order/`, changes the status there
   (new → confirmed → shipped → delivered), and the customer sees the same status on
   `/track/` with the order number **and** the mobile number it was placed with.
   Wrong guesses are rate limited per session.

## Layout

```
config/                    settings (split by topic), urls, wsgi/asgi
store/
├── models/                Category · Product · Order · OrderItem
├── views/                 one file per part of the shop
├── filters.py             the collection page filters
├── cart.py                the session cart
├── pricing.py             subtotal, delivery, total
├── forms.py               checkout + tracking forms
├── content.py             the home page copy (hero, tiles, promises)
├── admin.py               the owner's screens
├── seed_data/             the starting catalogue, one file per category
├── management/commands/seed.py
├── templates/store/       pages, plus partials/ for the repeated pieces
├── static/store/          css, js, fonts, product photos
└── tests/                 one file per part of the shop
```

Code is formatted with black and isort; both settings are in `pyproject.toml`
(`black . && isort .`). For a file-by-file map, in Arabic, see
[STRUCTURE.md](STRUCTURE.md).

## Tests

```bash
python manage.py test
```

The suite covers the cart, the price rules, checkout writing an order, tracking with the
right and wrong phone number, and the shop filters. It needs a PostgreSQL database the
same as the app (`DATABASE_URL`), and creates a separate test database from it.

---

## بالعربي

متجر هدوم في دمياط: ملابس، جينز وبناطيل، سنيكرز، ساعات، وإكسسوارات. Django 5 وقاعدة
بيانات PostgreSQL، والواجهة HTML وCSS وJavaScript عاديين.

### التشغيل

```bash
python -m venv venv
venv\Scripts\activate          # على ويندوز
pip install -r requirements.txt
copy .env.example .env         # وبعدين عدّل القيم
python manage.py migrate
python manage.py seed
python manage.py createsuperuser
python manage.py runserver
```

المتجر على http://127.0.0.1:8000/ والأدمن على http://127.0.0.1:8000/admin/

### قاعدة البيانات

المشروع شغال على بوستجريس (PostgreSQL) بس، ومفيش سكوليت (SQLite) خالص في أي حاجة.
من Neon (مجاني ومش محتاج كارت) هات رابط الاتصال وحطه في ملف `.env`:

```
DATABASE_URL=postgresql://user:password@ep-xxxx.eu-central-1.aws.neon.tech/asly?sslmode=require
```

### إيه اللي في المتجر؟

- **الرئيسية:** هيرو بثلاث شرائح، خمس أقسام، وقسم «مجموعتنا» بمنتجات مختارة.
- **المجموعة:** فلترة بالقسم والسعر والمتاح، وترتيب بالسعر أو التقييم أو الأحدث.
- **المنتج:** مقاسات، سعر قديم مشطوب، ومنتجات من نفس القسم.
- **السلة والأوردر:** سلة في السيشن، دفع عند الاستلام، ورقم أوردر زي `ASLY-1001`.
- **التتبّع:** رقم الأوردر + رقم الموبايل اللي طلبت بيه، مع حد لمحاولات التخمين.
- **الأدمن:** المنتجات والصور والمخزون والأوردرات وحالتها.
- **العربي:** زر اللغة في الهيدر بيحوّل الصفحة كلها RTL بالنصوص العربية.

### تقرا الكود

شوف ملف [`STRUCTURE.md`](STRUCTURE.md): فيه شجرة المشروع، وكل فولدر وملف بيعمل إيه،
وترتيب تقرا بيه الكود من الأول.
