"""Разделы сайта ChainScout (5 языков): названия карточек, заголовки страниц, тексты раздела «Заработок и DeFi».

SECTIONS: порядок разделов на главной и в меню. Адрес страницы: /<язык>/<ключ>/.
Какой гид к какому разделу относится, задано в guides.py (SECTION_GUIDES).
"""

SECTIONS = ("safety", "check", "tools", "exchanges", "earn", "guides")

SEC = {
    "en": {
        "explore": "Explore ChainScout",
        "start_cta": "Start here: token check checklist",
        "open": "Open",
        "n_guides": "{n} guides",
        "n_tools": "{n} tools",
        "nav_home": "Home",
        "safety": ["Safety", "Spot scams, protect your wallet, check a token step by step.", "Stay safe first", "Scams cost more than bad prices. Start with the checklist, then read the guides."],
        "tools": ["Tools", "AI and data tools for research, with short how-to steps.", "Tools for research", "Pick a question and see the tools that answer it."],
        "exchanges": ["Exchanges & money", "Popular exchanges by region, buying and sending money safely.", "Exchanges and moving money", "Check licences and rules in your country. Nothing here is a recommendation."],
        "earn": ["Earn & DeFi", "Airdrops, token sales and liquidity pools: how they work and what they risk.", "Earn & DeFi: how it works", "Ways to start with a small or zero budget, and what can go wrong. This is not a promise of income."],
        "guides": ["All guides", "The full library of short guides in five languages.", "All guides", "Short guides in plain language."],
        "earn_not_title": "What this section is not",
        "earn_not": [
            "Not free money. You pay network fees and spend time, and pools need money you can lose.",
            "Not a promise of income. Many projects give nothing, and rewards can be small or lose value.",
            "Not advice to join any project. We explain how things work and do not recommend specific airdrops, sales or pools.",
        ],
        "earn_warn": "Fake airdrops and fake pools are among the most common ways people lose money. Read the checklist before you join anything.",
        "earn_cta": "Before you join: checklist",
    },
    "fr": {
        "explore": "Explorer ChainScout",
        "start_cta": "Commencez ici : checklist de vérification d'un token",
        "open": "Ouvrir",
        "n_guides": "{n} guides",
        "n_tools": "{n} outils",
        "nav_home": "Accueil",
        "safety": ["Sécurité", "Repérez les arnaques, protégez votre portefeuille, vérifiez un token pas à pas.", "La sécurité d'abord", "Les arnaques coûtent plus cher que de mauvais prix. Commencez par la checklist, puis lisez les guides."],
        "tools": ["Outils", "Des outils d'IA et de données pour la recherche, avec de courtes instructions.", "Outils de recherche", "Choisissez une question et voyez les outils qui y répondent."],
        "exchanges": ["Plateformes et argent", "Plateformes populaires par région, acheter et envoyer de l'argent en sécurité.", "Plateformes et transferts d'argent", "Vérifiez les licences et les règles de votre pays. Rien ici n'est une recommandation."],
        "earn": ["Gains et DeFi", "Airdrops, ventes de tokens et pools de liquidité : comment ça marche et quels risques.", "Gains et DeFi : comment ça marche", "Des façons de commencer avec un petit budget ou sans budget, et ce qui peut mal tourner. Ce n'est pas une promesse de revenu."],
        "guides": ["Tous les guides", "La bibliothèque complète de guides courts en cinq langues.", "Tous les guides", "Des guides courts en langage simple."],
        "earn_not_title": "Ce que cette section n'est pas",
        "earn_not": [
            "Pas de l'argent gratuit. Vous payez des frais de réseau et passez du temps, et les pools demandent de l'argent que vous pouvez perdre.",
            "Pas une promesse de revenu. Beaucoup de projets ne donnent rien, et les récompenses peuvent être petites ou perdre de la valeur.",
            "Pas un conseil de rejoindre un projet. Nous expliquons le fonctionnement et ne recommandons ni airdrops, ni ventes, ni pools précis.",
        ],
        "earn_warn": "Les faux airdrops et les faux pools comptent parmi les façons les plus courantes de perdre de l'argent. Lisez la checklist avant de participer.",
        "earn_cta": "Avant de participer : checklist",
    },
    "id": {
        "explore": "Jelajahi ChainScout",
        "start_cta": "Mulai di sini: checklist cek token",
        "open": "Buka",
        "n_guides": "{n} panduan",
        "n_tools": "{n} alat",
        "nav_home": "Beranda",
        "safety": ["Keamanan", "Kenali penipuan, lindungi dompet, periksa token langkah demi langkah.", "Utamakan keamanan", "Penipuan lebih mahal daripada harga yang buruk. Mulai dari checklist, lalu baca panduannya."],
        "tools": ["Alat", "Alat AI dan data untuk riset, dengan petunjuk singkat.", "Alat untuk riset", "Pilih pertanyaan dan lihat alat yang menjawabnya."],
        "exchanges": ["Bursa & uang", "Bursa populer per wilayah, membeli dan mengirim uang dengan aman.", "Bursa dan memindahkan uang", "Periksa izin dan aturan di negara Anda. Tidak ada di sini yang merupakan rekomendasi."],
        "earn": ["Cuan & DeFi", "Airdrop, penjualan token, dan pool likuiditas: cara kerja dan risikonya.", "Cuan & DeFi: cara kerjanya", "Cara memulai dengan modal kecil atau nol, dan apa yang bisa salah. Ini bukan janji penghasilan."],
        "guides": ["Semua panduan", "Pustaka lengkap panduan singkat dalam lima bahasa.", "Semua panduan", "Panduan singkat dengan bahasa sederhana."],
        "earn_not_title": "Yang bukan bagian dari bagian ini",
        "earn_not": [
            "Bukan uang gratis. Anda membayar biaya jaringan dan menghabiskan waktu, dan pool butuh uang yang bisa Anda rugikan.",
            "Bukan janji penghasilan. Banyak proyek tidak memberi apa pun, dan hadiah bisa kecil atau kehilangan nilai.",
            "Bukan saran untuk ikut proyek apa pun. Kami menjelaskan cara kerjanya dan tidak merekomendasikan airdrop, penjualan, atau pool tertentu.",
        ],
        "earn_warn": "Airdrop palsu dan pool palsu adalah cara paling umum orang kehilangan uang. Baca checklist sebelum ikut apa pun.",
        "earn_cta": "Sebelum ikut: checklist",
    },
    "vi": {
        "explore": "Khám phá ChainScout",
        "start_cta": "Bắt đầu từ đây: checklist kiểm tra token",
        "open": "Mở",
        "n_guides": "{n} hướng dẫn",
        "n_tools": "{n} công cụ",
        "nav_home": "Trang chủ",
        "safety": ["An toàn", "Nhận biết lừa đảo, bảo vệ ví, kiểm tra token từng bước.", "An toàn trước hết", "Lừa đảo tốn kém hơn giá xấu. Hãy bắt đầu bằng checklist, rồi đọc các hướng dẫn."],
        "tools": ["Công cụ", "Công cụ AI và dữ liệu để nghiên cứu, kèm hướng dẫn ngắn.", "Công cụ nghiên cứu", "Chọn một câu hỏi và xem công cụ trả lời nó."],
        "exchanges": ["Sàn và tiền", "Các sàn phổ biến theo khu vực, mua và gửi tiền an toàn.", "Sàn giao dịch và chuyển tiền", "Hãy kiểm tra giấy phép và quy định ở nước bạn. Không có gì ở đây là lời khuyên."],
        "earn": ["Kiếm tiền & DeFi", "Airdrop, bán token và pool thanh khoản: cách hoạt động và rủi ro.", "Kiếm tiền & DeFi: cách hoạt động", "Cách bắt đầu với ngân sách nhỏ hoặc bằng không, và điều có thể sai. Đây không phải lời hứa về thu nhập."],
        "guides": ["Tất cả hướng dẫn", "Thư viện đầy đủ các hướng dẫn ngắn bằng năm ngôn ngữ.", "Tất cả hướng dẫn", "Hướng dẫn ngắn bằng ngôn ngữ đơn giản."],
        "earn_not_title": "Mục này không phải là gì",
        "earn_not": [
            "Không phải tiền miễn phí. Bạn trả phí mạng và tốn thời gian, còn pool cần số tiền bạn có thể mất.",
            "Không phải lời hứa thu nhập. Nhiều dự án chẳng cho gì, và phần thưởng có thể nhỏ hoặc mất giá.",
            "Không phải lời khuyên tham gia dự án nào. Chúng tôi giải thích cách hoạt động và không khuyến nghị airdrop, đợt bán hay pool cụ thể.",
        ],
        "earn_warn": "Airdrop giả và pool giả là những cách phổ biến nhất khiến người ta mất tiền. Hãy đọc checklist trước khi tham gia bất cứ thứ gì.",
        "earn_cta": "Trước khi tham gia: checklist",
    },
    "sw": {
        "explore": "Gundua ChainScout",
        "start_cta": "Anzia hapa: orodha ya kukagua tokeni",
        "open": "Fungua",
        "n_guides": "miongozo {n}",
        "n_tools": "zana {n}",
        "nav_home": "Mwanzo",
        "safety": ["Usalama", "Tambua ulaghai, linda pochi, kagua tokeni hatua kwa hatua.", "Usalama kwanza", "Ulaghai unagharimu zaidi ya bei mbaya. Anza na orodha ya kukagua, kisha soma miongozo."],
        "tools": ["Zana", "Zana za AI na data za utafiti, zenye maelekezo mafupi.", "Zana za utafiti", "Chagua swali uone zana zinazolijibu."],
        "exchanges": ["Mabadilishano na pesa", "Mabadilishano maarufu kwa eneo, kununua na kutuma pesa kwa usalama.", "Mabadilishano na kuhamisha pesa", "Angalia leseni na kanuni za nchi yako. Hakuna kilicho hapa ni pendekezo."],
        "earn": ["Mapato na DeFi", "Airdrop, mauzo ya tokeni na pool za ukwasi: jinsi zinavyofanya kazi na hatari zake.", "Mapato na DeFi: inavyofanya kazi", "Njia za kuanza kwa bajeti ndogo au sifuri, na kinachoweza kukosea. Hii si ahadi ya mapato."],
        "guides": ["Miongozo yote", "Maktaba kamili ya miongozo mifupi kwa lugha tano.", "Miongozo yote", "Miongozo mifupi kwa lugha rahisi."],
        "earn_not_title": "Sehemu hii si nini",
        "earn_not": [
            "Si pesa za bure. Unalipa ada za mtandao na kutumia muda, na pool zinahitaji pesa unazoweza kupoteza.",
            "Si ahadi ya mapato. Miradi mingi haitoi chochote, na zawadi zinaweza kuwa ndogo au kupoteza thamani.",
            "Si ushauri wa kujiunga na mradi wowote. Tunaeleza jinsi mambo yanavyofanya kazi na hatupendekezi airdrop, mauzo au pool mahususi.",
        ],
        "earn_warn": "Airdrop bandia na pool bandia ni miongoni mwa njia za kawaida watu wanazopoteza pesa. Soma orodha ya kukagua kabla ya kujiunga na chochote.",
        "earn_cta": "Kabla ya kujiunga: orodha ya kukagua",
    },
    "simple": {
        "explore": "Explore ChainScout",
        "start_cta": "Start here: token check list",
        "open": "Open",
        "n_guides": "{n} guides",
        "n_tools": "{n} tools",
        "nav_home": "Home",
        "safety": ["Safety", "Spot scams, keep your wallet safe, and check a token step by step.", "Stay safe first", "Scams cost more than bad prices. Start with the checklist. Then read the guides."],
        "tools": ["Tools", "AI and data tools for research, with short how-to steps.", "Tools for research", "Pick a question. See the tools that answer it."],
        "exchanges": ["Exchanges & money", "Popular exchanges by region. Buy and send money safely.", "Exchanges and moving money", "Check the licences and rules in your country. Nothing here is a recommendation."],
        "earn": ["Earn & DeFi", "Airdrops, token sales and pools: how they work and what risks they have.", "Earn & DeFi: how it works", "Ways to start with a small budget or none, and what can go wrong. This is not a promise of income."],
        "guides": ["All guides", "All our short guides, in five languages and in Simple English.", "All guides", "Short guides in plain words."],
        "earn_not_title": "What this section is not",
        "earn_not": [
            "Not free money. You pay network fees and spend time. Pools need money that you can lose.",
            "Not a promise of income. Many projects give nothing. Rewards can be small or lose value.",
            "Not advice to join any project. We explain how things work. We do not recommend any airdrop, sale or pool.",
        ],
        "earn_warn": "Fake airdrops and fake pools are a common way people lose money. Read the checklist before you join anything.",
        "earn_cta": "Before you join: checklist",
    },
}


# Раздел «Проверка токена»: тексты лежат в checker.py рядом со скриптом страницы.
from checker import CHECK_SEC  # noqa: E402

from i18n_extend import extend as _extend  # noqa: E402

_extend(SEC)

for _lang, (_sec, _count) in CHECK_SEC.items():
    SEC[_lang]["check"] = _sec
    SEC[_lang]["check_count"] = _count
