# خريطة المشروع — اقرأ الكود منين

الملف ده خريطة بس: كل فولدر وملف وإيه شغلته، وبعده ترتيب تقرا بيه. مش شرح لكل
سطر — الشرح جوّه الكود نفسه، في كومنتات قصيرة فوق أي حاجة مش واضحة من اسمها.

## الشكل العام

```
asly/
├── manage.py                        أوامر Django: runserver, migrate, seed, test
├── requirements.txt                 المكتبات المطلوبة
├── .env.example                     نموذج الإعدادات (انسخه لـ .env وعدّل القيم)
├── pyproject.toml                   إعدادات black و isort (تنسيق الكود بس)
├── STRUCTURE.md                     الملف ده
│
├── config/                          إعدادات المشروع
│   ├── settings/
│   │   ├── __init__.py              بيجمع الأربع ملفات اللي تحته
│   │   ├── env.py                   قراءة القيم من البيئة ومن ملف .env
│   │   ├── base.py                  تطبيقات Django والميدلوير والقوالب والملفات الثابتة
│   │   ├── database.py              بوستجريس: DATABASE_URL أو POSTGRES_*
│   │   └── storefront.py            أرقام المتجر: الاسم والموبايل والشحن ورقم الأوردر
│   ├── urls.py                      الروابط الكبيرة: الأدمن، /media/، /healthz/
│   └── wsgi.py · asgi.py            نقطة تشغيل السيرفر
│
├── store/                           كل حاجة تخص المتجر
│   ├── models/                      جداول قاعدة البيانات
│   │   ├── catalog.py               Category و Product (الأقسام والقطع)
│   │   └── orders.py                Order و OrderItem (الأوردر وسطوره)
│   ├── views/                       صفحات الموقع، كل صفحة في ملف
│   │   ├── home.py                  الرئيسية: الهيرو والبنرات ومجموعتنا
│   │   ├── catalog.py               صفحة المجموعة بالفلاتر والترتيب + صفحة المنتج
│   │   ├── cart.py                  السلة: عرض، إضافة، تعديل كمية، حذف
│   │   ├── checkout.py              إتمام الأوردر + صفحة «الأوردر اتسجل»
│   │   ├── tracking.py              تتبّع الأوردر برقم الأوردر والموبايل
│   │   ├── pages.py                 صفحة «عن المتجر»
│   │   └── system.py                صور المنتجات المرفوعة + /healthz/
│   ├── urls.py                      روابط المتجر بالأسماء اللي القوالب بتناديها
│   ├── filters.py                   فلاتر صفحة المجموعة: قسم، منشأ، سعر، متاح، بحث
│   ├── cart.py                      السلة نفسها (بتتخزن في السيشن، من غير حساب)
│   ├── pricing.py                   حساب الشحن والإجمالي في مكان واحد
│   ├── forms.py                     فورم الأوردر وفورم التتبّع
│   ├── content.py                   نصوص الرئيسية: شرائح الهيرو وبنرات الأقسام
│   ├── context_processors.py        بيانات كل الصفحات: اسم المتجر وعدّاد السلة
│   ├── admin.py                     شاشات صاحب المتجر
│   ├── seed_data/                   الكتالوج الابتدائي: ٦٧ قطعة
│   │   ├── categories.py            الأقسام والمنشأ والمقاسات
│   │   ├── fields.py                ترتيب الأعمدة في كل صف منتج
│   │   ├── clothing.py · denim.py · sneakers.py · watches.py · accessories.py
│   │   └── __init__.py              بيجمع الملفات دي في PRODUCTS
│   ├── management/commands/seed.py  أمر python manage.py seed
│   ├── migrations/                  تاريخ تغييرات الجداول (Django بيكتبه لوحده)
│   ├── templates/store/             صفحات HTML
│   │   ├── base.html                الهيكل المشترك: الهيدر والفوتر
│   │   ├── home.html · shop.html · product.html · cart.html
│   │   ├── checkout.html · order_success.html · track.html · about.html
│   │   └── partials/                قطع صغيرة بتتكرر: كارت المنتج، الفلاتر، الهيدر، الفوتر…
│   ├── static/store/                CSS و JS والخطوط والصور
│   │   ├── css/site.css             كل التنسيق
│   │   ├── js/site.js               اللغة والهيرو والفلاتر
│   │   └── img/                     الصور، و img/products/ فيها صورة لكل قطعة
│   └── tests/                       الاختبارات
│       ├── helpers.py               دالة صغيرة بتعمل منتج للتجربة
│       ├── test_pricing.py · test_cart.py · test_checkout.py
│       └── test_tracking.py · test_shop.py · test_pages.py
│
└── media/                           صور المنتجات بعد ما seed ينسخها (مش على git)
```

## ترتيب القراءة

1. **`config/settings/`** — الأول، عشان تعرف المشروع متظبط إزاي: `env.py` وبعده
   `base.py` وبعده `database.py` و`storefront.py`.
2. **`config/urls.py`** و**`store/urls.py`** — كل رابط بيوصل لأنهي دالة.
3. **`store/models/`** — الجداول: قسم، منتج، أوردر، سطر أوردر.
4. **`store/views/`** — كل صفحة: بتاخد إيه من الريكوست وبتبعت إيه للقالب.
5. **`store/forms.py`** و**`store/filters.py`** — الفورمات وفلاتر المجموعة.
6. **`store/templates/store/`** — ابدأ بـ `base.html`، وبعده `home.html` و`shop.html`.
7. **`store/static/store/`** — `css/site.css` و`js/site.js`.
8. **`store/tests/`** — إزاي كل حاجة المفروض تشتغل، وفيه أمر `python manage.py test`.
9. **`store/seed_data/`** — بيانات الكتالوج. مش لازم تقراها كلها، بس اعرف شكلها من
   `fields.py`.

## حاجات تخلي بالك منها

- **اللغة:** كل نص في القوالب ليه `data-en` و`data-ar`، و`site.js` بيبدّل بينهم.
  أي نص جديد لازم يكون معاه الاتنين.
- **الصور:** كل صورة ملف جوّه `store/static/store/img/`، مفيش أي رابط صورة من
  النت، فالمتجر شغال أوفلاين.
- **الفلوس:** كل حسابات الشحن والإجمالي في `store/pricing.py` بس.
- **الأوردر:** `store/views/checkout.py` بيكتب الأوردر وسطوره في ترانزاكشن واحد،
  وبعدها بيديله رقم زي `ASLY-1001`.
