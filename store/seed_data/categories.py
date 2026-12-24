"""The five shelves, the two origins, and the size runs the pieces come in."""

CATEGORIES = [
    {"slug": "clothing", "name_en": "Clothing", "name_ar": "ملابس", "position": 1},
    {"slug": "denim", "name_en": "Jeans & Trousers", "name_ar": "جينز وبناطيل", "position": 2},
    {"slug": "sneakers", "name_en": "Sneakers", "name_ar": "سنيكرز", "position": 3},
    {"slug": "watches", "name_en": "Watches", "name_ar": "ساعات", "position": 4},
    {"slug": "accessories", "name_en": "Accessories", "name_ar": "إكسسوارات", "position": 5},
]

# The two origins a piece can have: made in Egypt, or brought in.
ORIGINS = [
    {"code": "eg", "name_en": "Egyptian", "name_ar": "مصري"},
    {"code": "imported", "name_en": "Imported", "name_ar": "مستورد"},
]

# Size runs, so a category file does not repeat the same string 20 times.
APPAREL = "S,M,L,XL"
DENIM_SIZES = "30,32,34,36,38"
SHOE_SIZES = "40,41,42,43,44"
ONE = "One Size"
