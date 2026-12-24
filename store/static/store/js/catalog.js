/* ABDO store — catalogue. Shared by the storefront and (later) the API. */
window.CATEGORIES = [
  { id: "clothing",    en: "Clothing",         ar: "ملابس" },
  { id: "denim",       en: "Jeans & Trousers", ar: "جينز وبناطيل" },
  { id: "sneakers",    en: "Sneakers",         ar: "سنيكرز" },
  { id: "watches",     en: "Watches",          ar: "ساعات" },
  { id: "accessories", en: "Accessories",      ar: "إكسسوارات" }
];

window.PRODUCTS = [
  {
    id: "wide-leg-jeans",
    name: "Wide-Leg Light Wash Jeans", nameAr: "بنطلون جينز واسع غسيل فاتح",
    cat: "denim", price: 1290, was: 1590,
    sizes: ["26", "28", "30", "32", "34"], stock: true,
    rating: 4.6, reviews: 24, badge: "bestseller",
    img: "assets/img/products/jeans-wide.jpg",
    desc: "High-rise, wide through the leg, cut from 13 oz Egyptian denim with a light stone wash.",
    descAr: "وسط عالي ورجل واسعة، من جينز مصري 13 أونصة بغسيل فاتح."
  },
  {
    id: "straight-indigo",
    name: "Straight-Leg Indigo Jeans", nameAr: "بنطلون جينز مستقيم إنديجو",
    cat: "denim", price: 1190, was: null,
    sizes: ["28", "30", "32", "34", "36"], stock: true,
    rating: 4.4, reviews: 18, badge: "new",
    img: "assets/img/products/jeans-indigo.jpg",
    desc: "Classic straight leg in deep indigo, five pockets, button fly.",
    descAr: "قصة مستقيمة كلاسيك بإنديجو غامق، خمس جيوب، سحاب أزرار."
  },
  {
    id: "cargo-black",
    name: "Utility Cargo Trousers", nameAr: "بنطلون كارجو أسود",
    cat: "denim", price: 1150, was: null,
    sizes: ["28", "30", "32", "34"], stock: true,
    rating: 4.3, reviews: 11, badge: null,
    img: "assets/img/products/cargo-black.jpg",
    desc: "Relaxed cargo in washed black cotton twill with side pockets and a drawcord hem.",
    descAr: "كارجو واسع من قطن تويل أسود مغسول بجيوب جانبية ورباط في القدم."
  },
  {
    id: "linen-cream",
    name: "Cream Linen Wide Trousers", nameAr: "بنطلون كتان واسع كريمي",
    cat: "denim", price: 1090, was: 1290,
    sizes: ["S", "M", "L", "XL"], stock: true,
    rating: 4.7, reviews: 31, badge: "sale",
    img: "assets/img/products/linen-cream.jpg",
    desc: "Breathable washed linen with a soft drape, elastic back and wide leg.",
    descAr: "كتان مغسول يدخل هوا، وقعة ناعمة، ظهر مطاطي ورجل واسعة."
  },
  {
    id: "white-tee",
    name: "Fitted Cotton T-Shirt", nameAr: "تيشيرت قطن مظبوط أبيض",
    cat: "clothing", price: 390, was: null,
    sizes: ["XS", "S", "M", "L", "XL"], stock: true,
    rating: 4.5, reviews: 42, badge: null,
    img: "assets/img/products/tee-white.jpg",
    desc: "Heavyweight combed cotton, fitted through the body, ribbed crew neck.",
    descAr: "قطن مُمشّط تقيل، مظبوط على الجسم، رقبة مضلعة."
  },
  {
    id: "navy-polo",
    name: "Navy Knit Polo", nameAr: "بولو تريكو كحلي",
    cat: "clothing", price: 690, was: null,
    sizes: ["S", "M", "L", "XL"], stock: true,
    rating: 4.6, reviews: 16, badge: null,
    img: "assets/img/products/polo-navy.jpg",
    desc: "Fine-gauge knit polo with a contrast collar and three-button placket.",
    descAr: "بولو تريكو ناعم برقبة بلون مختلف وفتحة تلات أزرار."
  },
  {
    id: "rugby-stripe",
    name: "Striped Rugby Top", nameAr: "توب رجبي مخطط",
    cat: "clothing", price: 750, was: null,
    sizes: ["S", "M", "L", "XL"], stock: true,
    rating: 4.4, reviews: 9, badge: "new",
    img: "assets/img/products/stripe-rugby.jpg",
    desc: "Wide navy and white stripes in heavy cotton jersey with a twill collar.",
    descAr: "خطوط كحلي وأبيض عريضة من جيرسي قطن تقيل برقبة تويل."
  },
  {
    id: "black-hoodie",
    name: "Oversized Cotton Hoodie", nameAr: "هودي قطن أوفرسايز",
    cat: "clothing", price: 890, was: null,
    sizes: ["S", "M", "L", "XL"], stock: true,
    rating: 4.8, reviews: 57, badge: null,
    img: "assets/img/products/hoodie-black.jpg",
    desc: "Brushed-back fleece, dropped shoulders, double-lined hood.",
    descAr: "فليس مفرش من الداخل، أكتاف منزلقة، كابوشة بطبقتين."
  },
  {
    id: "camel-coat",
    name: "Camel Wool Overcoat", nameAr: "بالطو صوف كاميل",
    cat: "clothing", price: 2450, was: null,
    sizes: ["S", "M", "L", "XL"], stock: true,
    rating: 4.9, reviews: 12, badge: "bestseller",
    img: "assets/img/products/coat-camel.jpg",
    desc: "Single-breasted wool blend, notch lapel, full satin lining.",
    descAr: "صوف مخلوط بزراير واحدة، ياقة نوتش، بطانة ساتان كاملة."
  },
  {
    id: "burgundy-knit",
    name: "Burgundy Fine-Knit Sweater", nameAr: "بلوفر تريكو نبيتي",
    cat: "clothing", price: 780, was: 950,
    sizes: ["S", "M", "L", "XL"], stock: true,
    rating: 4.5, reviews: 21, badge: "sale",
    img: "assets/img/products/knit-burgundy.jpg",
    desc: "Lightweight merino blend in a deep burgundy, ribbed cuffs and hem.",
    descAr: "ميرينو خفيف بلون نبيتي غامق، أساور وحاشية مضلعة."
  },
  {
    id: "satin-skirt",
    name: "Black Satin Midi Skirt", nameAr: "جيبة ساتان ميدي سوداء",
    cat: "clothing", price: 850, was: null,
    sizes: ["XS", "S", "M", "L"], stock: true,
    rating: 4.3, reviews: 14, badge: null,
    img: "assets/img/products/skirt-black.jpg",
    desc: "Bias-cut satin midi with a hidden zip and a soft liquid fall.",
    descAr: "ساتان ميدي مقصوص مايل بسحاب مخفي ووقعة ناعمة."
  },
  {
    id: "leather-jacket",
    name: "Black Leather Biker Jacket", nameAr: "جاكيت جلد بيكر أسود",
    cat: "clothing", price: 3200, was: null,
    sizes: ["S", "M", "L", "XL"], stock: true,
    rating: 4.9, reviews: 8, badge: null,
    img: "assets/img/products/jacket-leather.jpg",
    desc: "Supple sheep leather, asymmetric zip, belted waist, quilted shoulders.",
    descAr: "جلد غنم طري، سحاب مايل، حزام وسط، أكتاف مبطنة."
  },
  {
    id: "white-sneakers",
    name: "White Leather Sneakers", nameAr: "سنيكرز جلد أبيض",
    cat: "sneakers", price: 1650, was: null,
    sizes: ["40", "41", "42", "43", "44", "45"], stock: true,
    rating: 4.7, reviews: 38, badge: "bestseller",
    img: "assets/img/products/sneaker-white.jpg",
    desc: "Full-grain leather upper, leather lining, cupsole with a stitched edge.",
    descAr: "وش جلد طبيعي، بطانة جلد، نعل كوب بحرف مخيط."
  },
  {
    id: "black-sneakers",
    name: "Black Suede Sneakers", nameAr: "سنيكرز شامواه أسود",
    cat: "sneakers", price: 1590, was: null,
    sizes: ["40", "41", "42", "43", "44"], stock: true,
    rating: 4.5, reviews: 19, badge: null,
    img: "assets/img/products/sneaker-black.jpg",
    desc: "Suede upper on a gum sole, flat waxed laces.",
    descAr: "وش شامواه على نعل جَمي، رباط شمع مسطح."
  },
  {
    id: "steel-watch",
    name: "Steel Bracelet Watch", nameAr: "ساعة ستانلس ستيل",
    cat: "watches", price: 2890, was: null,
    sizes: ["40 mm", "42 mm"], stock: true,
    rating: 4.6, reviews: 13, badge: null,
    img: "assets/img/products/watch-steel.jpg",
    desc: "Automatic movement, 38-hour reserve, brushed steel bracelet, 50 m water resistance.",
    descAr: "حركة أوتوماتيك، احتياطي 38 ساعة، سوستة ستيل مصنفر، مقاومة ماء 50 متر."
  },
  {
    id: "leather-watch",
    name: "Tan Leather Strap Watch", nameAr: "ساعة بسوار جلد بني",
    cat: "watches", price: 1750, was: 2100,
    sizes: ["38 mm", "40 mm"], stock: true,
    rating: 4.4, reviews: 22, badge: "sale",
    img: "assets/img/products/watch-leather.jpg",
    desc: "Cream dial, slim case, Italian leather strap with a pin buckle.",
    descAr: "مينا كريمي، علبة رفيعة، سوار جلد إيطالي بإبزيم."
  },
  {
    id: "canvas-tote",
    name: "Canvas Tote Bag", nameAr: "شنطة قماش تووت",
    cat: "accessories", price: 450, was: null,
    sizes: ["One size"], stock: false,
    rating: 4.2, reviews: 27, badge: null,
    img: "assets/img/products/tote-canvas.jpg",
    desc: "18 oz cotton canvas with leather handles and an inside pocket.",
    descAr: "قماش قطن 18 أونصة بمساكات جلد وجيب من الداخل."
  }
];

window.STORE = {
  name: "ASLY",
  owner: "Abdo Al-Hadad",
  phone: "01019018111",
  phoneIntl: "+201019018111",
  city: "Damietta, Egypt",
  currency: "EGP",
  freeShippingFrom: 1500,
  shippingFee: 75
};
