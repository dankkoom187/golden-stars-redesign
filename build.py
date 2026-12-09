"""Собирает статический прототип редизайна СК «Золотые Звёздочки».

Контент страниц — в content/<slug>.html, общая обвязка — в templates/base.html.
Запуск: python build.py
"""

from __future__ import annotations

import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
TEMPLATE = (ROOT / "templates/base.html").read_text(encoding="utf-8")
PHOTOS = {item["slug"]: item for item in json.loads((ROOT / "assets/photos.json").read_text(encoding="utf-8"))}

SITE = "https://golden-stars-rg.ru"
NAME = "СК «Золотые Звёздочки»"
PHONE = "+7 926 432-36-79"
PHONE_TEL = "+79264323679"
PHONE_MITINO = "+7 925 359-19-59"
PHONE_MITINO_TEL = "+79253591959"
EMAIL = "info.33club@yandex.ru"
TELEGRAM = "https://t.me/GoldenStarsRG"
VK = "https://vk.com/rg_golden_stars_official"
WHATSAPP = "https://wa.me/79264323679"
YEAR = "2026"

YANDEX = "https://yandex.ru/maps/?text="
MAPS = {
    "1788": YANDEX + "%D0%9C%D0%BE%D1%81%D0%BA%D0%B2%D0%B0%2C%20%D0%90%D0%BD%D0%BD%D1%8B%20%D0%90%D1%85%D0%BC%D0%B0%D1%82%D0%BE%D0%B2%D0%BE%D0%B9%2C%2018",
    "moskovsky": YANDEX + "%D0%9C%D0%BE%D1%81%D0%BA%D0%B2%D0%B0%2C%201-%D0%B9%20%D0%BC%D0%B8%D0%BA%D1%80%D0%BE%D1%80%D0%B0%D0%B9%D0%BE%D0%BD%2C%2041%D0%90",
    "mitino": YANDEX + "%D0%9C%D0%BE%D1%81%D0%BA%D0%B2%D0%B0%2C%20%D0%9F%D1%8F%D1%82%D0%BD%D0%B8%D1%86%D0%BA%D0%BE%D0%B5%20%D1%88%D0%BE%D1%81%D1%81%D0%B5%2C%2025%D0%BA3",
}

NAV_ITEMS = [
    ("index.html#about", "О клубе", "about"),
    ("trenery.html", "Тренеры", "trenery"),
    ("filialy.html", "Филиалы", "filialy"),
    ("roditelyam.html", "Родителям", "roditelyam"),
    ("galereya.html", "Галерея", "galereya"),
    ("kontakty.html", "Контакты", "kontakty"),
]

FAQ_HOME = [
    (
        "С какого возраста можно начать?",
        "С 3 лет. Группы формируются по возрасту и уровню подготовки, а точную группу подберёт тренер на пробном занятии.",
    ),
    (
        "Нужна ли спортивная подготовка?",
        "Нет. Мы принимаем девочек без опыта: на первом занятии тренер познакомится с ребёнком, оценит гибкость и координацию и предложит подходящую группу.",
    ),
    (
        "Как проходит пробное занятие?",
        "Это знакомство с залом и тренером: разминка, базовые элементы и упражнения с предметом. Родитель может подождать рядом. После занятия спокойно обсудим группу и расписание.",
    ),
    (
        "Что взять с собой на первое занятие?",
        "Удобную спортивную форму, чешки или носочки, резинку для волос и бутылку воды. Предметы для занятия выдаёт клуб.",
    ),
    (
        "Есть ли соревнования и разряды?",
        "Да. Воспитанницы регулярно выступают на турнирах разного уровня и выполняют спортивные разряды. Участие зависит от готовности и группы.",
    ),
    (
        "Как выбрать филиал?",
        "Посмотрите адреса и режим работы на странице «Филиалы». Если сомневаетесь, администратор поможет подобрать зал и время под ваш график.",
    ),
]

FAQ_PARENTS = [
    (
        "Какие документы нужны для занятий?",
        "Заявление, согласие на обработку персональных данных, медицинская справка и копия свидетельства о рождении. Точный список зависит от площадки — уточните у администратора при записи.",
    ),
    (
        "Нужна ли медицинская справка?",
        "Для регулярных занятий — да. Для пробного занятия справка обычно не требуется, но если у ребёнка есть ограничения по здоровью, обязательно сообщите тренеру заранее.",
    ),
    (
        "Сколько тренировок в неделю?",
        "Количество занятий зависит от возраста, группы и уровня подготовки. Расписание и нагрузку подтвердит тренер после пробного занятия.",
    ),
    (
        "Можно ли присутствовать на тренировке?",
        "Обсудите это с тренером. Обычно родители ждут в зоне ожидания: так ребёнку проще включиться в группу, а тренеру — удержать внимание детей.",
    ),
    (
        "Бывает ли набор в течение года?",
        "Да, если в группе есть места. Оставьте заявку — администратор сообщит о ближайших свободных группах и времени пробного занятия.",
    ),
    (
        "Что делать, если ребёнок пропустил занятие?",
        "Предупредите тренера заранее. Возможность отработки зависит от группы и расписания; администратор подскажет варианты.",
    ),
]

GALLERY = [
    ("stage-01", "stage"),
    ("stage-02", "stage"),
    ("stage-03", "stage"),
    ("stage-04", "stage"),
    ("stage-05", "stage"),
    ("stage-06", "stage"),
    ("stage-07", "stage"),
    ("stage-08", "stage"),
    ("stage-09", "stage"),
    ("stage-10", "stage"),
    ("hall-01", "hall"),
    ("hall-02", "hall"),
    ("hall-03", "hall"),
    ("hall-04", "hall"),
    ("hall-05", "hall"),
    ("hall-06", "hall"),
    ("hall-07", "hall"),
    ("hall-09", "hall"),
    ("team-01", "team"),
    ("team-02", "team"),
    ("team-03", "team"),
    ("team-04", "team"),
    ("team-05", "team"),
    ("team-06", "team"),
]

PAGES = [
    {
        "slug": "index",
        "title": "Художественная гимнастика для девочек от 3 лет в Москве — СК «Золотые Звёздочки»",
        "description": "Спортивный клуб «Золотые Звёздочки»: художественная гимнастика для девочек от 3 лет в Рассказовке и Митино. Тренеры — мастера спорта, пробное занятие, турниры, разряды и сборы.",
        "canonical": "/",
        "class": "page-home",
        "faq": FAQ_HOME,
        "schema_type": "WebSite",
    },
    {
        "slug": "trenery",
        "title": "Тренеры по художественной гимнастике — СК «Золотые Звёздочки»",
        "description": "Тренерский состав клуба «Золотые Звёздочки»: мастера спорта России, судьи всероссийской категории, педагоги и хореографы. Познакомьтесь с командой.",
        "canonical": "/trenery.html",
        "class": "page-trenery",
        "nav": "trenery",
        "breadcrumb": "Тренеры",
        "schema_type": "WebPage",
    },
    {
        "slug": "filialy",
        "title": "Филиалы в Рассказовке и Митино — СК «Золотые Звёздочки»",
        "description": "Три филиала клуба «Золотые Звёздочки» в Москве: ГБОУ №1788 и Центр спорта «Московский» в Рассказовке, ГБОУ №1190 в Митино. Адреса, режим работы, телефоны и запись.",
        "canonical": "/filialy.html",
        "class": "page-filialy",
        "nav": "filialy",
        "breadcrumb": "Филиалы",
        "schema_type": "WebPage",
    },
    {
        "slug": "roditelyam",
        "title": "Родителям: документы, пробное занятие и частые вопросы — «Золотые Звёздочки»",
        "description": "Что нужно знать родителям гимнасток: как проходит пробное занятие, что взять с собой, какие документы подготовить и как устроены тренировки в клубе «Золотые Звёздочки».",
        "canonical": "/roditelyam.html",
        "class": "page-roditelyam",
        "nav": "roditelyam",
        "breadcrumb": "Родителям",
        "faq": FAQ_PARENTS,
        "schema_type": "WebPage",
    },
    {
        "slug": "galereya",
        "title": "Галерея: тренировки, турниры и команда — СК «Золотые Звёздочки»",
        "description": "Фотографии клуба «Золотые Звёздочки»: выступления на турнирах, тренировки в зале, команда и награды воспитанниц.",
        "canonical": "/galereya.html",
        "class": "page-galereya",
        "nav": "galereya",
        "breadcrumb": "Галерея",
        "schema_type": "CollectionPage",
    },
    {
        "slug": "kontakty",
        "title": "Контакты и запись на пробное занятие — СК «Золотые Звёздочки»",
        "description": "Контакты клуба «Золотые Звёздочки»: телефон, почта, три филиала в Москве и запись на пробное занятие по художественной гимнастике.",
        "canonical": "/kontakty.html",
        "class": "page-kontakty",
        "nav": "kontakty",
        "breadcrumb": "Контакты",
        "schema_type": "ContactPage",
    },
    {
        "slug": "politika",
        "title": "Политика обработки персональных данных — СК «Золотые Звёздочки»",
        "description": "Политика обработки персональных данных спортивного клуба «Золотые Звёздочки»: какие данные собираем, зачем, как храним и как отозвать согласие.",
        "canonical": "/politika.html",
        "class": "page-politika",
        "breadcrumb": "Политика обработки данных",
        "schema_type": "WebPage",
    },
    {
        "slug": "404",
        "title": "Страница не найдена — СК «Золотые Звёздочки»",
        "description": "Страница не найдена. Вернитесь на главную сайта клуба «Золотые Звёздочки» или выберите нужный раздел.",
        "canonical": "/404.html",
        "class": "page-404",
        "robots": "noindex, follow",
        "schema_type": "WebPage",
    },
]


def picture(slug: str, sizes: str, cls: str = "", eager: bool = False) -> str:
    photo = PHOTOS[slug]
    widths = photo["widths"]
    avif = ", ".join(f"assets/photos/{slug}-{w}.avif {w}w" for w in widths)
    webp = ", ".join(f"assets/photos/{slug}-{w}.webp {w}w" for w in widths)
    loading = "eager" if eager else "lazy"
    priority = ' fetchpriority="high"' if eager else ""
    cls_attr = f' class="{cls}"' if cls else ""
    return (
        f'<picture><source type="image/avif" srcset="{avif}" sizes="{sizes}">'
        f'<source type="image/webp" srcset="{webp}" sizes="{sizes}">'
        f'<img src="assets/photos/{slug}-{widths[-1]}.webp" width="{photo["width"]}" height="{photo["height"]}" '
        f'alt="{escape(photo["alt"], quote=True)}" loading="{loading}" decoding="async"{priority}{cls_attr}></picture>'
    )


def replace_pics(html: str) -> str:
    pattern = re.compile(r"\[\[pic\s+([a-z0-9-]+)\|([^|\]]*)\|([^|\]]*)\|(eager|lazy)?\]\]")

    def repl(match: re.Match[str]) -> str:
        slug, sizes, cls, mode = match.groups()
        return picture(slug, sizes.strip(), cls.strip(), mode == "eager")

    return pattern.sub(repl, html)


def faq_html(items: list[tuple[str, str]]) -> str:
    rows = []
    for question, answer in items:
        rows.append(
            '<details class="faq-item">'
            f'<summary><span>{escape(question)}</span><span class="faq-item__icon" aria-hidden="true"></span></summary>'
            f'<div class="faq-item__body"><p>{escape(answer)}</p></div>'
            "</details>"
        )
    return '<div class="faq-list">' + "".join(rows) + "</div>"


def faq_schema(items: list[tuple[str, str]]) -> dict:
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": question,
                "acceptedAnswer": {"@type": "Answer", "text": answer},
            }
            for question, answer in items
        ],
    }


def branch_options() -> str:
    return (
        '<option value="">Выберите филиал</option>'
        '<option value="1788">Рассказовка · ГБОУ №1788</option>'
        '<option value="moskovsky">Рассказовка · Центр спорта «Московский»</option>'
        '<option value="mitino">Митино · ГБОУ №1190</option>'
        '<option value="any">Помогите выбрать</option>'
    )


def signup_form(prefix: str) -> str:
    return f"""
<form class="signup-form" action="#" method="post" novalidate data-form>
  <div class="field-grid">
    <div class="field">
      <label for="{prefix}-name">Ваше имя</label>
      <input id="{prefix}-name" name="name" type="text" autocomplete="name" placeholder="Как к вам обращаться" required>
    </div>
    <div class="field">
      <label for="{prefix}-phone">Телефон</label>
      <input id="{prefix}-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="+7 (___) ___-__-__" required>
    </div>
    <div class="field">
      <label for="{prefix}-age">Возраст ребёнка</label>
      <input id="{prefix}-age" name="age" type="text" inputmode="numeric" placeholder="Например, 5 лет" required>
    </div>
    <div class="field field--wide">
      <label for="{prefix}-branch">Филиал</label>
      <select id="{prefix}-branch" name="branch" required>
        {branch_options()}
      </select>
    </div>
  </div>
  <div class="consent">
    <input id="{prefix}-consent" name="consent" type="checkbox" required>
    <label for="{prefix}-consent">Даю согласие на <a href="politika.html">обработку персональных данных</a></label>
  </div>
  <div class="hp" aria-hidden="true">
    <label>Не заполняйте это поле<input type="text" name="company" tabindex="-1" autocomplete="off"></label>
  </div>
  <button class="btn btn--gold" type="submit">Записаться на пробное</button>
  <p class="form-note">Администратор свяжется в течение рабочего дня. Пробное занятие — без обязательств.</p>
  <div class="form-success" hidden role="status" tabindex="-1">
    <p class="form-success__title">Спасибо, заявка отправлена</p>
    <p>Мы свяжемся с вами, чтобы подобрать филиал, группу и удобное время.</p>
  </div>
</form>
"""


def gallery_html() -> str:
    labels = {"stage": "На сцене", "hall": "В зале", "team": "Команда"}
    cards = []
    for slug, category in GALLERY:
        photo = PHOTOS[slug]
        widths = photo["widths"]
        avif = ", ".join(f"assets/photos/{slug}-{w}.avif {w}w" for w in widths)
        webp = ", ".join(f"assets/photos/{slug}-{w}.webp {w}w" for w in widths)
        caption = escape(photo["alt"])
        cards.append(
            f'<li class="gallery__item" data-category="{category}">'
            f'<button class="gallery__button" type="button" data-lightbox data-full="assets/photos/{slug}-{widths[-1]}.webp" data-alt="{caption}">'
            f'<picture><source type="image/avif" srcset="{avif}" sizes="(max-width: 620px) 50vw, (max-width: 980px) 33vw, 380px">'
            f'<source type="image/webp" srcset="{webp}" sizes="(max-width: 620px) 50vw, (max-width: 980px) 33vw, 380px">'
            f'<img src="assets/photos/{slug}-{widths[0]}.webp" width="{photo["width"]}" height="{photo["height"]}" '
            f'alt="{caption}" loading="lazy" decoding="async"></picture>'
            f'<span class="gallery__zoom" aria-hidden="true"></span>'
            f'</button>'
            f'<p class="gallery__caption">{caption}<span>{labels[category]}</span></p>'
            "</li>"
        )
    filters = (
        '<div class="filters" role="group" aria-label="Фильтр фотографий">'
        '<button class="filter is-active" type="button" data-filter="all" aria-pressed="true">Все</button>'
        '<button class="filter" type="button" data-filter="stage" aria-pressed="false">На сцене</button>'
        '<button class="filter" type="button" data-filter="hall" aria-pressed="false">В зале</button>'
        '<button class="filter" type="button" data-filter="team" aria-pressed="false">Команда</button>'
        "</div>"
    )
    return filters + '<ul class="gallery__grid">' + "".join(cards) + "</ul>"


ORG_SCHEMA = {
    "@type": "SportsClub",
    "@id": f"{SITE}/#club",
    "name": "Спортивный клуб «Золотые Звёздочки»",
    "alternateName": "Золотые Звёздочки",
    "url": f"{SITE}/",
    "logo": f"{SITE}/favicon.svg",
    "image": f"{SITE}/assets/og.jpg",
    "description": "Спортивный клуб художественной гимнастики для девочек от 3 лет в Москве: Рассказовка, Московский и Митино.",
    "telephone": PHONE,
    "email": EMAIL,
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "ул. Анны Ахматовой, 18",
        "addressLocality": "Москва",
        "addressCountry": "RU",
    },
    "areaServed": ["Москва", "Рассказовка", "Московский", "Митино"],
    "sport": "Художественная гимнастика",
    "founder": {
        "@type": "Person",
        "name": "Шумилова Оксана Владимировна",
        "jobTitle": "Основатель клуба, мастер спорта России",
    },
    "sameAs": [TELEGRAM, VK, WHATSAPP],
    "department": [
        {
            "@type": "SportsActivityLocation",
            "name": "ГБОУ №1788",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "ул. Анны Ахматовой, 18",
                "addressLocality": "Москва",
                "addressCountry": "RU",
            },
            "telephone": PHONE_TEL,
            "openingHours": "Mo-Su",
        },
        {
            "@type": "SportsActivityLocation",
            "name": "Центр спорта «Московский»",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "1-й микрорайон, 41А",
                "addressLocality": "Москва",
                "addressCountry": "RU",
            },
            "telephone": PHONE_TEL,
            "openingHours": "Mo,We,Fr,Sa",
        },
        {
            "@type": "SportsActivityLocation",
            "name": "ГБОУ №1190",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Пятницкое шоссе, 25, корп. 3",
                "addressLocality": "Москва",
                "addressCountry": "RU",
            },
            "telephone": PHONE_MITINO_TEL,
            "openingHours": "Mo-Fr",
        },
    ],
}


def schema_for(page: dict) -> str:
    graph: list[dict] = []
    if page["slug"] != "404":
        graph.append(ORG_SCHEMA)
    graph.append(
        {
            "@type": "WebSite" if page["slug"] == "index" else page["schema_type"],
            "@id": f"{SITE}{page['canonical']}",
            "url": f"{SITE}{page['canonical']}",
            "name": page["title"],
            "description": page["description"],
            "inLanguage": "ru-RU",
            "isPartOf": {"@id": f"{SITE}/#club"},
        }
    )
    if page.get("breadcrumb"):
        graph.append(
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Главная", "item": f"{SITE}/"},
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": page["breadcrumb"],
                        "item": f"{SITE}{page['canonical']}",
                    },
                ],
            }
        )
    if page.get("faq"):
        graph.append(faq_schema(page["faq"]))
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def nav_html(active: str | None, mobile: bool = False) -> str:
    items = []
    for href, label, key in NAV_ITEMS:
        current = ' aria-current="page"' if active == key else ""
        cls = ' class="is-active"' if active == key else ""
        items.append(f'<a href="{href}"{cls}{current}>{label}</a>')
    return "\n        ".join(items) if not mobile else "\n      ".join(items)


def breadcrumbs_html(page: dict) -> str:
    if not page.get("breadcrumb"):
        return ""
    return (
        '<nav class="breadcrumbs" aria-label="Хлебные крошки"><div class="container"><ol>'
        '<li><a href="index.html">Главная</a></li>'
        f'<li aria-current="page">{escape(page["breadcrumb"])}</li>'
        "</ol></div></nav>"
    )


def render(page: dict) -> str:
    slug = page["slug"]
    body = (CONTENT / f"{slug}.html").read_text(encoding="utf-8")
    body = replace_pics(body)
    body = body.replace("{{FORM}}", signup_form("home" if slug == "index" else "contact"))
    if "{{GALLERY}}" in body:
        body = body.replace("{{GALLERY}}", gallery_html())
    if "{{FAQ_HOME}}" in body:
        body = body.replace("{{FAQ_HOME}}", faq_html(FAQ_HOME))
    if "{{FAQ_PARENTS}}" in body:
        body = body.replace("{{FAQ_PARENTS}}", faq_html(FAQ_PARENTS))

    page.setdefault("schema_type", "WebPage")
    html = TEMPLATE
    html = html.replace("{{TITLE}}", escape(page["title"]))
    html = html.replace("{{DESCRIPTION}}", escape(page["description"]))
    html = html.replace("{{ROBOTS}}", page.get("robots", "index, follow"))
    html = html.replace("{{CANONICAL}}", f"{SITE}{page['canonical']}")
    html = html.replace("{{SCHEMA}}", schema_for(page))
    html = html.replace("{{PAGE_CLASS}}", page["class"])
    html = html.replace("{{NAV}}", nav_html(page.get("nav")))
    html = html.replace("{{MOBILE_NAV}}", nav_html(page.get("nav"), mobile=True))
    html = html.replace("{{BREADCRUMBS}}", breadcrumbs_html(page))
    html = html.replace("{{BODY}}", body)
    return html


def main() -> None:
    for page in PAGES:
        html = render(page)
        (ROOT / f"{page['slug']}.html").write_text(html, encoding="utf-8")
        print("собрано:", f"{page['slug']}.html")

    urls = [
        f"  <url><loc>{SITE}{page['canonical']}</loc><lastmod>2026-10-26</lastmod></url>"
        for page in PAGES
        if page["slug"] != "404"
    ]
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    (ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    print("собрано: sitemap.xml")


if __name__ == "__main__":
    main()
