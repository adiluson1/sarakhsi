# -*- coding: utf-8 -*-
"""Исходные данные сайта — точная копия содержимого макета sarakhsi-site.html.

Всё, что здесь перечислено, после сидирования правится через админку:
    SETTINGS  -> таблица site_settings  (одиночные строки: заголовки, кнопки, контакты)
    CONTENT   -> таблица content_items  (списочные блоки: статистика, договоры, FAQ…)
    SERVICES / ARTICLES / TESTIMONIALS -> одноимённые таблицы

Русский текст живёт прямо здесь. Остальные языки — в translations/<lang>.json,
они накладываются на эти же записи в конце модуля (см. app.i18n_overlay).
"""

from datetime import datetime, timezone

from app.i18n_overlay import apply_translations
from app.seed_schemes import SCHEMES


def _dt(y: int, m: int, d: int) -> datetime:
    return datetime(y, m, d, tzinfo=timezone.utc)


# ---------------------------------------------------------------- SETTINGS

def S(key, group, order, ru, en=None, kind="text", note=None):
    return {
        "key": key, "group": group, "order": order, "kind": kind, "note": note,
        "value_ru": ru, "value_en": en, "value_ar": None,
    }


SETTINGS = [
    # --- бренд ---
    S("brand.name", "brand", 10, "Сарахси", "Sarakhsi"),
    S("brand.name_full", "brand", 20, "Сарахси Эдвайзори", "Sarakhsi Advisory"),
    S("brand.sub", "brand", 30, "Islamic Finance Advisory", "Islamic Finance Advisory"),
    S("brand.legal", "brand", 40, "ОсОО «Сарахси Эдвайзори»", "LLC «Sarakhsi Advisory»"),
    S("brand.legal_en", "brand", 50,
      "LLC «Sarakhsi Islamic Finance and Legal Advisory»",
      "LLC «Sarakhsi Islamic Finance and Legal Advisory»"),

    # --- SEO ---
    S("seo.title", "seo", 10,
      "Сарахси Эдвайзори — юридические услуги в сфере исламских финансов",
      "Sarakhsi Advisory — Islamic finance and legal advisory"),
    S("seo.description", "seo", 20,
      "ОсОО «Сарахси Эдвайзори» / Sarakhsi Islamic Finance and Legal Advisory — "
      "шариатское соответствие, структурирование договоров мурабаха, иджара, мудараба, "
      "вакаля, сукук. Кыргызстан и СНГ.",
      "Shariah compliance, murabaha, ijara, mudaraba, wakala and sukuk structuring. "
      "Kyrgyzstan and the CIS.", kind="textarea"),

    # --- кнопки и общие подписи ---
    S("cta.consult", "cta", 10, "Получить консультацию", "Request a consultation"),
    S("cta.whatsapp", "cta", 20, "WhatsApp", "WhatsApp"),
    S("cta.whatsapp_full", "cta", 30, "Написать в WhatsApp", "Message us on WhatsApp"),
    S("common.more", "cta", 40, "Подробнее", "Learn more"),
    S("common.read", "cta", 50, "Читать", "Read"),
    S("common.menu", "cta", 60, "Меню", "Menu"),
    S("common.top", "cta", 70, "Наверх", "Back to top"),

    # --- герой ---
    S("hero.badge", "hero", 10, "Кыргызстан · СНГ · Соответствие AAOIFI",
      "Kyrgyzstan · CIS · AAOIFI compliant"),
    S("hero.title_line1", "hero", 20, "Юридические услуги", "Legal services"),
    S("hero.title_line2", "hero", 30, "в сфере", "in"),
    S("hero.title_accent", "hero", 40, "исламских финансов", "Islamic finance"),
    S("hero.subtitle", "hero", 50, "LLC «Sarakhsi Islamic Finance and Legal Advisory»",
      "LLC «Sarakhsi Islamic Finance and Legal Advisory»"),
    S("hero.lead", "hero", 60,
      "Структурируем сделки и продукты, которые выдерживают проверку и шариатского совета, "
      "и регулятора. От экспертизы договора мурабаха до создания и аудита исламского фонда.",
      "We structure transactions and products that satisfy both the Shariah board and the "
      "regulator — from murabaha contract review to setting up and auditing an Islamic fund.",
      kind="textarea"),
    S("hero.scroll", "hero", 70, "Листайте", "Scroll"),
    S("hero.emblem_letter", "hero", 80, "ح", "ح",
      note="Буква в центре эмблемы на первом экране"),

    # --- секции ---
    S("services.eyebrow", "services", 10, "Направления практики", "Practice areas"),
    S("services.title", "services", 20, "Семь направлений —\nот заключения до аудита",
      "Seven practice areas —\nfrom opinion to audit", kind="textarea"),
    S("services.lead", "services", 30,
      "Работаем на всём жизненном цикле исламского финансового продукта: проверка "
      "соответствия, структура сделки, документация, запуск, последующий шариатский аудит.",
      "We cover the whole life cycle of an Islamic financial product: compliance review, "
      "deal structure, documentation, launch and ongoing Shariah audit.", kind="textarea"),

    S("why.eyebrow", "why", 10, "Почему исламские финансы", "Why Islamic finance"),
    S("why.title", "why", 20, "Финансирование,\nпривязанное к реальному активу",
      "Financing tied\nto a real asset", kind="textarea"),
    S("why.lead", "why", 30,
      "Исламская модель запрещает не прибыль, а извлечение дохода из времени и "
      "неопределённости. Отсюда — иная архитектура сделки: банк входит в актив, делит риск "
      "и получает вознаграждение за реальную экономическую функцию.",
      "The Islamic model prohibits income from time and uncertainty, not profit itself. "
      "Hence a different deal architecture: the bank enters the asset, shares the risk and "
      "is rewarded for a real economic function.", kind="textarea"),
    S("why.cta", "why", 40, "Как это работает на договорах", "See how it works in contracts"),

    S("contracts.eyebrow", "contracts", 10, "Механика договоров", "How the contracts work"),
    S("contracts.title", "contracts", 20, "Пять контрактов,\nна которых держится практика",
      "Five contracts\nthat carry the practice", kind="textarea"),
    S("contracts.lead", "contracts", 30,
      "Выберите договор — покажем схему движения актива и денег, ключевые условия и типичные "
      "ошибки, из-за которых сделка теряет шариатское соответствие.",
      "Pick a contract — we show the flow of asset and cash, the key terms and the typical "
      "mistakes that break Shariah compliance.", kind="textarea"),

    S("about.eyebrow", "about", 10, "О компании", "About us"),
    S("about.title", "about", 20, "Юристы и шариатские\nконсультанты в одной команде",
      "Lawyers and Shariah\nscholars in one team", kind="textarea"),
    S("about.lead", "about", 30,
      "ОсОО «Сарахси Эдвайзори» названо в честь Шамс аль-Аиммы ас-Сарахси — автора "
      "«Аль-Мабсут», одного из фундаментальных трудов по мусульманскому праву сделок. "
      "Мы соединяем классическую фикховую традицию с требованиями современного регулирования.",
      "The firm is named after Shams al-A'imma al-Sarakhsi, author of Al-Mabsut, one of the "
      "foundational works on Islamic transaction law. We combine the classical fiqh tradition "
      "with modern regulatory requirements.", kind="textarea"),

    S("team.eyebrow", "team", 10, "Команда и шариатский совет", "Team and Shariah board"),
    S("team.title", "team", 20, "Люди, которые\nподписывают заключения",
      "The people who\nsign the opinions", kind="textarea"),
    S("team.lead", "team", 30,
      "Шариатский совет фирмы утверждает каждое заключение. Состав, квалификация и "
      "специализация — публичны: это базовое требование доверия в исламских финансах.",
      "The firm's Shariah board approves every opinion. Its composition and qualifications "
      "are public — a basic trust requirement in Islamic finance.", kind="textarea"),

    S("cases.eyebrow", "cases", 10, "Кейсы практики", "Case studies"),
    S("cases.title", "cases", 20, "Задача — структура — результат",
      "Problem — structure — outcome"),
    S("cases.lead", "cases", 30,
      "Клиенты и суммы не раскрываются по соглашениям о конфиденциальности. Показываем суть "
      "задачи и найденное решение.",
      "Clients and amounts are covered by confidentiality. We show the problem and the "
      "solution.", kind="textarea"),

    S("testimonials.eyebrow", "testimonials", 10, "Отзывы клиентов", "Client feedback"),

    S("blog.eyebrow", "blog", 10, "Аналитика", "Insights"),
    S("blog.title", "blog", 20, "Разборы, регуляторика,\nпрактика региона",
      "Analysis, regulation,\nregional practice", kind="textarea"),
    S("blog.cta_all", "blog", 30, "Все материалы", "All insights"),
    S("blog.empty", "blog", 40, "Материалы скоро появятся.", "Insights are coming soon."),
    S("blog.back", "blog", 50, "← Все материалы", "← All insights"),
    S("blog.min", "blog", 60, "мин", "min", note="Сокращение «минут чтения» в карточке статьи"),

    S("library.eyebrow", "library", 10, "Библиотека", "Library"),
    S("library.title", "library", 20, "Книги и материалы\nдля скачивания",
      "Books and materials\nto download", kind="textarea"),
    S("library.lead", "library", 30,
      "Пособия, методические материалы и разборы стандартов — свободно и без регистрации.",
      "Handbooks, methodological materials and standard reviews — free, no sign-up required.",
      kind="textarea"),
    S("library.empty", "library", 40, "Книги скоро появятся.", "Books are coming soon."),
    S("library.download", "library", 50, "Скачать", "Download"),
    S("library.pages", "library", 60, "с.", "pp.", note="Сокращение «страниц» в карточке книги"),
    S("library.mb", "library", 70, "МБ", "MB", note="Единица размера файла"),
    S("library.kb", "library", 80, "КБ", "KB", note="Единица размера файла меньше мегабайта"),
    S("library.cta_all", "library", 90, "Все книги", "All books"),

    S("podcasts.eyebrow", "podcasts", 10, "Подкасты", "Podcasts"),
    S("podcasts.title", "podcasts", 20, "Разговоры об исламских\nфинансах и праве",
      "Conversations on Islamic\nfinance and law", kind="textarea"),
    S("podcasts.lead", "podcasts", 30,
      "Выпуски можно слушать прямо на странице или скачать и послушать позже.",
      "Listen to episodes right on this page or download them for later.", kind="textarea"),
    S("podcasts.empty", "podcasts", 40, "Выпуски скоро появятся.", "Episodes are coming soon."),
    S("podcasts.download", "podcasts", 50, "Скачать", "Download"),
    S("podcasts.episode", "podcasts", 60, "Выпуск", "Episode"),
    S("podcasts.min", "podcasts", 70, "мин", "min", note="Сокращение «минут» в карточке выпуска"),
    S("podcasts.cta_all", "podcasts", 80, "Все выпуски", "All episodes"),

    # Блок на главной, ведущий в библиотеку и в подкасты.
    S("materials.eyebrow", "materials", 10, "Материалы", "Materials"),
    S("materials.title", "materials", 20, "Что почитать\nи что послушать",
      "Something to read,\nsomething to hear", kind="textarea"),
    S("materials.lead", "materials", 30,
      "Пособия и разборы стандартов скачиваются свободно, выпуски подкаста слушаются прямо на сайте.",
      "Handbooks and standard reviews are free to download; podcast episodes play right here.", kind="textarea"),

    S("faq.eyebrow", "faq", 10, "Частые вопросы", "FAQ"),
    S("faq.title", "faq", 20, "Что обычно спрашивают\nперед началом работы",
      "What clients usually ask\nbefore we start", kind="textarea"),

    S("contacts.eyebrow", "contacts", 10, "Контакты", "Contact"),
    S("contacts.title", "contacts", 20, "Опишите задачу —\nответим в течение суток",
      "Describe your case —\nwe reply within a day", kind="textarea"),
    S("contacts.lead", "contacts", 30,
      "Первая консультация по сути обращения — бесплатно. Если задача не наша, честно скажем "
      "об этом и подскажем, к кому обратиться.",
      "The first consultation on the substance of your case is free. If it is not our area, "
      "we will say so and point you elsewhere.", kind="textarea"),
    S("contacts.map_note", "contacts", 40,
      "Здесь будет карта Google", "Google map goes here"),
    S("contacts.map_hint", "contacts", 50,
      "подключается iframe на этапе интеграции", "embed the iframe at integration stage"),
    S("contacts.map_embed", "contacts", 60, "", "", kind="raw",
      note="URL для <iframe src> карты Google. Пусто — показывается заглушка."),

    # --- контактные данные ---
    S("contact.phone", "contact", 10, "+996 (700) 00-00-00", "+996 (700) 00-00-00"),
    S("contact.phone_href", "contact", 20, "tel:+996700000000", "tel:+996700000000", kind="url"),
    S("contact.email", "contact", 30, "info@sarakhsi.kg", "info@sarakhsi.kg"),
    S("contact.address", "contact", 40, "г. Бишкек, ул. Примерная, 1",
      "Bishkek, Primernaya st. 1"),
    S("contact.whatsapp_url", "contact", 50, "https://wa.me/996700000000",
      "https://wa.me/996700000000", kind="url"),
    S("contact.telegram_url", "contact", 60, "https://t.me/", "https://t.me/", kind="url"),
    S("contact.linkedin_url", "contact", 70, "#", "#", kind="url"),

    # --- полоса CTA ---
    S("band.title", "band", 10, "Не уверены, соответствует ли\nваш продукт шариату?",
      "Not sure your product\nis Shariah compliant?", kind="textarea"),
    S("band.text", "band", 20,
      "Пришлите договор — в течение трёх рабочих дней вернём короткое заключение с перечнем "
      "рисков и вариантами их устранения.",
      "Send us the contract — within three business days you get a short opinion listing the "
      "risks and the ways to fix them.", kind="textarea"),
    S("band.cta", "band", 30, "Отправить договор на оценку", "Send a contract for review"),

    # --- форма ---
    S("form.name", "form", 10, "Имя", "Name"),
    S("form.name_ph", "form", 20, "Как к вам обращаться", "How should we address you"),
    S("form.phone", "form", 30, "Телефон", "Phone"),
    S("form.phone_ph", "form", 40, "+996 ___ ___ ___", "+996 ___ ___ ___"),
    S("form.email", "form", 50, "E-mail", "E-mail"),
    S("form.email_ph", "form", 60, "name@company.kg", "name@company.kg"),
    S("form.topic", "form", 70, "Направление", "Practice area"),
    S("form.message", "form", 80, "Задача", "Your case"),
    S("form.message_ph", "form", 90,
      "Коротко опишите ситуацию: какой продукт, на каком этапе, какой срок",
      "Briefly: what product, at what stage, what deadline"),
    S("form.submit", "form", 100, "Отправить заявку", "Send request"),
    S("form.note", "form", 110,
      "Нажимая кнопку, вы соглашаетесь с политикой обработки персональных данных",
      "By submitting you agree to our privacy policy"),
    S("form.success_title", "form", 120, "Заявка отправлена", "Request sent"),
    S("form.success_text", "form", 130,
      "Свяжемся с вами в течение одного рабочего дня. Если вопрос срочный — напишите в WhatsApp.",
      "We will get back to you within one business day. If it is urgent, message us on WhatsApp.",
      kind="textarea"),
    S("form.error_required", "form", 140, "Заполните имя и телефон",
      "Please fill in your name and phone"),
    S("form.error_send", "form", 150,
      "Не удалось отправить. Попробуйте ещё раз или напишите в WhatsApp.",
      "Could not send. Please try again or message us on WhatsApp."),

    # --- футер ---
    S("footer.about", "footer", 10,
      "ОсОО «Сарахси Эдвайзори» — юридические услуги в сфере исламских финансов. Заключения "
      "по стандартам AAOIFI, сопровождение на русском, английском и арабском языках.",
      "Sarakhsi Advisory — legal services in Islamic finance. Opinions based on AAOIFI "
      "standards; support in Russian, English and Arabic.", kind="textarea"),
    S("footer.col1", "footer", 20, "Услуги", "Services"),
    S("footer.col2", "footer", 30, "Компания", "Company"),
    S("footer.col3", "footer", 40, "Связь", "Contact"),
    S("footer.copyright", "footer", 50,
      "© 2026 ОсОО «Сарахси Эдвайзори». Все права защищены.",
      "© 2026 Sarakhsi Advisory. All rights reserved."),
    S("footer.location", "footer", 60,
      "sarakhsi.kg · Бишкек, Кыргызская Республика",
      "sarakhsi.kg · Bishkek, Kyrgyz Republic"),
]


# ---------------------------------------------------------------- CONTENT

def C(section, slug, order, *, title=None, title_en=None, subtitle=None, subtitle_en=None,
      text=None, text_en=None, extra=None):
    return {
        "section": section, "slug": slug, "order": order, "is_active": True,
        "title_ru": title, "title_en": title_en, "title_ar": None,
        "subtitle_ru": subtitle, "subtitle_en": subtitle_en, "subtitle_ar": None,
        "text_ru": text, "text_en": text_en, "text_ar": None,
        "extra": extra or {},
    }


CONTENT: list[dict] = []

# --- меню ---
for i, (slug, ru, en, href) in enumerate([
    ("services", "Услуги", "Services", "#services"),
    ("contracts", "Договоры", "Contracts", "#contracts"),
    ("about", "О компании", "About", "#about"),
    ("cases", "Кейсы", "Cases", "#cases"),
    ("blog", "Аналитика", "Insights", "#blog"),
    ("contacts", "Контакты", "Contact", "#contacts"),
]):
    CONTENT.append(C("nav", slug, (i + 1) * 10, title=ru, title_en=en, extra={"href": href}))

# Разделы-страницы: порядок задан явно, чтобы не сдвигать уже существующие пункты.
CONTENT += [
    C("nav", "library", 52, title="Библиотека", title_en="Library",
      extra={"href": "/library"}),
    C("nav", "podcasts", 54, title="Подкасты", title_en="Podcasts",
      extra={"href": "/podcasts"}),
]

# --- строка фактов под кнопками героя ---
CONTENT += [
    C("hero_fact", "board", 10, title="Шариатский совет в составе фирмы",
      title_en="In-house Shariah board", extra={"icon": "shield"}),
    C("hero_fact", "aaoifi", 20, title="Договоры по стандартам AAOIFI",
      title_en="Contracts under AAOIFI standards", extra={"icon": "doc"}),
    C("hero_fact", "langs", 30, title="Русский · English · العربية",
      title_en="Russian · English · Arabic", extra={"icon": "globe"}),
]

# --- плашки вокруг эмблемы ---
CONTENT += [
    C("hero_chip", "aaoifi", 10, title="AAOIFI", text="стандарты как основа заключений",
      text_en="standards behind every opinion", extra={"pos": "c1"}),
    C("hero_chip", "areas", 20, title="7", text="направлений практики",
      text_en="practice areas", extra={"pos": "c2"}),
    C("hero_chip", "langs", 30, title="RU · EN · AR", text="сопровождение на трёх языках",
      text_en="support in three languages", extra={"pos": "c3"}),
]

# --- статистика ---
CONTENT += [
    C("stat", "years", 10, title="лет практики в исламском праве",
      title_en="years in Islamic law", extra={"value": 12, "suffix": "+"}),
    C("stat", "contracts", 20, title="структурированных договоров",
      title_en="contracts structured", extra={"value": 140, "suffix": "+"}),
    C("stat", "jurisdictions", 30, title="юрисдикций сопровождения",
      title_en="jurisdictions covered", extra={"value": 9, "suffix": ""}),
    C("stat", "aaoifi", 40, title="заключений по стандартам AAOIFI",
      title_en="opinions based on AAOIFI", extra={"value": 100, "suffix": "%"}),
]

# --- принципы ---
CONTENT += [
    C("principle", "riba", 10, title="Запрет рибы", title_en="Prohibition of riba",
      text="Никакого дохода за само пользование деньгами. Вознаграждение возникает из "
           "торговли, аренды или партнёрства — то есть из операции с реальным активом.",
      text_en="No income for the mere use of money. Reward arises from trade, lease or "
              "partnership — that is, from a transaction with a real asset.",
      extra={"arabic": "ربا"}),
    C("principle", "gharar", 20, title="Запрет гарара", title_en="Prohibition of gharar",
      text="Существенная неопределённость предмета, цены или срока делает договор "
           "недействительным. Отсюда требование к точности формулировок в документации.",
      text_en="Material uncertainty about the subject, price or term voids the contract. "
              "Hence the demand for precision in the documentation.",
      extra={"arabic": "غرر"}),
    C("principle", "maysir", 30, title="Запрет майсира", title_en="Prohibition of maysir",
      text="Спекуляция и игра на неопределённости исключены. Производные без базового актива "
           "и азартные схемы не проходят шариатскую экспертизу.",
      text_en="Speculation and gambling on uncertainty are excluded. Derivatives without an "
              "underlying asset do not pass Shariah review.",
      extra={"arabic": "ميسر"}),
    C("principle", "musharaka", 40, title="Разделение риска и прибыли",
      title_en="Risk and profit sharing",
      text="Убыток несёт тот, кто предоставил капитал; управляющий теряет труд. Это меняет и "
           "структуру договора, и распределение ответственности сторон.",
      text_en="The capital provider bears the loss; the manager loses their effort. This "
              "changes both the contract structure and the allocation of liability.",
      extra={"arabic": "مشاركة"}),
]

# --- договоры ---
_CONTRACTS = [
    ("murabaha", "Мурабаха", "Murabaha", "مرابحة",
     "Продажа с раскрытой наценкой. Банк приобретает актив в собственность и перепродаёт "
     "клиенту в рассрочку по цене «себестоимость + согласованная надбавка».",
     "Sale at a disclosed mark-up. The bank buys the asset and resells it to the client in "
     "instalments at cost plus an agreed margin.",
     ["Банк обязан реально владеть активом до перепродажи",
      "Себестоимость и наценка раскрываются покупателю",
      "Цена фиксируется и не пересматривается при просрочке",
      "Частая ошибка: продажа до перехода права собственности к банку"],
     "Экспертиза договора мурабаха"),
    ("ijara", "Иджара", "Ijara", "إجارة",
     "Аренда с передачей права пользования. Банк остаётся собственником актива и получает "
     "арендную плату; в варианте иджара мунтахия биттамлик право собственности переходит "
     "клиенту в конце срока.",
     "Lease transferring the right of use. The bank remains the owner and receives rent; "
     "under ijara muntahia bittamleek ownership passes to the client at the end of the term.",
     ["Риски владения (страхование, капремонт) остаются на арендодателе",
      "Арендная плата не начисляется до передачи актива в пользование",
      "Переход собственности оформляется отдельным договором или дарением",
      "Частая ошибка: скрытая финансовая аренда без реальных рисков владения"],
     "Разработать договор иджара"),
    ("mudaraba", "Мудараба", "Mudaraba", "مضاربة",
     "Доверительное партнёрство: одна сторона (рабб аль-маль) предоставляет капитал, другая "
     "(мудариб) — управление. Прибыль делится по заранее согласованной пропорции, финансовый "
     "убыток несёт владелец капитала.",
     "Trust partnership: one side (rabb al-mal) provides capital, the other (mudarib) "
     "provides management. Profit is shared in a pre-agreed ratio; the financial loss falls "
     "on the capital provider.",
     ["Делится доля прибыли, а не фиксированная сумма",
      "Гарантия возврата капитала недопустима",
      "Мудариб отвечает за убыток только при небрежности или нарушении условий",
      "Основа депозитов мудараба в исламских банках"],
     "Структурировать мударабу"),
    ("wakala", "Вакаля", "Wakala", "وكالة",
     "Агентский договор: принципал поручает агенту совершить определённые операции за "
     "вознаграждение. Широко используется в инвестиционной вакале, управлении портфелем и в "
     "комбинации с другими контрактами.",
     "Agency contract: the principal instructs the agent to carry out defined operations for "
     "a fee. Widely used in investment wakala and portfolio management.",
     ["Вознаграждение агента — фиксированная сумма или процент от объёма, "
      "но не от прибыли по типу процента",
      "Полномочия агента должны быть описаны исчерпывающе",
      "Ожидаемая доходность указывается как индикативная, а не гарантированная",
      "Частая ошибка: скрытая гарантия результата в приложении к договору"],
     "Составить договор вакаля"),
    ("sukuk", "Сукук", "Sukuk", "صكوك",
     "Инвестиционные сертификаты, удостоверяющие долю в реальном активе, проекте или пуле "
     "активов. Не долговая бумага: держатель получает часть дохода от актива, а не процент "
     "на номинал.",
     "Investment certificates evidencing a share in a real asset, project or pool. Not a debt "
     "instrument: the holder receives a share of the asset's income, not interest on par.",
     ["За выпуском должен стоять идентифицируемый актив",
      "Типы: иджара, мудараба, мушарака, вакаля, истисна",
      "Обязательны заключение шариатского совета и проспект эмиссии",
      "Частая ошибка: обязательство выкупа по номиналу, превращающее сукук в облигацию"],
     "Сопровождение выпуска сукук"),
]
for i, (slug, ru, en, ar, lead_ru, lead_en, facts, cta) in enumerate(_CONTRACTS):
    scheme = SCHEMES.get(slug, {})
    CONTENT.append(C(
        "contract", slug, (i + 1) * 10, title=ru, title_en=en, text=lead_ru, text_en=lead_en,
        extra={
            "arabic": ar,
            "facts": {"ru": facts},
            "cta": {"ru": cta},
            "scheme": scheme.get("svg", ""),
            "caption": {"ru": scheme.get("caption", "")},
        },
    ))

# --- преимущества ---
_ADV = [
    ("approach", "01 / ПОДХОД", "Две экспертизы в одном заключении",
     "Каждый документ проходит и юридическую, и шариатскую проверку. Вы получаете один "
     "согласованный вывод, а не два противоречащих мнения."),
    ("standards", "02 / СТАНДАРТЫ", "Опора на AAOIFI и IFSB",
     "Заключения строятся на шариатских стандартах AAOIFI с прямыми ссылками на пункты — это "
     "то, что запрашивают банки-партнёры и инвесторы Залива."),
    ("jurisdiction", "03 / ЮРИСДИКЦИЯ", "Знание регулирования КР",
     "Исламское окно, исламский банк, МФО, фонд — понимаем, как шариатская структура ложится "
     "на требования НБКР и гражданское право Кыргызстана."),
    ("languages", "04 / ЯЗЫКИ", "Русский, английский, арабский",
     "Документы и переговоры на трёх языках. Работаем напрямую с арабоязычными шариатскими "
     "советами и инвесторами без посредников."),
    ("format", "05 / ФОРМАТ", "Абонентское сопровождение",
     "Постоянный шариатский комплаенс: ежеквартальный аудит операций, консультации по новым "
     "продуктам, обучение сотрудников."),
    ("region", "06 / РЕГИОН", "Кыргызстан и весь СНГ",
     "Практика охватывает Центральную Азию, Россию, Казахстан и Азербайджан — регионы с "
     "активно формирующимся исламским финансовым рынком."),
]
for i, (slug, idx, title, text) in enumerate(_ADV):
    CONTENT.append(C("advantage", slug, (i + 1) * 10, title=title, text=text,
                     extra={"index_label": {"ru": idx}}))

# --- команда ---
# Монограмма в аватаре: кириллица для русского и кыргызского, латиница для
# английского и арабского — арабской вязью двухбуквенный вензель не читается.
_TEAM = [
    ("abdulla", "АС", "AS", "Абдулла Сарахси", "Управляющий партнёр",
     "Корпоративное право, структурирование исламских финансовых продуктов, "
     "сопровождение сделок."),
    ("nur", "МН", "MN", "Д-р Мухаммад Нур", "Председатель шариатского совета",
     "Фикх аль-муамалят, стандарты AAOIFI, шариатский аудит банков и фондов."),
    ("aigul", "АК", "AK", "Айгуль Касымова", "Старший юрист",
     "Банковское регулирование КР, лицензирование, взаимодействие с НБКР."),
    ("islam", "ИР", "IR", "Ислам Рахимов", "Шариатский аудитор",
     "Проверка операций, комплаенс-процедуры, корпоративное обучение."),
]
for i, (slug, cyrillic, latin, name, role, text) in enumerate(_TEAM):
    CONTENT.append(C("person", slug, (i + 1) * 10, title=name, subtitle=role, text=text,
                     extra={"initials": {
                         "ru": cyrillic, "ky": cyrillic, "en": latin, "ar": latin,
                     }}))

# --- бегущая строка аккредитаций ---
for i, (slug, ru, en) in enumerate([
    ("aaoifi", "AAOIFI · шариатские стандарты", "AAOIFI · Shariah standards"),
    ("ifsb", "IFSB · принципы надзора", "IFSB · supervisory principles"),
    ("fiqh", "Фикх аль-муамалят", "Fiqh al-muamalat"),
    ("sukuk", "Стандарты сукук", "Sukuk standards"),
    ("audit", "Шариатский аудит", "Shariah audit"),
    ("nbkr", "НБКР · исламское окно", "NBKR · Islamic window"),
    ("iso", "ISO 9001 · процессы", "ISO 9001 · processes"),
    ("cibafi", "CIBAFI · отраслевая практика", "CIBAFI · industry practice"),
]):
    CONTENT.append(C("accreditation", slug, (i + 1) * 10, title=ru, title_en=en))

# --- кейсы ---
_CASES = [
    ("murabaha-sme", "Банк · исламское окно", "Запуск линейки мурабаха для МСБ",
     "Банк планировал открыть исламское окно, но проект договора допускал перепродажу актива "
     "до перехода права собственности к банку. Переработали структуру: агентский договор на "
     "закупку, акт приёмки, раскрытие себестоимости, порядок при просрочке без штрафного дохода.",
     "6", "недель до одобрения шариатским советом"),
    ("fund", "Инвестиционный фонд", "Учреждение фонда и шариатский скрининг",
     "Разработали документы фонда, инвестиционную декларацию с количественными фильтрами по "
     "долговой нагрузке и запрещённым видам деятельности, положение о шариатском совете и "
     "регламент очистки дохода (purification).",
     "4", "класса активов в декларации"),
    ("istisna", "Девелопмент", "Финансирование строительства через истисна",
     "Классическая кредитная схема заменена на истисна с параллельным договором и графиком "
     "платежей, привязанным к этапам строительства. Отдельно проработали распределение рисков "
     "задержки и приёмку каждого этапа.",
     "3", "этапа с раздельной приёмкой"),
]
for i, (slug, tag, title, text, val, label) in enumerate(_CASES):
    CONTENT.append(C("case", slug, (i + 1) * 10, title=title, text=text, extra={
        "tagline": {"ru": tag},
        "result_value": val,
        "result_label": {"ru": label},
    }))

# --- FAQ ---
_FAQ = [
    ("opinion", "Чем шариатское заключение отличается от обычного юридического?",
     "Юридическое заключение отвечает на вопрос, законна ли сделка по праву Кыргызской "
     "Республики. Шариатское — соответствует ли она нормам фикх аль-муамалят и шариатским "
     "стандартам AAOIFI. Мы готовим оба и сводим их в один документ, чтобы у вас не оказалось "
     "двух взаимоисключающих выводов."),
    ("timing", "Сколько занимает экспертиза договора?",
     "Экспресс-оценка одного договора — 3–5 рабочих дней. Полная экспертиза продуктовой "
     "линейки с переработкой документации — от трёх недель, в зависимости от количества "
     "контрактов и необходимости согласования с шариатским советом банка."),
    ("clients", "Вы работаете только с банками?",
     "Нет. Среди клиентов — МФО, инвестиционные фонды, девелоперы, торговые и лизинговые "
     "компании, а также частные инвесторы, которым нужна проверка структуры сделки перед "
     "входом в проект."),
    ("arabic", "Можно ли получить заключение на арабском языке?",
     "Да. Документы готовятся на русском, английском и арабском. Арабская версия используется "
     "при взаимодействии с шариатскими советами и инвесторами стран Залива; тексты сверяются "
     "носителем языка с профильной подготовкой."),
    ("retainer", "Что входит в абонентское сопровождение?",
     "Ежеквартальный шариатский аудит операций, консультации по новым продуктам без "
     "ограничения по количеству обращений, актуализация внутренних политик при изменении "
     "стандартов, а также два обучающих модуля в год для сотрудников."),
]
for i, (slug, q, a) in enumerate(_FAQ):
    CONTENT.append(C("faq", slug, (i + 1) * 10, title=q, text=a,
                     extra={"open": i == 0}))

# --- карточки контактов ---
CONTENT += [
    C("contact_card", "phone", 10, title="Телефон", title_en="Phone",
      extra={"icon": "phone", "value_key": "contact.phone", "href_key": "contact.phone_href"}),
    C("contact_card", "email", 20, title="E-mail", title_en="E-mail",
      extra={"icon": "mail", "value_key": "contact.email", "href_prefix": "mailto:"}),
    C("contact_card", "office", 30, title="Офис", title_en="Office",
      extra={"icon": "pin", "value_key": "contact.address"}),
]

# --- направления в форме ---
for i, (slug, ru, en) in enumerate([
    ("compliance", "Шариатское соответствие", "Shariah compliance"),
    ("contract", "Экспертиза договора", "Contract review"),
    ("product", "Финансовый продукт", "Financial product"),
    ("fund", "Создание / аудит фонда", "Fund setup / audit"),
    ("company", "Регистрация компании", "Company registration"),
    ("project", "Инвестиционный проект", "Investment project"),
    ("training", "Обучение сотрудников", "Staff training"),
]):
    CONTENT.append(C("form_topic", slug, (i + 1) * 10, title=ru, title_en=en))

# --- футер ---
_FOOTER = [
    (1, "compliance", "Шариатское соответствие", "#services"),
    (1, "contracts", "Экспертиза договоров", "#contracts"),
    (1, "products", "Финансовые продукты", "#services"),
    (1, "funds", "Фонды и аудит", "#services"),
    (1, "training", "Обучение", "#services"),
    (2, "about", "О компании", "#about"),
    (2, "cases", "Кейсы", "#cases"),
    (2, "blog", "Аналитика", "#blog"),
    (2, "contacts", "Контакты", "#contacts"),
]
for i, (col, slug, ru, href) in enumerate(_FOOTER):
    CONTENT.append(C("footer_link", f"c{col}-{slug}", (i + 1) * 10, title=ru,
                     extra={"col": col, "href": href}))

CONTENT += [
    C("footer_link", "c2-library", 82, title="Библиотека",
      extra={"col": 2, "href": "/library"}),
    C("footer_link", "c2-podcasts", 84, title="Подкасты",
      extra={"col": 2, "href": "/podcasts"}),
]

# --- соцсети ---
CONTENT += [
    C("social", "linkedin", 10, title="LinkedIn",
      extra={"icon": "linkedin", "href_key": "contact.linkedin_url"}),
    C("social", "telegram", 20, title="Telegram",
      extra={"icon": "telegram", "href_key": "contact.telegram_url"}),
    C("social", "whatsapp", 30, title="WhatsApp",
      extra={"icon": "whatsapp", "href_key": "contact.whatsapp_url"}),
]


# ---------------------------------------------------------------- SERVICES

SERVICES = [
    {
        "slug": "shariah-compliance", "order": 10, "icon": "shield", "is_featured": True,
        "link": "#contacts",
        "title_ru": "Консультирование по шариатскому соответствию",
        "title_en": "Shariah compliance advisory",
        "description_ru":
            "Аудит бизнес-модели, продуктов и договорной базы на предмет рибы, гарара и "
            "майсира. Письменное заключение с прямыми ссылками на стандарты AAOIFI и решения "
            "профильных советов — документ, который можно предъявить регулятору, инвестору и "
            "партнёру.",
        "description_en":
            "Review of the business model, products and contracts for riba, gharar and maysir. "
            "A written opinion citing AAOIFI standards — a document you can show to the "
            "regulator, an investor and a partner.",
        "cta_ru": "Запросить оценку", "cta_en": "Request a review",
    },
    {
        "slug": "contracts", "order": 20, "icon": "doc", "link": "#contracts",
        "title_ru": "Договоры: мурабаха, иджара, мудараба",
        "title_en": "Contracts: murabaha, ijara, mudaraba",
        "description_ru":
            "Разработка и экспертиза договоров мурабаха, мудараба, вадия, вакаля, иджара, "
            "истисна, салям — с учётом гражданского права КР.",
        "description_en":
            "Drafting and review of murabaha, mudaraba, wadia, wakala, ijara, istisna and "
            "salam contracts under Kyrgyz civil law.",
        "cta_ru": "Разбор контрактов", "cta_en": "See the contracts",
    },
    {
        "slug": "products", "order": 30, "icon": "chart", "link": "#contacts",
        "title_ru": "Сопровождение исламских финансовых продуктов",
        "title_en": "Islamic product support",
        "description_ru":
            "От идеи продукта до его вывода на рынок: структура, документация, взаимодействие "
            "с шариатским советом банка и регулятором.",
        "description_en":
            "From product idea to launch: structure, documentation, liaison with the bank's "
            "Shariah board and the regulator.",
        "cta_ru": "Обсудить продукт", "cta_en": "Discuss a product",
    },
    {
        "slug": "funds", "order": 40, "icon": "fund", "link": "#contacts",
        "title_ru": "Создание и аудит фондов", "title_en": "Fund setup and audit",
        "description_ru":
            "Учреждение исламских инвестиционных фондов, документы фонда, инвестиционная "
            "декларация, регулярный шариатский аудит портфеля.",
        "description_en":
            "Setting up Islamic investment funds, fund documents, investment policy and "
            "regular Shariah audit of the portfolio.",
        "cta_ru": "Подробнее", "cta_en": "Learn more",
    },
    {
        "slug": "company", "order": 50, "icon": "building", "link": "#contacts",
        "title_ru": "Регистрация компаний по требованиям шариата",
        "title_en": "Shariah-compliant company registration",
        "description_ru":
            "Выбор организационной формы, устав и внутренние политики, положение о шариатском "
            "совете, регистрация в КР.",
        "description_en":
            "Choice of legal form, charter and internal policies, Shariah board regulations, "
            "registration in Kyrgyzstan.",
        "cta_ru": "Подробнее", "cta_en": "Learn more",
    },
    {
        "slug": "projects", "order": 60, "icon": "invest", "link": "#contacts",
        "title_ru": "Сопровождение инвестиционных проектов",
        "title_en": "Investment project support",
        "description_ru":
            "Юридическая и шариатская экспертиза проекта, схема финансирования, договоры с "
            "инвесторами, сопровождение сделки.",
        "description_en":
            "Legal and Shariah review of the project, financing structure, investor "
            "agreements and deal support.",
        "cta_ru": "Подробнее", "cta_en": "Learn more",
    },
    {
        "slug": "training", "order": 70, "icon": "book", "link": "#contacts",
        "title_ru": "Обучение сотрудников шариатским нормам",
        "title_en": "Staff training in Shariah rules",
        "description_ru":
            "Корпоративные программы для банков и МФО: базовый курс, разбор контрактов, "
            "практикум по типовым нарушениям.",
        "description_en":
            "Corporate programmes for banks and MFIs: a base course, contract walkthroughs "
            "and a workshop on typical breaches.",
        "cta_ru": "Программа обучения", "cta_en": "Training programme",
    },
]


# ---------------------------------------------------------------- ARTICLES

ARTICLES = [
    {
        "slug": "murabaha-pyat-uslovij", "order": 10,
        "title_ru": "Мурабаха: пять условий, без которых сделка теряет соответствие",
        "title_en": "Murabaha: five conditions the deal cannot survive without",
        "excerpt_ru":
            "Владение активом, раскрытие себестоимости, момент перехода риска, порядок при "
            "просрочке и запрет пересмотра цены — разбираем на примере типового договора.",
        "excerpt_en":
            "Ownership of the asset, cost disclosure, transfer of risk, late payment and the "
            "ban on repricing — walked through a standard contract.",
        "category_ru": "Договоры", "category_en": "Contracts",
        "read_minutes": 9,
        "published_at": _dt(2026, 7, 28),
        "body_ru": """## Почему мурабаха срывается чаще других контрактов

Мурабаха кажется простой: банк покупает актив и перепродаёт клиенту дороже. На практике
именно здесь чаще всего теряется шариатское соответствие — из-за деталей, которые в обычном
кредитном договоре роли не играют.

### 1. Реальное владение активом

Банк обязан приобрести актив в собственность **до** перепродажи. Продажа того, чем продавец
ещё не владеет, недействительна. На практике это означает отдельный договор поставки,
акт приёмки и подтверждение перехода права собственности.

### 2. Раскрытие себестоимости

Мурабаха — это продажа с раскрытой наценкой. Покупатель должен видеть себестоимость и размер
надбавки. Скрытая наценка превращает договор в обычную продажу с неопределённой ценой.

### 3. Момент перехода риска

Пока актив у банка, риск гибели и повреждения несёт банк. Если договор перекладывает этот
риск на клиента с момента заказа, экономическая функция банка исчезает — остаётся
финансирование под процент.

### 4. Просрочка без штрафного дохода

Цена мурабахи фиксируется и не пересматривается. Компенсация за просрочку допустима, но она
не может становиться доходом банка: обычная практика — направление такой суммы на
благотворительность.

### 5. Запрет пересмотра цены

Любая привязка цены к сроку или ставке возвращает нас к рибе. Даже «техническая»
индексация в приложении к договору делает сделку несоответствующей.

> Проверьте свой договор по этим пяти пунктам до того, как отправлять его в шариатский совет.
""",
    },
    {
        "slug": "islamskie-finansy-v-kyrgyzstane", "order": 20,
        "title_ru": "Исламские финансы в Кыргызстане: что нужно знать перед запуском окна",
        "title_en": "Islamic finance in Kyrgyzstan: before you open a window",
        "excerpt_ru":
            "Требования к шариатскому совету, внутренние политики, отчётность и типовые "
            "замечания регулятора при согласовании продуктов.",
        "excerpt_en":
            "Shariah board requirements, internal policies, reporting and the regulator's "
            "typical comments when approving products.",
        "category_ru": "Регуляторика", "category_en": "Regulation",
        "read_minutes": 12,
        "published_at": _dt(2026, 7, 14),
        "body_ru": """## Исламское окно: с чего начинается согласование

Открытие исламского окна — это не продуктовый, а институциональный проект. Регулятор смотрит
не столько на сам продукт, сколько на то, как банк отделяет исламские операции от обычных.

### Шариатский совет

Состав, порядок назначения, полномочия и процедура принятия решений закрепляются во
внутреннем положении. Совет должен иметь право остановить продукт, а не только одобрять его.

### Разделение средств

Средства исламского окна не смешиваются с обычными пассивами банка. Это требует отдельного
учёта, отдельных счетов и понятной методики распределения прибыли по договорам мудараба.

### Внутренние политики

Минимальный набор: положение о шариатском совете, политика шариатского комплаенса,
регламент очистки дохода, методика распределения прибыли, порядок работы с просрочкой.

### Типовые замечания регулятора

- продуктовая документация не соответствует утверждённой шариатским советом структуре;
- отсутствует процедура очистки дохода;
- в договоре сохраняются штрафные проценты;
- нет раздельного учёта операций окна.
""",
    },
    {
        "slug": "sukuk-protiv-obligacii", "order": 30,
        "title_ru": "Сукук против облигации: где проходит граница",
        "title_en": "Sukuk versus bond: where the line runs",
        "excerpt_ru":
            "Обязательство выкупа по номиналу — самая частая причина, по которой выпуск "
            "перестаёт быть сукук. Что говорят стандарты AAOIFI.",
        "excerpt_en":
            "A purchase undertaking at par is the most common reason an issue stops being "
            "sukuk. What the AAOIFI standards say.",
        "category_ru": "Стандарты", "category_en": "Standards",
        "read_minutes": 7,
        "published_at": _dt(2026, 6, 30),
        "body_ru": """## Сукук — это доля в активе, а не долг

Держатель сукук получает часть дохода от актива и несёт часть его риска. Как только выпуск
гарантирует возврат номинала независимо от судьбы актива, экономически это облигация.

### Обязательство выкупа

Обязательство эмитента выкупить сертификаты по номиналу в конце срока — самая частая
конструкция, из-за которой выпуск теряет соответствие. Допустим выкуп по рыночной или
справедливой стоимости на дату выкупа.

### Идентифицируемый актив

За выпуском должен стоять конкретный актив или пул активов, который можно описать и оценить.
Абстрактное «финансирование деятельности эмитента» не подходит.

### Что проверять в проспекте

- структура (иджара, мудараба, мушарака, вакаля, истисна) и её соответствие активу;
- порядок распределения дохода и убытка;
- условия досрочного выкупа;
- заключение шариатского совета и его объём.
""",
    },
]


# ---------------------------------------------------------------- TESTIMONIALS

TESTIMONIALS = [
    {
        "author_name": "Руководитель исламского окна", "initials": "РБ", "initials_en": "HI", "initials_ar": "HI", "initials_ky": "ИЖ", "order": 10,
        "author_name_en": "Head of the Islamic window",
        "author_name_ar": "رئيس النافذة الإسلامية",
        "author_name_ky": "Ислам терезесинин жетекчиси",
        "author_role_ru": "Коммерческий банк, Бишкек",
        "author_role_en": "Commercial bank, Bishkek",
        "text_ru":
            "Мы приходили с готовым продуктом и просьбой «поставить печать». Вместо этого "
            "получили разбор на двадцать страниц и переработанную структуру сделки. "
            "Неприятно — но именно поэтому шариатский совет банка-партнёра согласовал "
            "документы с первого раза.",
        "text_en":
            "We came with a finished product and asked for a stamp. Instead we got a "
            "twenty-page review and a reworked deal structure. Unpleasant — but that is "
            "exactly why the partner bank's Shariah board approved it first time.",
    },
    {
        "author_name": "Директор фонда", "initials": "ДФ", "initials_en": "FD", "initials_ar": "FD", "initials_ky": "ФД", "order": 20,
        "author_name_en": "Fund director",
        "author_name_ar": "مدير الصندوق",
        "author_name_ky": "Фонддун директору",
        "author_role_ru": "Инвестиционный фонд, Алматы",
        "author_role_en": "Investment fund, Almaty",
        "text_ru":
            "Ценно то, что заключение написано языком, понятным и юристу, и шариатскому "
            "совету. Раньше мы получали два документа, которые приходилось согласовывать "
            "между собой месяцами.",
        "text_en":
            "What matters is that the opinion speaks a language both the lawyer and the "
            "Shariah board understand. Previously we received two documents and spent months "
            "reconciling them.",
    },
    {
        "author_name": "Управляющий партнёр", "initials": "УП", "initials_en": "MP", "initials_ar": "MP", "initials_ky": "БӨ", "order": 30,
        "author_name_en": "Managing partner",
        "author_name_ar": "الشريك الإداري",
        "author_name_ky": "Башкаруучу өнөктөш",
        "author_role_ru": "Девелоперская компания, Ташкент",
        "author_role_en": "Development company, Tashkent",
        "text_ru":
            "Арабская версия документов снимает половину вопросов у инвесторов из Залива. "
            "Переговоры пошли заметно быстрее — не нужно объяснять структуру через переводчика.",
        "text_en":
            "The Arabic version removes half of the questions from Gulf investors. "
            "Negotiations moved noticeably faster.",
    },
    {
        "author_name": "Начальник отдела комплаенса", "initials": "НО", "initials_en": "HC", "initials_ar": "HC", "initials_ky": "КБ", "order": 40,
        "author_name_en": "Head of compliance",
        "author_name_ar": "رئيس قسم الامتثال",
        "author_name_ky": "Комплаенс бөлүмүнүн башчысы",
        "author_role_ru": "МФО, Ош", "author_role_en": "Microfinance company, Osh",
        "text_ru":
            "Обучение для наших сотрудников оказалось практичнее, чем ожидали: не теория, а "
            "разбор наших же договоров с указанием, что именно и почему нужно менять.",
        "text_en":
            "The training turned out more practical than expected: not theory, but a "
            "walkthrough of our own contracts with precise change requests.",
    },
]


# ------------------------------------------------------------ ПЕРЕВОДЫ

TABLES: dict[str, list[dict]] = {
    "setting": SETTINGS,
    "content": CONTENT,
    "service": SERVICES,
    "article": ARTICLES,
    "testimonial": TESTIMONIALS,
}

#: Дозаполняет записи выше переводами из translations/<lang>.json.
TRANSLATION_REPORT = apply_translations(TABLES)
