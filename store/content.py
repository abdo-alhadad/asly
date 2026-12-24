"""Copy that belongs to the pages rather than to the database.

The hero slider, the category tiles and the reassurance strip under Our
Collection. Every line has an English and an Arabic version: the toggle in the
header swaps them through the data-en / data-ar attributes.
"""

HERO_SLIDES = [
    {
        "image": "store/img/hero1.jpg",
        "title_en": "Denim, Washed & Worn",
        "title_ar": "جينز بغسيل فاتح",
        "text_en": (
            "Light-wash and rigid indigo denim, cut straight and wide. "
            "The pair that carries the whole wardrobe, made to be worn every day."
        ),
        "text_ar": "جينز واسع بغسيل فاتح مع توب تريكو مظبوط. الطقم اللي يمشي مع كل حاجة، ومعمول للبس اليومي.",
        "category": "",
    },
    {
        "image": "store/img/hero2.jpg",
        "title_en": "Coats & Layers",
        "title_ar": "بالطوات وطبقات",
        "text_en": (
            "Black wool overcoats, tailored blazers and heavy knits for the cold weeks in "
            "Damietta. Cut clean, built to last more than one winter."
        ),
        "text_ar": "بالطوات صوف سودا وبليزرات مقاسة وتريكو تقيل لأسابيع البرد في دمياط. قصة نضيفة وتعيش أكتر من شتا.",
        "category": "clothing",
    },
    {
        "image": "store/img/hero3.jpg",
        "title_en": "Sneakers, Every Day",
        "title_ar": "سنيكرز كل يوم",
        "text_en": (
            "Navy suede low tops and grey knit runners on a white sole, built for a full day "
            "on your feet. Simple, sharp, every day."
        ),
        "text_ar": "سنيكرز شمواه كحلي وتريكو رمادي على نعل أبيض. بسيط ونضيف كل يوم.",
        "category": "sneakers",
    },
]

# The photo on each category tile on the home page. The key is the category slug.
CATEGORY_TILES = {
    "clothing": "store/img/hero2.jpg",
    "denim": "store/img/products/jeans-flat-light.jpg",
    "sneakers": "store/img/cat-shoes.jpg",
    "watches": "store/img/cat-watches.jpg",
    "accessories": "store/img/products/tote-black-brown.jpg",
}

# Used for a category added in the admin that has no tile photo yet.
CATEGORY_TILE_FALLBACK = "store/img/products/tote-black-brown.jpg"

# The four promises under Our Collection.
HOME_VALUES = [
    {
        "title_en": "Cash on delivery",
        "title_ar": "دفع عند الاستلام",
        "text_en": "Pay the courier when it arrives",
        "text_ar": "تدفع للمندوب لما يوصلك",
    },
    {
        "title_en": "Delivery across Egypt",
        "title_ar": "توصيل لكل مصر",
        "text_en": "{city} in 2–3 days",
        "text_ar": "{city} في ٢–٣ أيام",
    },
    {
        "title_en": "14-day returns",
        "title_ar": "استرجاع ١٤ يوم",
        "text_en": "Unworn, with the tag on",
        "text_ar": "بشرط ما اتلبستش والتاج موجود",
    },
    {
        "title_en": "Sizes XS – XXL",
        "title_ar": "مقاسات XS – XXL",
        "text_en": "Shoes 40 – 45",
        "text_ar": "أحذية ٤٠ – ٤٥",
    },
]
