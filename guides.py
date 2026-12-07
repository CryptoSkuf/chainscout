"""Гиды для сайта ChainScout: 3 статьи (ещё 4 в guides_more_a.py и guides_more_b.py) на 5 языках (en, fr, id, vi, sw).

Формат блока: ("h", "заголовок") | ("p", "абзац") | ("ul", [пункты]) | ("ol", [шаги]) | ("check", [пункты чек-листа]).
В тексте можно выделять начало пункта так: **жирный**.
Добавить гид: новый ключ в GUIDES, все 5 языков и список id инструментов из catalog.json.
Поле short: короткое название гида для кнопки в боте (до 40 символов, с эмодзи).
Этот файл читают и бот (bot.py), и сайт (site/build_site.py)
check_site.py проверит, что структура на всех языках совпадает с английской.
"""

GUIDE_UI = {
    "en": {
        "guides_title": "Guides",
        "back": "Back to the directory",
        "tools_title": "Tools mentioned in this guide",
        "disclaimer": "This guide is general information, not legal advice.",
        "full_guide": "Full guide:",
    },
    "fr": {
        "guides_title": "Guides",
        "back": "Retour à l'annuaire",
        "tools_title": "Outils cités dans ce guide",
        "disclaimer": "Ce guide donne des informations générales, pas un conseil juridique.",
        "full_guide": "Guide complet :",
    },
    "id": {
        "guides_title": "Panduan",
        "back": "Kembali ke direktori",
        "tools_title": "Alat yang disebut dalam panduan ini",
        "disclaimer": "Panduan ini berisi informasi umum, bukan nasihat hukum.",
        "full_guide": "Panduan lengkap:",
    },
    "vi": {
        "guides_title": "Hướng dẫn",
        "back": "Quay lại danh mục",
        "tools_title": "Công cụ được nhắc đến trong hướng dẫn này",
        "disclaimer": "Hướng dẫn này chỉ là thông tin chung, không phải lời khuyên pháp lý.",
        "full_guide": "Hướng dẫn đầy đủ:",
    },
    "sw": {
        "guides_title": "Miongozo",
        "back": "Rudi kwenye orodha",
        "tools_title": "Zana zilizotajwa kwenye mwongozo huu",
        "disclaimer": "Mwongozo huu ni taarifa za jumla, si ushauri wa kisheria.",
        "full_guide": "Mwongozo kamili:",
    },
    "simple": {
        "guides_title": "Guides",
        "back": "Back to the list",
        "tools_title": "Tools named in this guide",
        "disclaimer": "This guide gives general information. It is not legal advice.",
        "full_guide": "Full guide:",
    },
}

GUIDES = {
    # ====================================================================== 1. Проверка на скам
    "check-token-scams": {
        "tools": ["goplus", "coingecko"],
        "short": {"en": "🛡 Check a token for scams", "fr": "🛡 Vérifier un token (arnaques)", "id": "🛡 Cek token dari penipuan", "vi": "🛡 Kiểm tra token lừa đảo", "sw": "🛡 Kagua tokeni dhidi ya ulaghai", "simple": "🛡 Check if a token is a scam"},
        "lang": {
            "en": {
                "title": "How to check a token or link for scams before you touch it",
                "description": "Five checks against crypto scams: red flags, the official address, a contract scan, wallet approvals, and what to do if you were already tricked.",
                "intro": "Most crypto losses come from a handful of repeated tricks, not from clever hacking. A few minutes of checking before you click, connect or buy helps you avoid many of them.",
                "blocks": [
                    ("h", "Red flags that mean stop"),
                    ("ul", [
                        "Someone promises guaranteed or very high returns, or says “risk free”.",
                        "A stranger, a “support agent” or an “admin” messages you first, especially on Telegram, WhatsApp or X.",
                        "You are told to hurry: “last chance”, “only today”, “spots almost gone”.",
                        "Anyone asks for your seed phrase, private key or a screenshot of your wallet. Real services never do.",
                        "A token you never bought appears in your wallet and a site invites you to “claim” or sell it.",
                        "The link came from a chat message, a pop-up or an ad, not from the project's official website.",
                    ]),
                    ("h", "Five checks, in order"),
                    ("ol", [
                        "**Find the official address yourself.** Get the project's website from CoinGecko or from its verified social account, then type the address in your browser. Copying a link from a chat is how fake sites catch people.",
                        "**Read the link letter by letter.** Fake sites use near-identical spellings, extra words or a different ending, such as .xyz instead of .com.",
                        "**Scan the token contract.** Paste the contract address into a scanner such as GoPlus. Warning signs include a honeypot (you can buy but not sell), very high buy or sell taxes, and an owner who can create new tokens or change the rules.",
                        "**Look at who holds the token.** On a block explorer, open the holders list. If a few wallets hold most of the supply, they can sell and crash the price.",
                        "**Review what you approve.** Connecting a wallet is not the same as signing. Read every approval, avoid “unlimited” approvals, and revoke old ones you no longer use.",
                    ]),
                    ("h", "What a clean scan does not tell you"),
                    ("p", "A scanner finds known patterns. It cannot see a team that plans to disappear, and new scams are made to pass scans. Treat a clean result as one input, not as permission. Nothing on this page predicts whether a token will rise or fall."),
                    ("h", "If you already clicked or signed something"),
                    ("ul", [
                        "Stop interacting with the site. Do not type your seed phrase anywhere to “fix” the problem.",
                        "If you entered your seed phrase or private key anywhere, treat that wallet as compromised: create a new wallet on a clean device and move what remains.",
                        "Revoke token approvals for the old wallet.",
                        "Report the scam to the exchange or platform involved and to your local police or cybercrime unit. Keep screenshots and transaction IDs.",
                        "Be careful with anyone who offers to “recover” your money for a fee. This is a very common second scam.",
                    ]),
                ],
            },
            "fr": {
                "title": "Comment vérifier un token ou un lien avant d'y toucher",
                "description": "Cinq vérifications contre les arnaques crypto : signaux d'alerte, adresse officielle, analyse du contrat, autorisations du portefeuille et que faire si vous êtes déjà piégé.",
                "intro": "La plupart des pertes en crypto viennent de quelques astuces répétées, pas de piratages sophistiqués. Quelques minutes de vérification avant de cliquer, de connecter votre portefeuille ou d'acheter vous aident à en éviter beaucoup.",
                "blocks": [
                    ("h", "Les signaux d'alerte : arrêtez-vous"),
                    ("ul", [
                        "On vous promet des gains garantis ou très élevés, ou on parle de « sans risque ».",
                        "Un inconnu, un « agent du support » ou un « admin » vous écrit en premier, surtout sur Telegram, WhatsApp ou X.",
                        "On vous presse : « dernière chance », « aujourd'hui seulement », « il reste très peu de places ».",
                        "Quelqu'un vous demande votre phrase secrète, votre clé privée ou une capture d'écran de votre portefeuille. Les vrais services ne le font jamais.",
                        "Un token que vous n'avez jamais acheté apparaît dans votre portefeuille et un site vous invite à le « réclamer » ou à le vendre.",
                        "Le lien vient d'un message, d'une fenêtre publicitaire ou d'une pub, et non du site officiel du projet.",
                    ]),
                    ("h", "Cinq vérifications, dans l'ordre"),
                    ("ol", [
                        "**Trouvez vous-même l'adresse officielle.** Récupérez le site du projet sur CoinGecko ou sur son compte vérifié, puis saisissez l'adresse dans votre navigateur. Copier un lien depuis une conversation est la façon dont les faux sites piègent les gens.",
                        "**Lisez le lien lettre par lettre.** Les faux sites utilisent une orthographe presque identique, des mots en plus ou une autre extension, comme .xyz au lieu de .com.",
                        "**Analysez le contrat du token.** Collez l'adresse du contrat dans un analyseur comme GoPlus. Signaux inquiétants : un honeypot (on peut acheter mais pas vendre), des taxes d'achat ou de vente très élevées, un propriétaire qui peut créer de nouveaux tokens ou changer les règles.",
                        "**Regardez qui détient le token.** Dans un explorateur de blocs, ouvrez la liste des détenteurs. Si quelques portefeuilles possèdent l'essentiel de l'offre, ils peuvent vendre et faire s'effondrer le prix.",
                        "**Relisez ce que vous autorisez.** Connecter un portefeuille n'est pas signer. Lisez chaque autorisation, évitez les autorisations « illimitées » et révoquez les anciennes que vous n'utilisez plus.",
                    ]),
                    ("h", "Ce qu'une analyse sans alerte ne prouve pas"),
                    ("p", "Un analyseur détecte des schémas connus. Il ne voit pas une équipe qui prévoit de disparaître, et les nouvelles arnaques sont conçues pour passer les analyses. Considérez un résultat propre comme un élément parmi d'autres, pas comme une autorisation. Rien sur cette page ne prédit si un token va monter ou baisser."),
                    ("h", "Si vous avez déjà cliqué ou signé"),
                    ("ul", [
                        "Arrêtez toute interaction avec le site. Ne saisissez votre phrase secrète nulle part pour « réparer » le problème.",
                        "Si vous avez saisi votre phrase secrète ou votre clé privée quelque part, considérez ce portefeuille comme compromis : créez-en un nouveau sur un appareil sain et déplacez ce qu'il reste.",
                        "Révoquez les autorisations de tokens de l'ancien portefeuille.",
                        "Signalez l'arnaque à la plateforme concernée et à la police ou à l'unité de cybercriminalité de votre pays. Gardez les captures d'écran et les identifiants de transaction.",
                        "Méfiez-vous de quiconque propose de « récupérer » votre argent contre des frais : c'est une seconde arnaque très courante.",
                    ]),
                ],
            },
            "id": {
                "title": "Cara memeriksa token atau tautan sebelum menyentuhnya",
                "description": "Lima pemeriksaan melawan penipuan kripto: tanda bahaya, alamat resmi, pemindaian kontrak, izin dompet, dan langkah jika Anda sudah terlanjur tertipu.",
                "intro": "Sebagian besar kerugian kripto berasal dari beberapa trik yang berulang, bukan dari peretasan canggih. Beberapa menit memeriksa sebelum mengklik, menghubungkan dompet, atau membeli membantu Anda menghindari banyak di antaranya.",
                "blocks": [
                    ("h", "Tanda bahaya: berhenti dulu"),
                    ("ul", [
                        "Seseorang menjanjikan keuntungan pasti atau sangat tinggi, atau menyebut “bebas risiko”.",
                        "Orang asing, “petugas dukungan”, atau “admin” menghubungi Anda lebih dulu, terutama di Telegram, WhatsApp, atau X.",
                        "Anda didesak untuk cepat: “kesempatan terakhir”, “hanya hari ini”, “slot hampir habis”.",
                        "Seseorang meminta seed phrase, private key, atau tangkapan layar dompet Anda. Layanan asli tidak pernah meminta ini.",
                        "Token yang tidak pernah Anda beli muncul di dompet dan sebuah situs mengajak Anda “mengklaim” atau menjualnya.",
                        "Tautan berasal dari pesan obrolan, pop-up, atau iklan, bukan dari situs resmi proyek.",
                    ]),
                    ("h", "Lima pemeriksaan, berurutan"),
                    ("ol", [
                        "**Cari alamat resmi sendiri.** Ambil situs proyek dari CoinGecko atau akun resmi yang terverifikasi, lalu ketik alamatnya di browser. Menyalin tautan dari obrolan adalah cara situs palsu menjebak orang.",
                        "**Baca tautan huruf demi huruf.** Situs palsu memakai ejaan yang hampir sama, kata tambahan, atau akhiran berbeda, misalnya .xyz sebagai ganti .com.",
                        "**Pindai kontrak token.** Tempel alamat kontrak ke pemindai seperti GoPlus. Tanda peringatan: honeypot (bisa membeli tetapi tidak bisa menjual), pajak beli atau jual yang sangat tinggi, dan pemilik yang bisa mencetak token baru atau mengubah aturan.",
                        "**Lihat siapa yang memegang token.** Di block explorer, buka daftar pemegang. Jika beberapa dompet menguasai sebagian besar pasokan, mereka bisa menjual dan menjatuhkan harga.",
                        "**Tinjau apa yang Anda setujui.** Menghubungkan dompet tidak sama dengan menandatangani. Baca setiap izin, hindari izin “tak terbatas”, dan cabut izin lama yang tidak dipakai lagi.",
                    ]),
                    ("h", "Yang tidak dibuktikan oleh hasil pemindaian bersih"),
                    ("p", "Pemindai menemukan pola yang sudah dikenal. Ia tidak bisa melihat tim yang berencana menghilang, dan penipuan baru dibuat agar lolos pemindaian. Anggap hasil bersih sebagai satu masukan, bukan izin. Tidak ada yang ada di halaman ini yang memprediksi apakah harga token akan naik atau turun."),
                    ("h", "Jika Anda sudah terlanjur mengklik atau menandatangani"),
                    ("ul", [
                        "Berhenti berinteraksi dengan situs itu. Jangan masukkan seed phrase di mana pun untuk “memperbaiki” masalah.",
                        "Jika Anda pernah memasukkan seed phrase atau private key di suatu tempat, anggap dompet itu telah bocor: buat dompet baru di perangkat yang bersih dan pindahkan sisa dana.",
                        "Cabut izin token dari dompet lama.",
                        "Laporkan penipuan ke bursa atau platform terkait dan ke polisi atau unit kejahatan siber di negara Anda. Simpan tangkapan layar dan ID transaksi.",
                        "Waspadai siapa pun yang menawarkan “memulihkan” uang Anda dengan imbalan biaya. Ini penipuan kedua yang sangat umum.",
                    ]),
                ],
            },
            "vi": {
                "title": "Cách kiểm tra token hoặc liên kết trước khi chạm vào",
                "description": "Năm bước kiểm tra chống lừa đảo crypto: dấu hiệu cảnh báo, địa chỉ chính thức, quét hợp đồng, quyền truy cập của ví và việc cần làm nếu bạn đã bị lừa.",
                "intro": "Phần lớn thiệt hại trong crypto đến từ vài chiêu lặp đi lặp lại, không phải từ những vụ tấn công tinh vi. Vài phút kiểm tra trước khi bấm vào, kết nối ví hoặc mua sẽ giúp bạn tránh được nhiều chiêu trong số đó.",
                "blocks": [
                    ("h", "Dấu hiệu cảnh báo: hãy dừng lại"),
                    ("ul", [
                        "Ai đó hứa hẹn lợi nhuận đảm bảo hoặc rất cao, hoặc nói “không rủi ro”.",
                        "Người lạ, “nhân viên hỗ trợ” hoặc “admin” nhắn cho bạn trước, nhất là trên Telegram, WhatsApp hoặc X.",
                        "Bạn bị thúc giục: “cơ hội cuối”, “chỉ hôm nay”, “sắp hết suất”.",
                        "Ai đó đòi cụm từ khôi phục (seed phrase), khóa riêng hoặc ảnh chụp màn hình ví của bạn. Dịch vụ thật không bao giờ làm vậy.",
                        "Một token bạn chưa từng mua xuất hiện trong ví và một trang web mời bạn “nhận” hoặc bán nó.",
                        "Liên kết đến từ tin nhắn, cửa sổ bật lên hoặc quảng cáo, không phải từ trang web chính thức của dự án.",
                    ]),
                    ("h", "Năm bước kiểm tra, theo thứ tự"),
                    ("ol", [
                        "**Tự tìm địa chỉ chính thức.** Lấy trang web của dự án từ CoinGecko hoặc tài khoản mạng xã hội đã xác minh, rồi tự gõ địa chỉ vào trình duyệt. Sao chép liên kết từ cuộc trò chuyện là cách trang giả bắt người dùng.",
                        "**Đọc liên kết từng chữ cái.** Trang giả dùng cách viết gần giống, thêm từ, hoặc đuôi khác, chẳng hạn .xyz thay cho .com.",
                        "**Quét hợp đồng của token.** Dán địa chỉ hợp đồng vào công cụ quét như GoPlus. Dấu hiệu đáng ngại: honeypot (mua được nhưng không bán được), thuế mua hoặc bán rất cao, và chủ sở hữu có thể tạo thêm token hoặc đổi quy tắc.",
                        "**Xem ai đang nắm giữ token.** Trong trình khám phá khối (block explorer), mở danh sách người nắm giữ. Nếu vài ví giữ phần lớn nguồn cung, họ có thể bán ra và làm giá sụp.",
                        "**Xem lại những gì bạn cho phép.** Kết nối ví không giống với ký giao dịch. Đọc từng quyền truy cập, tránh quyền “không giới hạn” và thu hồi các quyền cũ không còn dùng.",
                    ]),
                    ("h", "Kết quả quét sạch không chứng minh điều gì"),
                    ("p", "Công cụ quét tìm ra các mẫu đã biết. Nó không thấy được đội ngũ đang định biến mất, và các chiêu lừa mới được làm ra để qua mặt công cụ quét. Hãy coi kết quả sạch là một thông tin tham khảo, không phải sự cho phép. Không nội dung nào trên trang này dự đoán token sẽ tăng hay giảm."),
                    ("h", "Nếu bạn đã lỡ bấm hoặc ký"),
                    ("ul", [
                        "Ngừng tương tác với trang đó. Đừng nhập seed phrase ở bất kỳ đâu để “sửa lỗi”.",
                        "Nếu bạn đã nhập seed phrase hoặc khóa riêng ở đâu đó, hãy coi ví đó đã bị lộ: tạo ví mới trên thiết bị sạch và chuyển phần còn lại sang.",
                        "Thu hồi quyền truy cập token của ví cũ.",
                        "Báo vụ lừa đảo cho sàn hoặc nền tảng liên quan và cho cơ quan công an hoặc đơn vị an ninh mạng ở nước bạn. Giữ lại ảnh chụp màn hình và mã giao dịch.",
                        "Hãy cảnh giác với bất kỳ ai đề nghị “lấy lại tiền” cho bạn để đổi lấy phí. Đây là chiêu lừa thứ hai rất phổ biến.",
                    ]),
                ],
            },
            "sw": {
                "title": "Jinsi ya kukagua tokeni au kiungo kabla ya kukigusa",
                "description": "Ukaguzi tano dhidi ya ulaghai wa crypto: dalili za hatari, anwani rasmi, kuchanganua mkataba, ruhusa za pochi, na cha kufanya ukiwa tayari umedanganywa.",
                "intro": "Hasara nyingi za crypto hutokana na mbinu chache zinazorudiwa, si udukuzi wa hali ya juu. Dakika chache za ukaguzi kabla ya kubofya, kuunganisha pochi au kununua zinakusaidia kuepuka nyingi kati yake.",
                "blocks": [
                    ("h", "Dalili za hatari: simama"),
                    ("ul", [
                        "Mtu anaahidi faida ya uhakika au kubwa sana, au anasema “hakuna hatari”.",
                        "Mgeni, “afisa wa msaada” au “msimamizi” anakuandikia kwanza, hasa kwenye Telegram, WhatsApp au X.",
                        "Unashinikizwa kuharakisha: “nafasi ya mwisho”, “leo tu”, “nafasi zinakaribia kuisha”.",
                        "Mtu anaomba seed phrase yako, funguo za siri au picha ya skrini ya pochi yako. Huduma halisi hazifanyi hivyo kamwe.",
                        "Tokeni ambayo hukuinunua inaonekana kwenye pochi yako na tovuti inakualika “kuidai” au kuiuza.",
                        "Kiungo kimetoka kwenye ujumbe wa gumzo, dirisha linalojitokeza au tangazo, si kwenye tovuti rasmi ya mradi.",
                    ]),
                    ("h", "Ukaguzi tano, kwa mpangilio"),
                    ("ol", [
                        "**Tafuta anwani rasmi mwenyewe.** Chukua tovuti ya mradi kutoka CoinGecko au akaunti rasmi iliyothibitishwa, kisha andika anwani kwenye kivinjari chako. Kunakili kiungo kutoka kwenye gumzo ndiyo njia tovuti bandia hunasa watu.",
                        "**Soma kiungo herufi kwa herufi.** Tovuti bandia hutumia tahajia inayokaribia kufanana, maneno ya ziada au kiambishi tofauti, kama .xyz badala ya .com.",
                        "**Changanua mkataba wa tokeni.** Bandika anwani ya mkataba kwenye kichanganuzi kama GoPlus. Dalili za hatari: honeypot (unaweza kununua lakini huwezi kuuza), kodi kubwa sana za kununua au kuuza, na mmiliki anayeweza kuunda tokeni mpya au kubadilisha sheria.",
                        "**Angalia nani anashikilia tokeni.** Kwenye kichunguzi cha blockchain (block explorer), fungua orodha ya wanaoshikilia. Ikiwa pochi chache zinashikilia sehemu kubwa ya usambazaji, zinaweza kuuza na kuangusha bei.",
                        "**Pitia unachoruhusu.** Kuunganisha pochi si sawa na kusaini. Soma kila ruhusa, epuka ruhusa za “bila kikomo”, na ondoa ruhusa za zamani usizotumia tena.",
                    ]),
                    ("h", "Kile ambacho matokeo safi hayathibitishi"),
                    ("p", "Kichanganuzi hupata mifumo inayojulikana. Hakioni timu inayopanga kutoweka, na ulaghai mpya hutengenezwa ili upite ukaguzi. Chukulia matokeo safi kama taarifa moja, si ruhusa. Hakuna kilicho kwenye ukurasa huu kinachotabiri kama tokeni itapanda au kushuka."),
                    ("h", "Ikiwa tayari umebofya au kusaini"),
                    ("ul", [
                        "Acha kutumia tovuti hiyo. Usiweke seed phrase mahali popote ili “kurekebisha” tatizo.",
                        "Ikiwa uliweka seed phrase au funguo za siri mahali popote, chukulia pochi hiyo imevuja: tengeneza pochi mpya kwenye kifaa safi na uhamishe kilichobaki.",
                        "Ondoa ruhusa za tokeni za pochi ya zamani.",
                        "Ripoti ulaghai kwa jukwaa husika na kwa polisi au kitengo cha uhalifu wa mtandaoni nchini kwako. Hifadhi picha za skrini na vitambulisho vya miamala.",
                        "Kuwa mwangalifu na yeyote anayejitolea “kurejesha” pesa zako kwa ada. Huu ni ulaghai wa pili unaojulikana sana.",
                    ]),
                ],
            },
            "simple": {
                "title": "How to check a token or link for scams before you use it",
                "description": "Five checks against crypto scams: warning signs, the official site, a contract scan, wallet approvals, and what to do if you were already tricked.",
                "intro": "Most crypto losses come from a few tricks that scammers repeat. They do not come from clever hacking. A few minutes of checking before you click, connect or buy can stop many of them.",
                "blocks": [
                    ("h", "Red flags: stop if you see them"),
                    ("ul", [
                        "Someone promises sure profit or very high returns. Or they say “risk free”.",
                        "A stranger, a “support agent” or an “admin” writes to you first. This often happens on Telegram, WhatsApp or X.",
                        "They tell you to hurry. For example: “last chance”, “only today”, “almost no spots left”.",
                        "Someone asks for your seed phrase, your private key or a screenshot of your wallet. Real services never ask for these.",
                        "A token you never bought shows up in your wallet. A site tells you to “claim” it or sell it.",
                        "The link came from a chat message, a pop-up or an ad. It did not come from the project's official website.",
                    ]),
                    ("h", "Five checks, in order"),
                    ("ol", [
                        "**Find the official address yourself.** Get the project's website from CoinGecko or from its verified social account. Then type the address in your browser. Fake sites catch people who copy a link from a chat.",
                        "**Read the link letter by letter.** Fake sites use almost the same spelling, extra words or a different ending. For example, .xyz instead of .com.",
                        "**Scan the token contract.** Paste the contract address into a scanner such as GoPlus. Warning signs include a honeypot (you can buy but you cannot sell). Other signs are very high buy or sell taxes. Also watch for an owner who can make new tokens or change the rules.",
                        "**Look at who holds the token.** Open the holders list on a block explorer. A few wallets may hold most of the supply. Then they can sell and crash the price.",
                        "**Check what you approve.** Connecting a wallet is not the same as signing. Read every approval. Avoid “unlimited” approvals. Revoke old approvals that you no longer use.",
                    ]),
                    ("h", "What a clean scan does not tell you"),
                    ("p", "A scanner finds patterns that people already know. It cannot see a team that plans to disappear. New scams are made to pass scans. Treat a clean result as one piece of information. It is not permission. Nothing on this page predicts if a token will go up or down."),
                    ("h", "If you already clicked or signed something"),
                    ("ul", [
                        "Stop using the site. Do not type your seed phrase anywhere to “fix” the problem.",
                        "Did you enter your seed phrase or private key anywhere? Then treat that wallet as unsafe. Create a new wallet on a clean device. Move the money that is left.",
                        "Revoke the token approvals for the old wallet.",
                        "Report the scam to the exchange or platform involved. Also tell your local police or cybercrime unit. Keep screenshots and transaction IDs.",
                        "Be careful with anyone who offers to “recover” your money for a fee. This is a very common second scam.",
                    ]),
                ],
            },
        },
    },
    # ====================================================================== 2. On-chain основы
    "on-chain-data-basics": {
        "tools": ["defillama", "arkham", "dune", "nansen"],
        "short": {"en": "⛓ On-chain data basics", "fr": "⛓ Bases des données on-chain", "id": "⛓ Dasar data on-chain", "vi": "⛓ Cơ bản về dữ liệu on-chain", "sw": "⛓ Misingi ya data za on-chain", "simple": "⛓ On-chain data: the basics"},
        "lang": {
            "en": {
                "title": "On-chain data for beginners: what you can see and what you cannot",
                "description": "Learn what on-chain data is, what it can verify, where it misleads, and which tools to try first, from block explorers to labeled wallet trackers.",
                "intro": "A blockchain is a public record. Anyone can look up transfers, balances and smart-contract activity without asking permission. That makes on-chain data one of the few ways to check a claim for yourself.",
                "blocks": [
                    ("h", "What you can see"),
                    ("ul", [
                        "Every transfer: the sending wallet, the receiving wallet, the amount and the time.",
                        "How many wallets hold a token, and how much the biggest ones hold.",
                        "How much money is locked in a DeFi protocol, often shown as TVL (total value locked).",
                        "What a smart contract allows, and what it has done so far.",
                    ]),
                    ("h", "What you cannot see"),
                    ("ul", [
                        "Who owns a wallet. Addresses are pseudonymous, and labels such as “whale” or “fund” are estimates made by analytics companies.",
                        "What a trader plans next, or why they moved funds.",
                        "Trades inside an exchange. An exchange wallet holds the money of many customers, so its balance does not show one person's position.",
                    ]),
                    ("h", "Three questions it answers well"),
                    ("ul", [
                        "**Is the supply concentrated?** Open the holders list. A few wallets with most of the supply is a risk.",
                        "**Did they really do what they said?** Teams announce burns, locks and payments. The transactions show whether it happened.",
                        "**Is anyone really using it?** Active wallets and funds locked in a protocol are harder to fake than social media followers, though not impossible.",
                    ]),
                    ("h", "Where it misleads"),
                    ("p", "A big wallet moving coins does not mean a price move is coming: it may simply be moving funds between its own addresses. Wallet labels can be wrong. Numbers differ between tools because each defines an “active user” in its own way. Use on-chain data to check facts, not to predict prices."),
                    ("h", "A simple path to start"),
                    ("ol", [
                        "**Use a block explorer.** Open the explorer for the chain, such as Etherscan for Ethereum, and look up a wallet or a token.",
                        "**Compare protocols on DefiLlama.** See which ones hold the most locked value, and on which chains.",
                        "**Follow labeled wallets on Arkham.** Its visual maps show how funds move between wallets and exchanges.",
                        "**Go deeper when you are ready.** Dune offers community dashboards you can also edit with SQL, and Nansen offers labeled wallet analytics. Free and paid features differ, so check each official site.",
                    ]),
                ],
            },
            "fr": {
                "title": "Données on-chain pour débutants : ce que l'on voit et ce que l'on ne voit pas",
                "description": "Comprendre les données on-chain : ce qu'elles permettent de vérifier, leurs limites et les outils à essayer d'abord, des explorateurs de blocs aux suiveurs de portefeuilles étiquetés.",
                "intro": "Une blockchain est un registre public. N'importe qui peut consulter les transferts, les soldes et l'activité des smart contracts sans demander la permission. Les données on-chain sont donc l'un des rares moyens de vérifier une affirmation par soi-même.",
                "blocks": [
                    ("h", "Ce que l'on peut voir"),
                    ("ul", [
                        "Chaque transfert : le portefeuille émetteur, le portefeuille destinataire, le montant et l'heure.",
                        "Combien de portefeuilles détiennent un token, et combien détiennent les plus gros.",
                        "Combien d'argent est verrouillé dans un protocole DeFi, souvent affiché en TVL (valeur totale verrouillée).",
                        "Ce qu'un smart contract permet, et ce qu'il a déjà fait.",
                    ]),
                    ("h", "Ce que l'on ne peut pas voir"),
                    ("ul", [
                        "Qui possède un portefeuille. Les adresses sont pseudonymes, et les étiquettes comme « baleine » ou « fonds » sont des estimations faites par des sociétés d'analyse.",
                        "Ce qu'un trader prévoit ensuite, ou pourquoi il a déplacé des fonds.",
                        "Les transactions à l'intérieur d'une plateforme d'échange. Le portefeuille d'une plateforme contient l'argent de nombreux clients : son solde ne montre pas la position d'une seule personne.",
                    ]),
                    ("h", "Trois questions auxquelles elles répondent bien"),
                    ("ul", [
                        "**L'offre est-elle concentrée ?** Ouvrez la liste des détenteurs. Quelques portefeuilles qui possèdent l'essentiel de l'offre, c'est un risque.",
                        "**Ont-ils vraiment fait ce qu'ils ont dit ?** Les équipes annoncent des destructions, des verrouillages et des paiements. Les transactions montrent si cela a eu lieu.",
                        "**Quelqu'un l'utilise-t-il vraiment ?** Les portefeuilles actifs et les fonds verrouillés dans un protocole sont plus difficiles à truquer que des abonnés sur les réseaux sociaux, mais pas impossibles à truquer.",
                    ]),
                    ("h", "Là où elles trompent"),
                    ("p", "Un gros portefeuille qui déplace des cryptos ne signifie pas qu'une variation de prix arrive : il déplace peut-être simplement des fonds entre ses propres adresses. Les étiquettes de portefeuilles peuvent être fausses. Les chiffres diffèrent d'un outil à l'autre, car chacun définit à sa façon un « utilisateur actif ». Utilisez les données on-chain pour vérifier des faits, pas pour prédire des prix."),
                    ("h", "Un parcours simple pour commencer"),
                    ("ol", [
                        "**Utilisez un explorateur de blocs.** Ouvrez l'explorateur de la blockchain, par exemple Etherscan pour Ethereum, et recherchez un portefeuille ou un token.",
                        "**Comparez les protocoles sur DefiLlama.** Voyez lesquels détiennent le plus de valeur verrouillée, et sur quelles blockchains.",
                        "**Suivez des portefeuilles étiquetés sur Arkham.** Ses cartes visuelles montrent comment les fonds circulent entre portefeuilles et plateformes.",
                        "**Allez plus loin quand vous êtes prêt.** Dune propose des tableaux de bord communautaires que l'on peut aussi modifier en SQL, et Nansen des analyses de portefeuilles étiquetés. Les fonctions gratuites et payantes diffèrent : vérifiez chaque site officiel.",
                    ]),
                ],
            },
            "id": {
                "title": "Data on-chain untuk pemula: apa yang bisa dan tidak bisa Anda lihat",
                "description": "Pelajari apa itu data on-chain, apa yang bisa diverifikasinya, di mana ia menyesatkan, dan alat mana yang dicoba lebih dulu, dari block explorer hingga pelacak dompet berlabel.",
                "intro": "Blockchain adalah catatan publik. Siapa pun bisa melihat transfer, saldo, dan aktivitas smart contract tanpa meminta izin. Itu menjadikan data on-chain salah satu dari sedikit cara untuk memeriksa sebuah klaim sendiri.",
                "blocks": [
                    ("h", "Yang bisa Anda lihat"),
                    ("ul", [
                        "Setiap transfer: dompet pengirim, dompet penerima, jumlah, dan waktu.",
                        "Berapa banyak dompet yang memegang sebuah token, dan berapa yang dipegang oleh dompet terbesar.",
                        "Berapa banyak uang yang terkunci di protokol DeFi, sering ditampilkan sebagai TVL (total nilai terkunci).",
                        "Apa yang diizinkan sebuah smart contract, dan apa yang sudah dilakukannya.",
                    ]),
                    ("h", "Yang tidak bisa Anda lihat"),
                    ("ul", [
                        "Siapa pemilik sebuah dompet. Alamat bersifat pseudonim, dan label seperti “paus” atau “dana” adalah perkiraan dari perusahaan analitik.",
                        "Apa rencana seorang trader berikutnya, atau mengapa ia memindahkan dana.",
                        "Transaksi di dalam bursa. Dompet bursa menyimpan uang banyak nasabah, jadi saldonya tidak menunjukkan posisi satu orang.",
                    ]),
                    ("h", "Tiga pertanyaan yang dijawabnya dengan baik"),
                    ("ul", [
                        "**Apakah pasokan terkonsentrasi?** Buka daftar pemegang. Beberapa dompet yang memegang sebagian besar pasokan adalah risiko.",
                        "**Apakah mereka benar-benar melakukan yang dikatakan?** Tim mengumumkan pembakaran, penguncian, dan pembayaran. Transaksi menunjukkan apakah itu terjadi.",
                        "**Apakah ada yang benar-benar memakainya?** Dompet aktif dan dana yang terkunci di protokol lebih sulit dipalsukan daripada pengikut media sosial, tetapi tidak mustahil.",
                    ]),
                    ("h", "Di mana ia menyesatkan"),
                    ("p", "Dompet besar yang memindahkan koin tidak berarti harga akan bergerak: bisa saja ia hanya memindahkan dana antar alamatnya sendiri. Label dompet bisa keliru. Angka berbeda antar alat karena masing-masing mendefinisikan “pengguna aktif” dengan caranya sendiri. Gunakan data on-chain untuk memeriksa fakta, bukan untuk memprediksi harga."),
                    ("h", "Jalur sederhana untuk memulai"),
                    ("ol", [
                        "**Pakai block explorer.** Buka explorer untuk blockchain-nya, misalnya Etherscan untuk Ethereum, lalu cari sebuah dompet atau token.",
                        "**Bandingkan protokol di DefiLlama.** Lihat mana yang memegang nilai terkunci terbesar, dan di rantai mana.",
                        "**Ikuti dompet berlabel di Arkham.** Peta visualnya menunjukkan bagaimana dana bergerak antar dompet dan bursa.",
                        "**Lebih dalam saat Anda siap.** Dune menyediakan dasbor komunitas yang juga bisa diubah dengan SQL, dan Nansen menyediakan analitik dompet berlabel. Fitur gratis dan berbayar berbeda, jadi cek setiap situs resmi.",
                    ]),
                ],
            },
            "vi": {
                "title": "Dữ liệu on-chain cho người mới: nhìn thấy gì và không thấy gì",
                "description": "Tìm hiểu dữ liệu on-chain là gì, kiểm chứng được gì, khi nào gây hiểu lầm và nên thử công cụ nào trước, từ trình khám phá khối đến công cụ theo dõi ví có gắn nhãn.",
                "intro": "Blockchain là một sổ ghi chép công khai. Ai cũng có thể tra cứu giao dịch chuyển, số dư và hoạt động của hợp đồng thông minh mà không cần xin phép. Vì vậy dữ liệu on-chain là một trong số ít cách để tự kiểm chứng một lời tuyên bố.",
                "blocks": [
                    ("h", "Những gì bạn có thể thấy"),
                    ("ul", [
                        "Mọi giao dịch chuyển: ví gửi, ví nhận, số lượng và thời gian.",
                        "Bao nhiêu ví đang giữ một token, và các ví lớn nhất giữ bao nhiêu.",
                        "Bao nhiêu tiền đang bị khóa trong một giao thức DeFi, thường hiển thị là TVL (tổng giá trị bị khóa).",
                        "Hợp đồng thông minh cho phép những gì, và nó đã làm những gì.",
                    ]),
                    ("h", "Những gì bạn không thể thấy"),
                    ("ul", [
                        "Ai là chủ của một ví. Địa chỉ ví là ẩn danh, còn các nhãn như “cá voi” hay “quỹ” là ước đoán của các công ty phân tích.",
                        "Nhà giao dịch định làm gì tiếp theo, hay vì sao họ chuyển tiền.",
                        "Giao dịch bên trong sàn. Ví của sàn chứa tiền của nhiều khách hàng, nên số dư không cho thấy vị thế của một người.",
                    ]),
                    ("h", "Ba câu hỏi nó trả lời tốt"),
                    ("ul", [
                        "**Nguồn cung có tập trung không?** Mở danh sách người nắm giữ. Vài ví giữ phần lớn nguồn cung là một rủi ro.",
                        "**Họ có thật sự làm như đã nói không?** Các đội ngũ thông báo đốt token, khóa token và thanh toán. Giao dịch cho thấy việc đó có xảy ra hay không.",
                        "**Có ai thật sự dùng nó không?** Số ví hoạt động và tiền bị khóa trong giao thức khó làm giả hơn lượt theo dõi trên mạng xã hội, nhưng không phải không thể.",
                    ]),
                    ("h", "Khi nào nó gây hiểu lầm"),
                    ("p", "Một ví lớn chuyển coin không có nghĩa là giá sắp biến động: có thể họ chỉ chuyển tiền giữa các địa chỉ của chính mình. Nhãn của ví có thể sai. Con số giữa các công cụ khác nhau vì mỗi nơi định nghĩa “người dùng hoạt động” theo cách riêng. Hãy dùng dữ liệu on-chain để kiểm tra sự thật, không phải để dự đoán giá."),
                    ("h", "Lộ trình đơn giản để bắt đầu"),
                    ("ol", [
                        "**Dùng trình khám phá khối (block explorer).** Mở trình khám phá của chuỗi, ví dụ Etherscan cho Ethereum, rồi tra cứu một ví hoặc token.",
                        "**So sánh các giao thức trên DefiLlama.** Xem giao thức nào giữ nhiều giá trị bị khóa nhất, và trên chuỗi nào.",
                        "**Theo dõi ví có gắn nhãn trên Arkham.** Bản đồ trực quan của nó cho thấy tiền di chuyển giữa các ví và sàn ra sao.",
                        "**Đi sâu hơn khi bạn sẵn sàng.** Dune có các bảng điều khiển cộng đồng mà bạn cũng có thể chỉnh bằng SQL, còn Nansen có phân tích ví gắn nhãn. Tính năng miễn phí và trả phí khác nhau, hãy kiểm tra từng trang chính thức.",
                    ]),
                ],
            },
            "sw": {
                "title": "Data za on-chain kwa wanaoanza: unachoweza kuona na usichoweza kuona",
                "description": "Jifunze data za on-chain ni nini, zinathibitisha nini, wapi zinapopotosha, na zana za kujaribu kwanza, kuanzia vichunguzi vya blockchain hadi vifuatiliaji vya pochi zenye lebo.",
                "intro": "Blockchain ni kumbukumbu ya umma. Mtu yeyote anaweza kuangalia uhamisho, salio na shughuli za mkataba mahiri bila kuomba ruhusa. Hilo hufanya data za on-chain kuwa mojawapo ya njia chache za kuthibitisha dai mwenyewe.",
                "blocks": [
                    ("h", "Unachoweza kuona"),
                    ("ul", [
                        "Kila uhamisho: pochi iliyotuma, pochi iliyopokea, kiasi na wakati.",
                        "Pochi ngapi zinashikilia tokeni, na zile kubwa zaidi zinashikilia kiasi gani.",
                        "Pesa kiasi gani zimefungwa kwenye itifaki ya DeFi, mara nyingi huonyeshwa kama TVL (jumla ya thamani iliyofungwa).",
                        "Mkataba mahiri unaruhusu nini, na umefanya nini hadi sasa.",
                    ]),
                    ("h", "Usichoweza kuona"),
                    ("ul", [
                        "Nani anamiliki pochi. Anwani hazitaji majina, na lebo kama “nyangumi” au “mfuko” ni makadirio ya kampuni za uchambuzi.",
                        "Mfanyabiashara anapanga nini baadaye, au kwa nini alihamisha fedha.",
                        "Biashara ndani ya soko la kubadilishana (exchange). Pochi ya exchange ina pesa za wateja wengi, kwa hiyo salio lake halionyeshi nafasi ya mtu mmoja.",
                    ]),
                    ("h", "Maswali matatu inayojibu vizuri"),
                    ("ul", [
                        "**Je, usambazaji umekusanyika kwa wachache?** Fungua orodha ya wanaoshikilia. Pochi chache zenye sehemu kubwa ya usambazaji ni hatari.",
                        "**Je, walifanya kweli waliyosema?** Timu hutangaza uchomaji, ufungaji na malipo. Miamala inaonyesha kama ilitokea.",
                        "**Je, kuna anayeitumia kweli?** Pochi hai na fedha zilizofungwa kwenye itifaki ni vigumu kughushi kuliko wafuasi wa mitandao ya kijamii, ingawa si jambo lisilowezekana.",
                    ]),
                    ("h", "Inapopotosha"),
                    ("p", "Pochi kubwa kuhamisha sarafu hakumaanishi bei inakaribia kubadilika: huenda inahamisha fedha kati ya anwani zake yenyewe. Lebo za pochi zinaweza kuwa na makosa. Namba hutofautiana kati ya zana kwa sababu kila moja inafafanua “mtumiaji hai” kwa njia yake. Tumia data za on-chain kukagua ukweli, si kutabiri bei."),
                    ("h", "Njia rahisi ya kuanza"),
                    ("ol", [
                        "**Tumia kichunguzi cha blockchain (block explorer).** Fungua kichunguzi cha mtandao husika, kama Etherscan kwa Ethereum, kisha tafuta pochi au tokeni.",
                        "**Linganisha itifaki kwenye DefiLlama.** Angalia ipi ina thamani kubwa zaidi iliyofungwa, na kwenye mtandao gani.",
                        "**Fuatilia pochi zenye lebo kwenye Arkham.** Ramani zake za kuona zinaonyesha jinsi fedha zinavyosogea kati ya pochi na exchange.",
                        "**Nenda ndani zaidi ukiwa tayari.** Dune ina dashibodi za jamii unazoweza pia kuhariri kwa SQL, na Nansen ina uchambuzi wa pochi zenye lebo. Huduma za bure na za kulipia hutofautiana, kwa hiyo angalia kila tovuti rasmi.",
                    ]),
                ],
            },
            "simple": {
                "title": "On-chain data for beginners: what you can and cannot see",
                "description": "Learn what on-chain data is, what it can check, where it can mislead you, and which tools to try first. They go from block explorers to wallet trackers with labels.",
                "intro": "A blockchain is a public record. Anyone can look up transfers, balances and smart-contract activity. You do not need to ask for permission. This makes on-chain data one of the few ways to check a claim yourself.",
                "blocks": [
                    ("h", "What you can see"),
                    ("ul", [
                        "Every transfer: the sending wallet, the receiving wallet, the amount and the time.",
                        "How many wallets hold a token. And how much the biggest ones hold.",
                        "How much money is locked in a DeFi protocol. This is often shown as TVL (total value locked).",
                        "What a smart contract allows. And what it has done so far.",
                    ]),
                    ("h", "What you cannot see"),
                    ("ul", [
                        "Who owns a wallet. An address does not show a real name. Labels such as “whale” or “fund” are guesses made by analytics companies.",
                        "What a trader plans to do next. Or why they moved funds.",
                        "Trades inside an exchange. An exchange wallet holds the money of many customers. So its balance does not show one person's position.",
                    ]),
                    ("h", "Three questions it answers well"),
                    ("ul", [
                        "**Do a few wallets hold most of the supply?** Open the holders list. If they do, that is a risk.",
                        "**Did they really do what they said?** Teams announce burns, locks and payments. The transactions show if it happened.",
                        "**Is anyone really using it?** Active wallets and money locked in a protocol are harder to fake than social media followers. But it is not impossible.",
                    ]),
                    ("h", "Where it can mislead you"),
                    ("p", "A big wallet that moves coins does not mean a price move is coming. It may just move funds between its own addresses. Wallet labels can be wrong. Numbers differ between tools. Each tool has its own idea of an “active user”. Use on-chain data to check facts. Do not use it to predict prices."),
                    ("h", "An easy way to start"),
                    ("ol", [
                        "**Use a block explorer.** Open the explorer for the chain, such as Etherscan for Ethereum. Look up a wallet or a token.",
                        "**Compare protocols on DefiLlama.** See which ones hold the most locked value, and on which chains.",
                        "**Follow labeled wallets on Arkham.** Its visual maps show how funds move between wallets and exchanges.",
                        "**Go deeper when you are ready.** Dune has community dashboards. You can also edit them with SQL. Nansen has labeled wallet analytics. Free and paid features differ, so check each official site.",
                    ]),
                ],
            },
        },
    },
    # ====================================================================== 3. ИИ-инструменты
    "ai-tools-crypto-research": {
        "tools": ["tokenmetrics", "kaito", "messari", "santiment"],
        "short": {"en": "🧠 Using AI tools safely", "fr": "🧠 Utiliser l'IA sans se tromper", "id": "🧠 Memakai alat AI dengan aman", "vi": "🧠 Dùng công cụ AI an toàn", "sw": "🧠 Kutumia zana za AI kwa usalama", "simple": "🧠 Use AI tools safely"},
        "lang": {
            "en": {
                "title": "How to use AI tools for crypto research without being misled",
                "description": "AI tools can summarize news and reports quickly, but they can be wrong or out of date. Learn what they do well, where they fail and how to check their answers.",
                "intro": "AI tools can read far more news, posts and reports than you can. They also make mistakes, and they can sound sure when they are wrong. Use them to save reading time, not to decide for you.",
                "blocks": [
                    ("h", "What AI tools do well"),
                    ("ul", [
                        "Summarize long reports, announcements and discussions.",
                        "Show which topics are getting attention across news and social posts.",
                        "Explain unfamiliar terms and compare how projects describe themselves.",
                        "Collect sources that you can then open and read.",
                    ]),
                    ("h", "Where they go wrong"),
                    ("ul", [
                        "**Out-of-date answers.** Crypto changes daily, and the data behind an answer may be hours or weeks old.",
                        "**Invented details.** Names, numbers, partnerships or links that do not exist.",
                        "**Hype in, hype out.** Sentiment tools reflect what people post, including paid promotion and bots.",
                        "**Scores that look precise.** A rating can come from a method you cannot inspect.",
                    ]),
                    ("h", "Habits that keep you safe"),
                    ("ol", [
                        "**Ask for sources, then open them.** If you cannot find the claim in the source, do not rely on it.",
                        "**Check key numbers twice.** Compare price, supply and locked value on a second tool such as CoinGecko or DefiLlama.",
                        "**Ask for the opposite case.** For example: “What are the strongest reasons this could be a bad idea?”",
                        "**Keep secrets out.** Never paste your seed phrase, private keys or exchange passwords into any AI tool or chat.",
                        "**Distrust promises.** Be wary of any tool or channel that sells signals or guaranteed profit. No tool can promise that.",
                    ]),
                    ("h", "Choosing a tool"),
                    ("p", "Start with the tool that matches your question: a research assistant for background on a project, a sentiment tool for what people are discussing, an on-chain tool for what wallets did. Try free plans first, and check each official site for current prices."),
                ],
            },
            "fr": {
                "title": "Utiliser les outils d'IA pour la recherche crypto sans se laisser induire en erreur",
                "description": "Les outils d'IA résument vite l'actualité et les rapports, mais peuvent se tromper ou être dépassés. Ce qu'ils font bien, où ils échouent et comment vérifier leurs réponses.",
                "intro": "Les outils d'IA lisent bien plus d'articles, de publications et de rapports que vous ne le pouvez. Ils font aussi des erreurs et peuvent paraître sûrs d'eux alors qu'ils se trompent. Servez-vous-en pour gagner du temps de lecture, pas pour décider à votre place.",
                "blocks": [
                    ("h", "Ce que les outils d'IA font bien"),
                    ("ul", [
                        "Résumer de longs rapports, des annonces et des discussions.",
                        "Montrer quels sujets attirent l'attention dans l'actualité et sur les réseaux sociaux.",
                        "Expliquer des termes inconnus et comparer la façon dont les projets se présentent.",
                        "Rassembler des sources que vous pouvez ensuite ouvrir et lire.",
                    ]),
                    ("h", "Là où ils se trompent"),
                    ("ul", [
                        "**Réponses dépassées.** Le monde crypto change chaque jour, et les données derrière une réponse peuvent dater de plusieurs heures ou semaines.",
                        "**Détails inventés.** Des noms, des chiffres, des partenariats ou des liens qui n'existent pas.",
                        "**Du battage en entrée, du battage en sortie.** Les outils de sentiment reflètent ce que les gens publient, y compris la promotion payée et les robots.",
                        "**Des notes qui semblent précises.** Une note peut venir d'une méthode que vous ne pouvez pas examiner.",
                    ]),
                    ("h", "Les bons réflexes"),
                    ("ol", [
                        "**Demandez des sources, puis ouvrez-les.** Si vous ne trouvez pas l'affirmation dans la source, ne vous y fiez pas.",
                        "**Vérifiez deux fois les chiffres clés.** Comparez le prix, l'offre et la valeur verrouillée sur un second outil comme CoinGecko ou DefiLlama.",
                        "**Demandez le cas inverse.** Par exemple : « Quelles sont les meilleures raisons pour lesquelles ce serait une mauvaise idée ? »",
                        "**Gardez vos secrets pour vous.** Ne collez jamais votre phrase secrète, vos clés privées ou vos mots de passe de plateforme dans un outil d'IA ou une conversation.",
                        "**Méfiez-vous des promesses.** Soyez prudent avec tout outil ou canal qui vend des signaux ou des gains garantis. Aucun outil ne peut promettre cela.",
                    ]),
                    ("h", "Choisir un outil"),
                    ("p", "Commencez par l'outil qui correspond à votre question : un assistant de recherche pour le contexte d'un projet, un outil de sentiment pour ce dont les gens parlent, un outil on-chain pour ce que les portefeuilles ont fait. Essayez d'abord les offres gratuites et vérifiez les tarifs actuels sur chaque site officiel."),
                ],
            },
            "id": {
                "title": "Cara memakai alat AI untuk riset kripto tanpa disesatkan",
                "description": "Alat AI bisa merangkum berita dan laporan dengan cepat, tetapi bisa keliru atau usang. Pelajari kelebihannya, di mana ia gagal, dan cara memeriksa jawabannya.",
                "intro": "Alat AI bisa membaca jauh lebih banyak berita, unggahan, dan laporan daripada Anda. Ia juga bisa salah, dan bisa terdengar yakin saat keliru. Pakai untuk menghemat waktu membaca, bukan untuk mengambil keputusan menggantikan Anda.",
                "blocks": [
                    ("h", "Yang dilakukan dengan baik oleh alat AI"),
                    ("ul", [
                        "Merangkum laporan, pengumuman, dan diskusi yang panjang.",
                        "Menunjukkan topik apa yang mendapat perhatian di berita dan unggahan media sosial.",
                        "Menjelaskan istilah yang asing dan membandingkan cara proyek menggambarkan dirinya.",
                        "Mengumpulkan sumber yang bisa Anda buka dan baca sendiri.",
                    ]),
                    ("h", "Di mana alat AI bisa salah"),
                    ("ul", [
                        "**Jawaban usang.** Dunia kripto berubah setiap hari, dan data di balik jawaban bisa berumur beberapa jam atau minggu.",
                        "**Detail karangan.** Nama, angka, kemitraan, atau tautan yang tidak ada.",
                        "**Hype masuk, hype keluar.** Alat sentimen mencerminkan apa yang diunggah orang, termasuk promosi berbayar dan bot.",
                        "**Skor yang tampak presisi.** Sebuah peringkat bisa berasal dari metode yang tidak bisa Anda periksa.",
                    ]),
                    ("h", "Kebiasaan yang menjaga Anda tetap aman"),
                    ("ol", [
                        "**Minta sumber, lalu buka.** Jika Anda tidak menemukan klaim itu di sumbernya, jangan andalkan.",
                        "**Periksa angka penting dua kali.** Bandingkan harga, pasokan, dan nilai terkunci di alat kedua seperti CoinGecko atau DefiLlama.",
                        "**Minta sisi sebaliknya.** Misalnya: “Apa alasan terkuat bahwa ini bisa jadi ide buruk?”",
                        "**Jaga rahasia.** Jangan pernah menempelkan seed phrase, private key, atau kata sandi bursa ke alat AI atau obrolan mana pun.",
                        "**Curigai janji.** Waspadai alat atau saluran yang menjual sinyal atau keuntungan pasti. Tidak ada alat yang bisa menjanjikan itu.",
                    ]),
                    ("h", "Memilih alat"),
                    ("p", "Mulailah dari alat yang cocok dengan pertanyaan Anda: asisten riset untuk latar belakang proyek, alat sentimen untuk apa yang sedang dibahas orang, alat on-chain untuk apa yang dilakukan dompet. Coba paket gratis dulu, dan cek setiap situs resmi untuk harga terbaru."),
                ],
            },
            "vi": {
                "title": "Cách dùng công cụ AI để nghiên cứu crypto mà không bị dẫn dắt sai",
                "description": "Công cụ AI tóm tắt tin tức và báo cáo rất nhanh, nhưng có thể sai hoặc lỗi thời. Tìm hiểu điểm mạnh, chỗ hay sai và cách kiểm tra câu trả lời của chúng.",
                "intro": "Công cụ AI đọc được nhiều tin tức, bài đăng và báo cáo hơn bạn rất nhiều. Chúng cũng mắc lỗi và có thể nói rất chắc chắn dù đang sai. Hãy dùng chúng để tiết kiệm thời gian đọc, không phải để quyết định thay bạn.",
                "blocks": [
                    ("h", "Công cụ AI làm tốt điều gì"),
                    ("ul", [
                        "Tóm tắt báo cáo, thông báo và các cuộc thảo luận dài.",
                        "Cho thấy chủ đề nào đang được chú ý trên tin tức và mạng xã hội.",
                        "Giải thích thuật ngữ lạ và so sánh cách các dự án tự mô tả mình.",
                        "Thu thập các nguồn để bạn tự mở ra đọc.",
                    ]),
                    ("h", "Chúng hay sai ở đâu"),
                    ("ul", [
                        "**Câu trả lời lỗi thời.** Crypto thay đổi mỗi ngày, và dữ liệu đằng sau câu trả lời có thể đã cũ hàng giờ hoặc hàng tuần.",
                        "**Chi tiết bịa ra.** Tên, con số, quan hệ đối tác hoặc liên kết không tồn tại.",
                        "**Đầu vào là hype thì đầu ra cũng là hype.** Công cụ đo tâm lý phản ánh những gì mọi người đăng, kể cả quảng cáo trả tiền và bot.",
                        "**Điểm số trông có vẻ chính xác.** Một xếp hạng có thể đến từ phương pháp mà bạn không thể kiểm tra.",
                    ]),
                    ("h", "Thói quen giúp bạn an toàn"),
                    ("ol", [
                        "**Hỏi nguồn rồi mở ra xem.** Nếu bạn không tìm thấy nhận định đó trong nguồn, đừng tin vào nó.",
                        "**Kiểm tra số liệu quan trọng hai lần.** So sánh giá, nguồn cung và giá trị bị khóa trên một công cụ thứ hai như CoinGecko hoặc DefiLlama.",
                        "**Hỏi mặt đối lập.** Ví dụ: “Những lý do mạnh nhất cho thấy đây có thể là ý tưởng tồi là gì?”",
                        "**Giữ bí mật cho riêng mình.** Không bao giờ dán seed phrase, khóa riêng hoặc mật khẩu sàn vào bất kỳ công cụ AI hay cuộc trò chuyện nào.",
                        "**Nghi ngờ lời hứa.** Hãy cảnh giác với công cụ hoặc kênh nào bán tín hiệu hoặc lợi nhuận đảm bảo. Không công cụ nào có thể hứa điều đó.",
                    ]),
                    ("h", "Chọn công cụ"),
                    ("p", "Bắt đầu với công cụ phù hợp với câu hỏi của bạn: trợ lý nghiên cứu để tìm hiểu bối cảnh một dự án, công cụ đo tâm lý để xem mọi người đang bàn gì, công cụ on-chain để xem các ví đã làm gì. Thử gói miễn phí trước và kiểm tra giá hiện tại trên từng trang chính thức."),
                ],
            },
            "sw": {
                "title": "Jinsi ya kutumia zana za AI kutafiti crypto bila kupotoshwa",
                "description": "Zana za AI zinaweza kufupisha habari na ripoti haraka, lakini zinaweza kukosea au kuwa za zamani. Jifunze zinachofanya vizuri, zinapokosea na jinsi ya kukagua majibu yake.",
                "intro": "Zana za AI zinaweza kusoma habari, machapisho na ripoti nyingi kuliko unavyoweza. Pia zinakosea, na zinaweza kusikika kuwa na uhakika wakati zimekosea. Zitumie kuokoa muda wa kusoma, si kukuamulia.",
                "blocks": [
                    ("h", "Zana za AI zinachofanya vizuri"),
                    ("ul", [
                        "Kufupisha ripoti ndefu, matangazo na mijadala.",
                        "Kuonyesha mada zipi zinapata umakini kwenye habari na machapisho ya mitandao ya kijamii.",
                        "Kueleza maneno usiyoyajua na kulinganisha jinsi miradi inavyojieleza.",
                        "Kukusanya vyanzo unavyoweza kuvifungua na kuvisoma.",
                    ]),
                    ("h", "Zinapokosea"),
                    ("ul", [
                        "**Majibu ya zamani.** Crypto hubadilika kila siku, na data nyuma ya jibu inaweza kuwa ya saa au wiki kadhaa zilizopita.",
                        "**Maelezo ya kubuni.** Majina, namba, ushirikiano au viungo visivyokuwepo.",
                        "**Kelele ndani, kelele nje.** Zana za hisia za soko zinaakisi wanachochapisha watu, ikiwemo matangazo ya kulipia na bot.",
                        "**Alama zinazoonekana sahihi.** Kiwango kinaweza kutokana na njia ambayo huwezi kuikagua.",
                    ]),
                    ("h", "Tabia zinazokulinda"),
                    ("ol", [
                        "**Omba vyanzo, kisha uvifungue.** Ikiwa huwezi kupata dai kwenye chanzo, usilitegemee.",
                        "**Kagua namba muhimu mara mbili.** Linganisha bei, usambazaji na thamani iliyofungwa kwenye zana ya pili kama CoinGecko au DefiLlama.",
                        "**Omba upande wa pili.** Kwa mfano: “Ni sababu zipi zenye nguvu zaidi kwamba hili linaweza kuwa wazo baya?”",
                        "**Weka siri zako.** Usibandike kamwe seed phrase, funguo za siri au nenosiri la exchange kwenye zana yoyote ya AI au gumzo.",
                        "**Shuku ahadi.** Kuwa mwangalifu na zana au chaneli yoyote inayouza ishara au faida ya uhakika. Hakuna zana inayoweza kuahidi hilo.",
                    ]),
                    ("h", "Kuchagua zana"),
                    ("p", "Anza na zana inayolingana na swali lako: msaidizi wa utafiti kwa maelezo ya mradi, zana ya hisia za soko kwa kinachojadiliwa na watu, zana ya on-chain kwa kilichofanywa na pochi. Jaribu mipango ya bure kwanza, na angalia kila tovuti rasmi kwa bei za sasa."),
                ],
            },
            "simple": {
                "title": "How to use AI tools for crypto research and not be misled",
                "description": "AI tools can sum up news and reports fast, but they can be wrong or old. Learn what they do well, where they fail and how to check their answers.",
                "intro": "AI tools can read far more news, posts and reports than you can. They also make mistakes. They can sound sure when they are wrong. Use them to save reading time. Do not let them decide for you.",
                "blocks": [
                    ("h", "What AI tools do well"),
                    ("ul", [
                        "Sum up long reports, announcements and discussions.",
                        "Show which topics get attention in news and social posts.",
                        "Explain words you do not know. Compare how projects describe themselves.",
                        "Collect sources that you can then open and read.",
                    ]),
                    ("h", "Where they go wrong"),
                    ("ul", [
                        "**Old answers.** Crypto changes every day. The data behind an answer may be hours or weeks old.",
                        "**Made-up details.** Names, numbers, partnerships or links that do not exist.",
                        "**Hype in, hype out.** Sentiment tools copy what people post. This includes paid promotion and bots.",
                        "**Scores that look exact.** A rating can come from a method you cannot check.",
                    ]),
                    ("h", "Habits that keep you safe"),
                    ("ol", [
                        "**Ask for sources, then open them.** Cannot find the claim in the source? Then do not rely on it.",
                        "**Check key numbers twice.** Compare price, supply and locked value on a second tool such as CoinGecko or DefiLlama.",
                        "**Ask for the opposite case.** For example: “What are the strongest reasons this could be a bad idea?”",
                        "**Keep secrets out.** Never paste your seed phrase, private keys or exchange passwords into any AI tool or chat.",
                        "**Do not trust promises.** Be careful with any tool or channel that sells signals or sure profit. No tool can promise that.",
                    ]),
                    ("h", "Choosing a tool"),
                    ("p", "Start with the tool that fits your question. Use a research assistant for background on a project. Use a sentiment tool to see what people discuss. Use an on-chain tool to see what wallets did. Try free plans first. Check each official site for current prices."),
                ],
            },
        },
    },
}


# Дополнительные гиды живут в отдельных файлах, чтобы этот не разрастался.
from guides_more_a import GUIDES_A  # noqa: E402
from guides_more_b import GUIDES_B  # noqa: E402

GUIDES.update(GUIDES_A)
GUIDES.update(GUIDES_B)

from guides_more_c import GUIDES_C  # noqa: E402
from guides_more_d import GUIDES_D  # noqa: E402

GUIDES.update(GUIDES_C)
GUIDES.update(GUIDES_D)

from guides_more_e import GUIDES_E  # noqa: E402

GUIDES.update(GUIDES_E)

from guides_more_f import GUIDES_F  # noqa: E402
from guides_more_g import GUIDES_G  # noqa: E402
from guides_more_h import GUIDES_H  # noqa: E402

GUIDES.update(GUIDES_F)
GUIDES.update(GUIDES_G)
GUIDES.update(GUIDES_H)
from guides_more_i import GUIDES_I  # noqa: E402

GUIDES.update(GUIDES_I)
from guides_more_j import GUIDES_J  # noqa: E402

GUIDES.update(GUIDES_J)
from guides_more_k import GUIDES_K  # noqa: E402

GUIDES.update(GUIDES_K)

# Темы разделов сайта: какой гид к какому разделу относится (используют сайт и бот).
SECTION_GUIDES = {
    "safety": [
        "token-check-checklist", "check-token-scams", "fake-support-account-takeover", "long-con-investment-scams",
        "wallets-and-seed-phrase", "wrong-network-transfers", "fake-airdrops-trap-tokens", "stablecoins-depeg-risk",
        "why-aml-check",
    ],
    "tools": ["start-here", "ai-tools-crypto-research", "on-chain-data-basics", "track-whale-wallets"],
    "money": ["buy-crypto-safely", "send-money-home-stablecoins", "india-crypto-guide", "turkey-crypto-guide"],
    "earn": [
        "airdrops-retrodrops-explained", "join-airdrops-safely", "token-sales-launchpads",
        "liquidity-pools-defi", "before-you-join-checklist",
    ],
}

# Simple English для гидов раздела «Заработок и DeFi».
from guides_simple_earn import SIMPLE_EARN  # noqa: E402

for _slug, _d in SIMPLE_EARN.items():
    GUIDES[_slug]["lang"]["simple"] = _d["lang"]
    GUIDES[_slug]["short"]["simple"] = _d["short"]

from i18n_extend import extend as _extend  # noqa: E402

_extend(GUIDE_UI)
_extend(GUIDES)
