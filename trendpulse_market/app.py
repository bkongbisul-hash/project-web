from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Banner iklan yang bergulir otomatis ke samping di bagian paling atas Home
BANNERS = [
    {
        "badge": "Trending #1 Indonesia",
        "title": "Pixel & Oversized Streetwear Drop",
        "subtitle": "Kaos boxy/oversized, aksesori retro & item viral pilihan Gen Z.",
        "image": "https://images.unsplash.com/photo-1523381210434-271e8be1f52b?auto=format&fit=crop&w=1200&q=80",
        "target": "#katalog",
    },
    {
        "badge": "Style & Accessories",
        "title": "Y2K Charm, Bag Charm & Tumbler Estetik",
        "subtitle": "Detail kecil yang bikin tampilan harian makin stand out.",
        "image": "https://images.unsplash.com/photo-1544816155-12df9643f363?auto=format&fit=crop&w=1200&q=80",
        "target": "#katalog",
    },
    {
        "badge": "Market Insights",
        "title": "Pantau Statistik Tren Global & Indonesia",
        "subtitle": "Cek kategori paling naik daun sebelum stok atau jualan.",
        "image": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1200&q=80",
        "target": "#statistik",
    },
]

# Katalog produk kekinian
PRODUCTS = [
    {
        "id": 1,
        "name": "Pixel Apple Boxy Tee",
        "category": "Fashion & Streetwear",
        "country": "Indonesia",
        "price": 95000,
        "trend_score": 96,
        "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=700&q=80",
        "desc": "Kaos potongan boxy fit bahan tebal dengan aksen pixel art minimalis.",
    },
    {
        "id": 2,
        "name": "Bedazzled Phone & Bag Charm",
        "category": "Aksesori Kekinian",
        "country": "Korea Selatan",
        "price": 45000,
        "trend_score": 92,
        "image": "https://images.unsplash.com/photo-1606760227091-3dd1c6312718?auto=format&fit=crop&w=700&q=80",
        "desc": "Gantungan charm & manik bergaya playful untuk tas, pouch, atau case HP.",
    },
    {
        "id": 3,
        "name": "Insulated Tumbler Matte 800ml",
        "category": "Lifestyle & Drinkware",
        "country": "Amerika Serikat",
        "price": 129000,
        "trend_score": 89,
        "image": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?auto=format&fit=crop&w=700&q=80",
        "desc": "Botol minum tahan suhu dengan warna pastel & netral untuk aktivitas harian.",
    },
    {
        "id": 4,
        "name": "Mini Clip Mic & Desk Light",
        "category": "Tech & Creator Gear",
        "country": "Jepang",
        "price": 165000,
        "trend_score": 87,
        "image": "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?auto=format&fit=crop&w=700&q=80",
        "desc": "Perlengkapan ringkas untuk bikin konten video & setup meja kerja.",
    },
    {
        "id": 5,
        "name": "Vintage Cargo Loose Pants",
        "category": "Fashion & Streetwear",
        "country": "Indonesia",
        "price": 159000,
        "trend_score": 94,
        "image": "https://images.unsplash.com/photo-1517438476312-10d79c077509?auto=format&fit=crop&w=700&q=80",
        "desc": "Celana kargo potongan longgar bergaya kasual-retro yang nyaman dipakai.",
    },
    {
        "id": 6,
        "name": "Daily Glow Lip & Skin Tint",
        "category": "Beauty & Care",
        "country": "Indonesia",
        "price": 68000,
        "trend_score": 95,
        "image": "https://images.unsplash.com/photo-1596462502278-27bfdc403348?auto=format&fit=crop&w=700&q=80",
        "desc": "Produk perawatan & riasan ringkas yang banyak dicari untuk tampilan natural.",
    },
]

# Data statistik tren produk di berbagai negara (khususnya Indonesia)
TREND_STATS = {
    "Indonesia": {
        "highlight": "Fashion kasual/oversized, beauty/skincare, dan aksesori kreatif mencatat minat tinggi di pasar digital Indonesia.",
        "categories": [
            {"label": "Fashion & Streetwear", "percent": 94},
            {"label": "Skincare & Beauty", "percent": 91},
            {"label": "Aksesori & Lifestyle", "percent": 84},
            {"label": "Creator & Tech Gear", "percent": 76},
        ],
        "top_items": [
            "Kaos Oversized & Boxy Fit",
            "Skincare & Lip Tint Harian",
            "Tumbler & Aksesori Tas",
        ],
    },
    "Korea Selatan": {
        "highlight": "Gaya playful, bag charm/keyring, dan item personalisasi sering menjadi rujukan tren anak muda.",
        "categories": [
            {"label": "Aksesori & Bag Charm", "percent": 93},
            {"label": "Beauty & Lip Care", "percent": 89},
            {"label": "Fashion & Streetwear", "percent": 85},
            {"label": "Creator & Tech Gear", "percent": 80},
        ],
        "top_items": [
            "Keyring & Charm Personalisasi",
            "Lip Gloss & Cushion Ringkas",
            "Outfit Layering Kasual",
        ],
    },
    "Jepang": {
        "highlight": "Produk fungsional ringkas, estetika retro/minimalis, dan perlengkapan harian berkualitas tinggi menonjol.",
        "categories": [
            {"label": "Creator & Tech Gear", "percent": 88},
            {"label": "Aksesori & Lifestyle", "percent": 86},
            {"label": "Fashion & Streetwear", "percent": 82},
            {"label": "Skincare & Beauty", "percent": 79},
        ],
        "top_items": [
            "Gadget Ringkas & Desk Setup",
            "Item Retro & Minimalis",
            "Produk Harian Fungsional",
        ],
    },
    "Amerika Serikat": {
        "highlight": "Comfort wear, drinkware/tumbler harian, dan produk kreatif berbasis konten video sangat aktif bergerak.",
        "categories": [
            {"label": "Aksesori & Lifestyle", "percent": 90},
            {"label": "Fashion & Streetwear", "percent": 87},
            {"label": "Creator & Tech Gear", "percent": 85},
            {"label": "Skincare & Beauty", "percent": 81},
        ],
        "top_items": [
            "Tumbler & Botol Minum Harian",
            "Comfort & Oversized Wear",
            "Perlengkapan Konten Kreator",
        ],
    },
}


@app.route("/")
def index():
    return render_template(
        "index.html",
        banners=BANNERS,
        products=PRODUCTS,
        trend_stats=TREND_STATS,
        countries=list(TREND_STATS.keys()),
    )


@app.route("/api/products")
def api_products():
    q = request.args.get("q", "").strip().lower()
    category = request.args.get("category", "Semua")

    filtered = []
    for item in PRODUCTS:
        cocok_kategori = (category == "Semua") or (item["category"] == category)
        cocok_teks = (
            not q
            or q in item["name"].lower()
            or q in item["desc"].lower()
            or q in item["category"].lower()
            or q in item["country"].lower()
        )
        if cocok_kategori and cocok_teks:
            filtered.append(item)

    return jsonify({"products": filtered})


if __name__ == "__main__":
    app.run(debug=True)