# -*- coding: utf-8 -*-
"""SVG-схемы движения актива и денег для секции «Договоры».

Извлечены из макета sarakhsi-site.html. Геометрия у всех языков одна, меняются
только подписи: TEMPLATES хранит разметку с плейсхолдерами, LABELS — тексты.
Готовые схемы попадают в extra.scheme языковым словарём {"ru": …, "en": …},
который на выдаче разрешает resolve_i18n. Правятся через админку.
"""

from app.deps import SUPPORTED_LANGS

TEMPLATES = {
    "murabaha": '<svg viewBox="0 0 420 250" fill="none"> <rect x="10" y="20" width="115" height="56" rx="12" fill="#0B2E22"/><text x="67" y="53" text-anchor="middle" fill="#E4C56A" font-size="14" font-family="Inter,sans-serif">{supplier}</text> <rect x="152" y="97" width="115" height="56" rx="12" fill="#12503A"/><text x="209" y="130" text-anchor="middle" fill="#fff" font-size="14" font-family="Inter,sans-serif">{bank}</text> <rect x="295" y="20" width="115" height="56" rx="12" fill="#0B2E22"/><text x="352" y="53" text-anchor="middle" fill="#E4C56A" font-size="14" font-family="Inter,sans-serif">{client}</text> <path d="M125 55 Q 175 55 195 97" stroke="#C9A227" stroke-width="2" marker-end="url(#ar)"/> <path d="M225 97 Q 250 55 295 55" stroke="#C9A227" stroke-width="2" marker-end="url(#ar)"/> <path d="M352 76 L352 200 L209 200 L209 158" stroke="#1B7A57" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#ar2)"/> <text x="128" y="88" fill="#6B7C74" font-size="11.5" font-family="Inter,sans-serif">{step1}</text> <text x="243" y="88" fill="#6B7C74" font-size="11.5" font-family="Inter,sans-serif">{step2}</text> <text x="216" y="218" fill="#6B7C74" font-size="11.5" font-family="Inter,sans-serif">{step3}</text>  </svg>',
    "ijara": '<svg viewBox="0 0 420 250" fill="none"> <rect x="30" y="90" width="130" height="62" rx="12" fill="#12503A"/><text x="95" y="127" text-anchor="middle" fill="#fff" font-size="14" font-family="Inter,sans-serif">{bank}</text> <rect x="262" y="90" width="130" height="62" rx="12" fill="#0B2E22"/><text x="327" y="127" text-anchor="middle" fill="#E4C56A" font-size="14" font-family="Inter,sans-serif">{client}</text> <path d="M160 108 L258 108" stroke="#C9A227" stroke-width="2" marker-end="url(#ar)"/> <path d="M258 138 L164 138" stroke="#1B7A57" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#ar2)"/> <text x="209" y="98" text-anchor="middle" fill="#6B7C74" font-size="11.5" font-family="Inter,sans-serif">{use}</text> <text x="209" y="160" text-anchor="middle" fill="#6B7C74" font-size="11.5" font-family="Inter,sans-serif">{rent}</text> <rect x="140" y="196" width="140" height="38" rx="10" fill="#EFE8D9" stroke="#C9A227"/><text x="210" y="220" text-anchor="middle" fill="#12503A" font-size="12" font-family="Inter,sans-serif">{buyout}</text> <path d="M210 196 L210 156" stroke="#C9A227" stroke-width="1.6" stroke-dasharray="4 4"/> <text x="210" y="52" text-anchor="middle" fill="#0B2E22" font-size="13" font-family="Inter,sans-serif">{note}</text> </svg>',
    "mudaraba": '<svg viewBox="0 0 420 250" fill="none"> <rect x="14" y="30" width="128" height="58" rx="12" fill="#0B2E22"/><text x="78" y="57" text-anchor="middle" fill="#E4C56A" font-size="13" font-family="Inter,sans-serif">{rabb}</text><text x="78" y="74" text-anchor="middle" fill="#5FA98A" font-size="11" font-family="Inter,sans-serif">{capital}</text> <rect x="278" y="30" width="128" height="58" rx="12" fill="#12503A"/><text x="342" y="57" text-anchor="middle" fill="#fff" font-size="13" font-family="Inter,sans-serif">{mudarib}</text><text x="342" y="74" text-anchor="middle" fill="#E4C56A" font-size="11" font-family="Inter,sans-serif">{mgmt}</text> <rect x="130" y="130" width="160" height="56" rx="12" fill="#EFE8D9" stroke="#C9A227"/><text x="210" y="163" text-anchor="middle" fill="#0B2E22" font-size="14" font-family="Inter,sans-serif">{project}</text> <path d="M78 88 L150 130" stroke="#C9A227" stroke-width="2" marker-end="url(#ar)"/> <path d="M342 88 L270 130" stroke="#C9A227" stroke-width="2" marker-end="url(#ar)"/> <path d="M175 186 L78 218 L78 96" stroke="#1B7A57" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#ar2)"/> <path d="M245 186 L342 218 L342 96" stroke="#1B7A57" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#ar2)"/> <text x="210" y="236" text-anchor="middle" fill="#6B7C74" font-size="11.5" font-family="Inter,sans-serif">{split}</text> </svg>',
    "wakala": '<svg viewBox="0 0 420 250" fill="none"> <rect x="20" y="96" width="126" height="58" rx="12" fill="#0B2E22"/><text x="83" y="130" text-anchor="middle" fill="#E4C56A" font-size="13.5" font-family="Inter,sans-serif">{principal}</text> <rect x="150" y="96" width="120" height="58" rx="12" fill="#12503A"/><text x="210" y="130" text-anchor="middle" fill="#fff" font-size="13.5" font-family="Inter,sans-serif">{agent}</text> <rect x="276" y="96" width="126" height="58" rx="12" fill="#EFE8D9" stroke="#C9A227"/><text x="339" y="130" text-anchor="middle" fill="#0B2E22" font-size="13.5" font-family="Inter,sans-serif">{invest}</text> <path d="M146 112 L146 112 L150 112" stroke="#C9A227"/> <path d="M146 114 L148 114" stroke="#C9A227"/> <path d="M146 118 L148 118" stroke="#C9A227"/> <path d="M146 116 L150 116" stroke="#C9A227" stroke-width="2" marker-end="url(#ar)"/> <path d="M270 116 L274 116" stroke="#C9A227" stroke-width="2" marker-end="url(#ar)"/> <path d="M339 154 L339 206 L83 206 L83 158" stroke="#1B7A57" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#ar2)"/> <text x="210" y="224" text-anchor="middle" fill="#6B7C74" font-size="11.5" font-family="Inter,sans-serif">{income}</text> <text x="210" y="72" text-anchor="middle" fill="#0B2E22" font-size="13" font-family="Inter,sans-serif">{mandate}</text> </svg>',
    "sukuk": '<svg viewBox="0 0 420 250" fill="none"> <rect x="16" y="98" width="112" height="56" rx="12" fill="#0B2E22"/><text x="72" y="131" text-anchor="middle" fill="#E4C56A" font-size="13" font-family="Inter,sans-serif">{investors}</text> <rect x="154" y="98" width="112" height="56" rx="12" fill="#12503A"/><text x="210" y="124" text-anchor="middle" fill="#fff" font-size="12.5" font-family="Inter,sans-serif">SPV</text><text x="210" y="141" text-anchor="middle" fill="#E4C56A" font-size="10.5" font-family="Inter,sans-serif">{issuer}</text> <rect x="292" y="98" width="112" height="56" rx="12" fill="#EFE8D9" stroke="#C9A227"/><text x="348" y="131" text-anchor="middle" fill="#0B2E22" font-size="13" font-family="Inter,sans-serif">{asset}</text> <path d="M128 112 L150 112" stroke="#C9A227" stroke-width="2" marker-end="url(#ar)"/> <path d="M266 112 L288 112" stroke="#C9A227" stroke-width="2" marker-end="url(#ar)"/> <path d="M288 140 L270 140" stroke="#1B7A57" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#ar2)"/> <path d="M150 140 L132 140" stroke="#1B7A57" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#ar2)"/> <text x="210" y="72" text-anchor="middle" fill="#0B2E22" font-size="12.5" font-family="Inter,sans-serif">{flow}</text> <text x="210" y="196" text-anchor="middle" fill="#6B7C74" font-size="11.5" font-family="Inter,sans-serif">{payout}</text> <rect x="120" y="212" width="180" height="30" rx="9" fill="none" stroke="#C9A227" stroke-dasharray="5 4"/><text x="210" y="232" text-anchor="middle" fill="#12503A" font-size="11.5" font-family="Inter,sans-serif">{opinion}</text> </svg>',
}

LABELS: dict[str, dict[str, dict[str, str]]] = {
    "ru": {
        "murabaha": {
            "supplier": "Поставщик", "bank": "Банк", "client": "Клиент",
            "step1": "1. покупка актива", "step2": "2. перепродажа",
            "step3": "3. рассрочка: себестоимость + наценка",
        },
        "ijara": {
            "bank": "Банк · собственник", "client": "Клиент · арендатор",
            "use": "право пользования", "rent": "арендная плата",
            "buyout": "выкуп в конце срока",
            "note": "Актив остаётся в собственности банка",
        },
        "mudaraba": {
            "rabb": "Рабб аль-маль", "capital": "капитал 100%",
            "mudarib": "Мудариб", "mgmt": "управление", "project": "Проект",
            "split": "прибыль делится в пропорции, напр. 70 / 30",
        },
        "wakala": {
            "principal": "Принципал", "agent": "Агент", "invest": "Инвестиции",
            "income": "доход принципала за вычетом вознаграждения агента",
            "mandate": "Поручение + вознаграждение (fee)",
        },
        "sukuk": {
            "investors": "Инвесторы", "issuer": "эмитент сукук",
            "asset": "Актив / проект",
            "flow": "средства инвесторов → финансирование актива",
            "payout": "доход от актива распределяется держателям сертификатов",
            "opinion": "заключение шариатского совета",
        },
    },
    "en": {
        "murabaha": {
            "supplier": "Supplier", "bank": "Bank", "client": "Client",
            "step1": "1. asset purchase", "step2": "2. resale",
            "step3": "3. instalments: cost + mark-up",
        },
        "ijara": {
            "bank": "Bank · owner", "client": "Client · lessee",
            "use": "right of use", "rent": "rent",
            "buyout": "buyout at end of term",
            "note": "The asset stays in the bank's ownership",
        },
        "mudaraba": {
            "rabb": "Rabb al-mal", "capital": "capital 100%",
            "mudarib": "Mudarib", "mgmt": "management", "project": "Project",
            "split": "profit shared in a set ratio, e.g. 70 / 30",
        },
        "wakala": {
            "principal": "Principal", "agent": "Agent", "invest": "Investments",
            "income": "principal's income net of the agent's fee",
            "mandate": "Mandate + fee",
        },
        "sukuk": {
            "investors": "Investors", "issuer": "sukuk issuer",
            "asset": "Asset / project",
            "flow": "investor funds → asset financing",
            "payout": "asset income is distributed to certificate holders",
            "opinion": "Shariah board opinion",
        },
    },
    "ar": {
        "murabaha": {
            "supplier": "المورّد", "bank": "البنك", "client": "العميل",
            "step1": "1. شراء الأصل", "step2": "2. إعادة البيع",
            "step3": "3. أقساط: التكلفة + هامش الربح",
        },
        "ijara": {
            "bank": "البنك · المالك", "client": "العميل · المستأجر",
            "use": "حق الانتفاع", "rent": "أجرة الإيجار",
            "buyout": "التملك في نهاية المدة",
            "note": "يبقى الأصل في ملكية البنك",
        },
        "mudaraba": {
            "rabb": "رب المال", "capital": "رأس المال 100%",
            "mudarib": "المضارب", "mgmt": "الإدارة", "project": "المشروع",
            "split": "يُقسَّم الربح بنسبة متفق عليها، مثلاً 70 / 30",
        },
        "wakala": {
            "principal": "الموكِّل", "agent": "الوكيل", "invest": "الاستثمارات",
            "income": "دخل الموكِّل بعد خصم أجرة الوكيل",
            "mandate": "التوكيل + الأجرة",
        },
        "sukuk": {
            "investors": "المستثمرون", "issuer": "مُصدِر الصكوك",
            "asset": "الأصل / المشروع",
            "flow": "أموال المستثمرين ← تمويل الأصل",
            "payout": "يُوزَّع دخل الأصل على حملة الصكوك",
            "opinion": "الرأي الشرعي للهيئة",
        },
    },
    "ky": {
        "murabaha": {
            "supplier": "Жеткирүүчү", "bank": "Банк", "client": "Кардар",
            "step1": "1. активди сатып алуу", "step2": "2. кайра сатуу",
            "step3": "3. бөлүп төлөө: өздүк наркы + үстөк",
        },
        "ijara": {
            "bank": "Банк · ээси", "client": "Кардар · ижарачы",
            "use": "пайдалануу укугу", "rent": "ижара акысы",
            "buyout": "мөөнөт аягында сатып алуу",
            "note": "Актив банктын менчигинде калат",
        },
        "mudaraba": {
            "rabb": "Рабб аль-маль", "capital": "капитал 100%",
            "mudarib": "Мудариб", "mgmt": "башкаруу", "project": "Долбоор",
            "split": "пайда келишилген катышта бөлүнөт, мис. 70 / 30",
        },
        "wakala": {
            "principal": "Принципал", "agent": "Агент", "invest": "Инвестициялар",
            "income": "агенттин сыйакысы кемитилген принципалдын кирешеси",
            "mandate": "Тапшырма + сыйакы",
        },
        "sukuk": {
            "investors": "Инвесторлор", "issuer": "сукук эмитенти",
            "asset": "Актив / долбоор",
            "flow": "инвесторлордун каражаты → активди каржылоо",
            "payout": "активден түшкөн киреше сертификат ээлерине бөлүштүрүлөт",
            "opinion": "шариат кеңешинин корутундусу",
        },
    },
}

CAPTIONS = {
    "murabaha": "Движение актива — золотым, денежный поток — зелёным",
    "ijara": "Иджара мунтахия биттамлик — аренда с последующим выкупом",
    "mudaraba": "Убыток по капиталу несёт инвестор, управляющий теряет труд",
    "wakala": "Агент действует строго в пределах письменного поручения",
    "sukuk": "Доход держателя привязан к активу, а не к номиналу",
}

#: slug -> {"svg": {язык: разметка}, "caption": русская подпись}.
#: Подписи на других языках приходят из translations/<lang>.json.
SCHEMES = {
    slug: {
        "svg": {
            lang: template.format(**LABELS[lang][slug])
            for lang in SUPPORTED_LANGS
        },
        "caption": CAPTIONS[slug],
    }
    for slug, template in TEMPLATES.items()
}
