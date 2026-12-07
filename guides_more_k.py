"""Местные гиды: Индия и Турция. Только английский текст; остальные языки добавляет i18n_extend."""

GUIDES_K = {
    "india-crypto-guide": {
        "tools": ["koinx", "publicaml", "chainabuse"],
        "short": {"en": "🇮🇳 Crypto in India: tax, UPI and scams"},
        "lang": {"en": {
            "title": "Crypto in India: tax basics, UPI and P2P safety, and local scams",
            "description": "A plain guide for people in India: how crypto gains are taxed, how to use UPI and P2P safely, and the scams to watch for. General information only.",
            "intro": "Crypto is legal to hold and trade in India, but the rules on tax and anti-money-laundering are strict, and banks can be cautious. This is general information, not tax or legal advice. Rules change, so check the latest with a chartered accountant.",
            "blocks": [
                ("h", "Check the platform first"),
                ("ul", [
                    "Platforms that serve Indian users must register with the financial intelligence unit (FIU-IND) under anti-money-laundering rules. Ask the platform for its registration and look for recent news before you deposit.",
                    "Our exchange list shows platforms that were named as registered in a government list from March 2026. It is a starting point, not a safety guarantee.",
                    "In 2025 and 2026 several Indian platforms had hacks, outages, banking problems or paused withdrawals. Check the current status before you move money, and do not keep more on an exchange than you need.",
                ]),
                ("h", "Tax basics (general information)"),
                ("ul", [
                    "Gains from selling or transferring crypto (called virtual digital assets) are taxed at a flat 30% plus cess. There is no lower rate for holding longer.",
                    "Only the cost of buying the asset can be deducted. Fees and other costs cannot.",
                    "A loss on one coin cannot be set off against gains on another coin or other income, and it cannot be carried forward.",
                    "A 1% tax is deducted at source (TDS) on transfers above set limits. It is a credit against your tax, not the final bill. On P2P trades the buyer is responsible for deducting it.",
                    "Gains are reported in a separate schedule of the income tax return. Keep a record of every trade: date, amount, price and fees.",
                    "From April 2026 the Income-tax Act 2025 replaced the older law. As far as we know the main crypto rules stayed the same, but the section numbers changed. Check with a professional.",
                ]),
                ("h", "UPI and P2P safety"),
                ("ul", [
                    "If money you receive in your bank account is linked to a fraud, police can freeze the whole account, even if you did not know. Unfreezing can take months.",
                    "Only trade with verified users, and only when the name on the payment matches the name on the platform. Never accept money from a third person.",
                    "Use the platform's escrow and chat. Never move the deal to WhatsApp or Telegram.",
                    "Send or accept a small test amount first, and keep screenshots and bank statements.",
                    "Some banks block or question payments to crypto platforms. If this happens, do not look for a \"workaround\" from a stranger.",
                ]),
                ("h", "Scams common in India"),
                ("ul", [
                    "Fake exchange apps and websites that copy a real brand. They let you withdraw a small amount, then ask for \"tax\" or a \"security deposit\" to release more.",
                    "WhatsApp or Telegram \"investment advisers\" and groups with fake profit screenshots.",
                    "Telegram \"tasks\" and work-from-home offers that pay you in crypto, then ask you to deposit.",
                    "\"Recovery agents\" who contact people who already lost money and ask for a fee or your ID.",
                    "Calls or messages pretending to be a platform, the police or a tax officer.",
                ]),
                ("h", "What to do next"),
                ("p", "Before you trust any offer, paste it into our Red Flag Checker in the bot (send /scam). Before you buy a token, run the Token check. If you receive funds from an unknown address, read our guide about checking AML risk."),
            ],
        }},
    },
    "turkey-crypto-guide": {
        "tools": ["spklists", "publicaml", "chainabuse"],
        "short": {"en": "🇹🇷 Crypto in Türkiye: licences and risks"},
        "lang": {"en": {
            "title": "Crypto in Türkiye: SPK licensing, local limits and scams",
            "description": "A plain guide for people in Türkiye: what the SPK licensing situation means, how to check a platform, and the local scams to watch for. General information only.",
            "intro": "Crypto trading is allowed in Türkiye, but platforms are now under the Capital Markets Board (SPK). The situation is still changing. This is general information, not legal or tax advice. Always check the latest on the official SPK website.",
            "blocks": [
                ("h", "What the licensing situation means"),
                ("ul", [
                    "Since Law 7518 (in force July 2024), crypto platforms must get permission from the SPK.",
                    "As of late 2026, the SPK lists platforms that are still operating on a provisional list. The SPK says being on this list is not an authorisation. So far, only a few custody permits have been given, to banks.",
                    "Be careful with any platform that says it is \"fully SPK licensed\". Check the SPK lists yourself.",
                    "Some platforms have been moved to a liquidation list, restricted to existing customers, or closed. A platform being big today does not mean it will be there next year.",
                ]),
                ("h", "How to check a platform"),
                ("ol", [
                    "Open spk.gov.tr yourself and find the crypto asset service providers section.",
                    "Search the exact name in the list of platforms in operation and in the list of platforms in liquidation.",
                    "Look for recent news about hacks, withdrawal pauses or investigations.",
                    "Check that the website address is exactly the official one. Fake sites copy real names.",
                    "Start with a small amount and test a withdrawal before you deposit more.",
                ]),
                ("h", "Good habits with local platforms"),
                ("ul", [
                    "Do not keep all your money on one exchange. Even large platforms can have security incidents: in late 2026 a major global exchange reported a big theft, and its Turkish arm paused crypto withdrawals as a precaution.",
                    "Reports say platforms may hold new deposits or first withdrawals for a time, and may cap daily or monthly stablecoin withdrawals. These limits can change, so read the platform's current rules.",
                    "Paying for goods and services with crypto is banned by the central bank.",
                    "A proposed tax on crypto transactions was dropped from a bill in March 2026, but officials said it may come back. Check with a tax professional.",
                ]),
                ("h", "Scams common in Türkiye"),
                ("ul", [
                    "Closed Telegram or WhatsApp \"signal\" and account-management groups with fake profit screenshots and fake reviews.",
                    "Small early payouts, then bigger deposits, then the account disappears.",
                    "Fake \"SPK licensed\" claims and fake fund or brokerage pitches that use real company names.",
                    "Sites copying real exchanges. Open exchanges only from addresses you typed yourself.",
                ]),
                ("h", "What to do next"),
                ("p", "Before you trust any offer, paste it into our Red Flag Checker in the bot (send /scam). Before you buy a token, run the Token check. If you receive funds from an unknown address, read our guide about checking AML risk."),
            ],
        }},
    },
}
