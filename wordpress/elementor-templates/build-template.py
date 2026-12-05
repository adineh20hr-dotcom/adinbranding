#!/usr/bin/env python3
"""Builds the Elementor page template JSON for the Adinbranding home page."""
import json
import random
import pathlib

random.seed(20261203)

THEME_ASSETS = "/wp-content/themes/adin-elementor/assets"
IMG = THEME_ASSETS + "/images"


def eid():
    return "".join(random.choice("0123456789abcdef") for _ in range(7))


def w(widget_type, settings):
    return {"id": eid(), "elType": "widget", "settings": settings, "elements": [], "widgetType": widget_type}


def col(size, elements, cls=None, inner=False):
    settings = {"_column_size": size, "_inline_size": None}
    if cls:
        settings["css_classes"] = cls
    return {"id": eid(), "elType": "column", "settings": settings, "elements": elements, "isInner": inner}


def sec(columns, cls=None, anchor=None, inner=False, layout="boxed"):
    settings = {"layout": layout, "gap": "no"}
    if cls:
        settings["css_classes"] = cls
    if anchor:
        settings["_element_id"] = anchor
    return {"id": eid(), "elType": "section", "settings": settings, "elements": columns, "isInner": inner}


def wrap(inner_section):
    """Inner sections must live inside a column, never beside one."""
    return col(100, [inner_section])


def h(text, tag="h2", cls=None, align="right"):
    settings = {"title": text, "header_size": tag, "align": align}
    if cls:
        settings["_css_classes"] = cls
    return w("heading", settings)


def p(html, cls=None):
    settings = {"editor": html, "align": "right"}
    if cls:
        settings["_css_classes"] = cls
    return w("text-editor", settings)


def btn(text, url, cls="adin-btn", size="md"):
    return w(
        "button",
        {
            "text": text,
            "link": {"url": url, "is_external": "", "nofollow": "", "custom_attributes": ""},
            "align": "right",
            "size": size,
            "_css_classes": cls,
        },
    )


def video(file_name, cls=None):
    """Hosted MP4 as a normal Elementor video widget, so it stays replaceable."""
    return w(
        "video",
        {
            "video_type": "hosted",
            "hosted_url": {"url": THEME_ASSETS + "/" + file_name, "id": "", "source": "library"},
            "autoplay": "",
            "mute": "yes",
            "loop": "yes",
            "controls": "",
            "lazy_load": "",
            "_css_classes": cls,
        },
    )


def img(file_name, alt, cls=None, folder="images"):
    base = THEME_ASSETS + ("/" + folder if folder else "")
    settings = {
        "image": {"url": base + "/" + file_name, "id": "", "alt": alt, "source": "library", "size": ""},
        "image_size": "full",
    }
    if cls:
        settings["_css_classes"] = cls
    return w("image", settings)


def ilist(items, cls=None, view="inline", space=18):
    entries = [
        {
            "_id": eid()[:6],
            "text": text,
            "selected_icon": {"value": icon, "library": library},
            "link": {"url": url, "is_external": "", "nofollow": ""},
        }
        for text, url, icon, library in items
    ]
    settings = {"icon_list": entries, "view": view, "space_between": {"unit": "px", "size": space}}
    if cls:
        settings["_css_classes"] = cls
    return w("icon-list", settings)


def links(items, cls="adin-footer-links"):
    return ilist([(text, url, "", "") for text, url in items], cls=cls, view="traditional", space=8)


def iconbox(title, desc, cls="adin-card"):
    return w(
        "icon-box",
        {
            "selected_icon": {"value": "", "library": ""},
            "title_text": title,
            "description_text": desc,
            "title_size": "h3",
            "position": "top",
            "_css_classes": cls,
        },
    )


def quote(text, name, job, avatar, cls="adin-quote"):
    return w(
        "testimonial",
        {
            "testimonial_content": text,
            "testimonial_name": name,
            "testimonial_job": job,
            "testimonial_image": {"url": IMG + "/" + avatar, "id": ""},
            "testimonial_alignment": "right",
            "_css_classes": cls,
        },
    )


def html(code, cls=None):
    settings = {"html": code}
    if cls:
        settings["_css_classes"] = cls
    return w("html", settings)


DIAGRAM = (
    '<svg viewBox="0 0 360 360" role="img" aria-label="نمودار دایره‌ای که خودآگاهی، هویت، بیان و رشد را گرد یک مرکز به هم پیوند می‌دهد">'
    '<circle class="ring ring--outer" cx="180" cy="180" r="126"/>'
    '<circle class="ring ring--inner" cx="180" cy="180" r="86"/>'
    '<line class="spoke" x1="180" y1="54" x2="180" y2="120"/>'
    '<line class="spoke" x1="306" y1="180" x2="240" y2="180"/>'
    '<line class="spoke" x1="180" y1="306" x2="180" y2="240"/>'
    '<line class="spoke" x1="54" y1="180" x2="120" y2="180"/>'
    '<circle class="node" cx="180" cy="54" r="7"/><circle class="node" cx="306" cy="180" r="7"/>'
    '<circle class="node" cx="180" cy="306" r="7"/><circle class="node" cx="54" cy="180" r="7"/>'
    '<text class="node-label" x="180" y="34" text-anchor="middle">خودآگاهی</text>'
    '<text class="node-label" x="306" y="206" text-anchor="middle">هویت</text>'
    '<text class="node-label" x="180" y="336" text-anchor="middle">بیان</text>'
    '<text class="node-label" x="54" y="206" text-anchor="middle">رشد</text>'
    '<text class="centre" x="180" y="187" text-anchor="middle">خود</text></svg>'
)

# ---------------------------------------------------------------- 1. navigation
brand = sec(
    [
        col(40, [img("brand-badge.png", "نشان آدین برندینگ", "adin-brand-mark", folder="")], inner=True),
        col(
            60,
            [
                h("آدین برندینگ", "div", "adin-brand-name", align="right"),
                h("AdinBranding", "div", "adin-brand-suffix", align="right"),
            ],
            inner=True,
        ),
    ],
    cls="adin-brand",
    inner=True,
)

nav_toggle = w(
    "button",
    {
        "text": "",
        "selected_icon": {"value": "fas fa-bars", "library": "fa-solid"},
        "align": "left",
        "size": "sm",
        "_css_classes": "adin-nav-toggle",
    },
)

nav = sec(
    [
        col(25, [brand], cls="adin-nav-brand"),
        col(
            55,
            [
                ilist(
                    [
                        ("خانه", "#top", "", ""),
                        ("درباره من", "#about", "", ""),
                        ("توسعه فردی", "#personal-development", "", ""),
                        ("خودآگاهی", "#self-awareness", "", ""),
                        ("برندسازی", "#branding", "", ""),
                        ("رشد کسب‌وکار", "#business-growth", "", ""),
                        ("مقالات", "#journal", "", ""),
                        ("تماس", "#contact", "", ""),
                    ],
                    cls="adin-navlinks",
                    space=0,
                )
            ],
            cls="adin-nav-menu",
        ),
        col(
            20,
            [
                btn("شروع مسیر", "#contact", "adin-btn adin-nav-cta", "sm"),
                nav_toggle,
            ],
            cls="adin-nav-cta-col",
        ),
    ],
    cls="adin-nav",
)

# ---------------------------------------------------------------- 2. hero
hero_actions = sec(
    [
        col(30, [btn("بیشتر بدانید", "#about")], inner=True),
        col(30, [btn("مشاهده خدمات", "#services", "adin-btn adin-btn--ghost")], inner=True),
    ],
    cls="adin-hero-actions",
    inner=True,
)

# Scroll-linked hero: one tall section holding a pinned stage. Inside the stage
# sit the editable background artwork and three text beats that the theme
# script fades in and out with scroll progress.
beat1 = sec(
    [
        col(
            60,
            [
                h("توسعه فردی · برندسازی · رهبری", "h6", "adin-eyebrow"),
                h(
                    'توانایی‌هایت را کشف کن.<br><span class="accent">هویتت</span> را بساز.<br>آینده‌ات را دگرگون کن.',
                    "h1",
                    "adin-hero-title",
                ),
                p(
                    "توانمندسازی افراد و کسب‌وکارها از مسیر خودآگاهی، برندسازی شخصی و رشد استراتژیک.",
                    "adin-sub",
                ),
                hero_actions,
                ilist(
                    [
                        ("۱۲ سال تجربه", "", "", ""),
                        ("۲۴۰+ همراه همراهی‌شده", "", "", ""),
                        ("۱۸ کشور", "", "", ""),
                    ],
                    cls="adin-facts",
                    space=34,
                ),
            ],
        )
    ],
    cls="adin-hero-beat adin-hero-beat--1",
    inner=True,
)

beat2 = sec(
    [
        col(
            60,
            [
                h("۰۲ — خودآگاهی", "h6", "adin-eyebrow"),
                h(
                    'الگوهایت را پیش از آن‌که <span class="accent">به جای تو تصمیم بگیرند</span> بشناس.',
                    "h2",
                    "adin-hero-statement",
                ),
                btn("بیشتر بخوانید", "#self-awareness", "adin-linkbtn"),
            ],
        )
    ],
    cls="adin-hero-beat adin-hero-beat--2",
    inner=True,
)

beat3 = sec(
    [
        col(
            60,
            [
                h("۰۳ — برندسازی شخصی", "h6", "adin-eyebrow"),
                h(
                    'به دلایل درست شناخته شو؛ <span class="accent">جایگاه، لحن و هویت بصری</span> در یک حضور منسجم.',
                    "h2",
                    "adin-hero-statement",
                ),
                btn("از اینجا شروع کن", "#branding", "adin-linkbtn"),
            ],
        )
    ],
    cls="adin-hero-beat adin-hero-beat--3",
    inner=True,
)

hero_stage = sec(
    [
        col(
            100,
            [
                video("hero.mp4", "adin-hero-video"),
                beat1,
                beat2,
                beat3,
                p("اسکرول کنید", "adin-hero-hint"),
            ],
        )
    ],
    cls="adin-hero-stage",
    inner=True,
)

hero = sec([col(100, [hero_stage])], cls="adin-hero", anchor="top")

# ---------------------------------------------------------------- 3. strip
strip = sec(
    [
        col(
            100,
            [
                p(
                    'خودآگاهی <span class="adin-strip-dot">•</span> عزت نفس '
                    '<span class="adin-strip-dot">•</span> توسعه فردی '
                    '<span class="adin-strip-dot">•</span> استراتژی '
                    '<span class="adin-strip-dot">•</span> رشد '
                    '<span class="adin-strip-dot">•</span> رهبری '
                    '<span class="adin-strip-dot">•</span> برندسازی',
                    "adin-strip-text",
                )
            ],
        )
    ],
    cls="adin-strip",
    layout="full_width",
)

# ---------------------------------------------------------------- 4. about
about = sec(
    [
        col(
            100,
            [
                p("۰۱ — درباره من", "adin-label"),
                h(
                    'به افراد اندیشمند کمک می‌کنم تا به شکلی یگانه و فراموش‌نشدنی، <span class="accent">خودِ واقعی‌شان</span> باشند.',
                    "h2",
                    "adin-title",
                ),
            ],
            cls="adin-head",
        ),
        wrap(sec(
            [
                col(
                    40,
                    [img("about-portrait.webp", "پرتره آدین، بنیان‌گذار آدین برندینگ، در نور طبیعی", "adin-portrait")],
                    inner=True,
                ),
                col(
                    60,
                    [
                        p(
                            "<p>دوازده سال است که با بنیان‌گذاران، مدیران و متخصصان مستقل کار می‌کنم؛ درست در لحظه‌ای که هویت‌شان با جاه‌طلبی‌هایشان هم‌خوانی ندارد.</p>"
                            "<p>تمرین من جایی میان توسعه فردی و واقعیت کسب‌وکار می‌نشیند. اینجا رزومه را تزئین نمی‌کنیم و برای یک ارائه تمرین نمی‌کنیم؛ بررسی می‌کنیم که چگونه فکر می‌کنی، چه چیزی برایت ارزشمند است و چگونه دیده می‌شوی. سپس حضوری می‌سازیم که در جلسه هیئت‌مدیره، در مذاکره و در یک صبح آرام، پایدار بماند.</p>"
                            "<p>این مسیر دقیق، محرمانه و بدون شتاب است؛ برای کسانی که ترجیح می‌دهند دقیق فهمیده شوند تا اینکه به‌طور کلی تحسین شوند.</p>",
                            "adin-lead",
                        ),
                        ilist(
                            [
                                ("۱۲ سال تجربه", "", "", ""),
                                ("۲۴۰+ همراه همراهی‌شده", "", "", ""),
                                ("۹۶٪ نرخ بازگشت", "", "", ""),
                                ("۱۸ کشور", "", "", ""),
                            ],
                            cls="adin-stats",
                            space=28,
                        ),
                        btn("رزرو جلسه آشنایی", "#contact", "adin-linkbtn"),
                    ],
                    inner=True,
                ),
            ],
            inner=True,
        )),
    ],
    cls="adin-sec",
    anchor="about",
)

# ---------------------------------------------------------------- 5. principles
principle_data = [
    (
        "۰۱",
        "شفافیت پیش از استراتژی",
        "جاه‌طلبی بدون تعریف، تنها هیاهوست. نخست نام می‌بریم که چه چیزی واقعاً اهمیت دارد، سپس برنامه‌ای می‌سازیم که در خدمت آن باشد؛ نه برعکس.",
    ),
    (
        "۰۲",
        "هویت پیش از نفوذ",
        "حضوری که بر پایه نمایش بنا شده باشد، تاریخ انقضا دارد؛ اما حضوری که بر خودشناسی استوار است، در هر نقش، هر اتاق و هر فصل از مسیر شغلی انباشته می‌شود.",
    ),
    (
        "۰۳",
        "حرکت پیش از کمال",
        "گام‌های کوچک و سنجیده از برنامه بی‌نقصی که هرگز اجرا نمی‌شود پیشی می‌گیرند. ما برای پیشرفتی طراحی می‌کنیم که در همان ماه اول حس شود.",
    ),
]

principles = sec(
    [
        col(
            100,
            [p("۰۲ — فلسفه", "adin-label"), h("سه اصلی که پشتوانه هر همکاری است.", "h2", "adin-title")],
            cls="adin-head",
        ),
        wrap(sec(
            [
                col(
                    33,
                    [
                        h(num, "div", "adin-num"),
                        h(title, "h3", "adin-card-title"),
                        p(desc, "adin-card-text"),
                        btn("چگونه کار می‌کنیم", "#services", "adin-linkbtn"),
                    ],
                    inner=True,
                )
                for num, title, desc in principle_data
            ],
            inner=True,
        )),
    ],
    cls="adin-sec adin-sec--tint",
)

# ---------------------------------------------------------------- 6. services
service_data = [
    (
        "personal-development",
        "۰۱",
        "توسعه فردی",
        "نیت را به یک تمرین تکرارپذیر تبدیل کن. عادت‌ها، تمرکز و تصمیم‌گیری‌هایی را بازمی‌سازیم که تو را از دل تغییر عبور می‌دهند؛ نه فقط انگیزه‌ای که آن را آغاز می‌کند.",
        ["معماری ذهن", "نظام عادت‌ها", "عملکرد پایدار"],
        "service-development.webp",
        "دفتر یادداشت و خودکار روی میزی روشن در نور صبح",
    ),
    (
        "self-awareness",
        "۰۲",
        "خودآگاهی",
        "الگوهایت را پیش از آن‌که به جای تو تصمیم بگیرند بشناس. کاوشی ساختارمند در ارزش‌ها، نقاط قوت و نقاط کور؛ همان بنیادی که هر تصمیم مطمئن بر آن استوار است.",
        ["نقشه ارزش‌ها", "سنجش نقاط قوت", "بازبینی نقاط کور"],
        "service-awareness.webp",
        "فضای نشیمنی آرام و خالی با نوری نرم",
    ),
    (
        "branding",
        "۰۳",
        "برندسازی شخصی",
        "به دلایل درست شناخته شو. جایگاه، لحن و هویت بصری در یک حضور منسجم هم‌تراز می‌شوند؛ در هر اتاق و روی هر کانال.",
        ["جایگاه‌یابی", "روایت و لحن", "هویت بصری"],
        "service-branding.webp",
        "دفتری روشن و مینیمال با گیاهان و میزی بلند",
    ),
    (
        "business-growth",
        "۰۴",
        "توسعه کسب‌وکار",
        "رشدی که زیر فشار دوام می‌آورد. استراتژی، رهبری و ریتم عملیاتی برای بنیان‌گذاران و تیم‌هایی که می‌خواهند بیش از یک دوره دوام بیاورند.",
        ["استراتژی", "رهبری", "ریتم عملیاتی"],
        "service-business.webp",
        "تیم کوچکی از رهبران در حال گفت‌وگو گرد میزی",
    ),
]

service_sections = []
for index, (slug, num, title, text, tags, image, alt) in enumerate(service_data):
    service_sections.append(
        sec(
            [
                col(
                    60,
                    [
                        h(num, "div", "adin-num"),
                        h(title, "h3", "adin-card-title"),
                        p(text, "adin-card-text"),
                        ilist([(tag, "", "", "") for tag in tags], cls="adin-tags", space=8),
                        btn("از اینجا شروع کن", "#contact", "adin-linkbtn"),
                    ],
                    inner=True,
                ),
                col(40, [img(image, alt, "adin-media")], inner=True),
            ],
            cls="adin-service" + (" adin-service--first" if index == 0 else ""),
            anchor=slug,
            inner=True,
        )
    )

services = sec(
    [
        col(
            100,
            [
                p("۰۳ — خدمات", "adin-label"),
                h("چهار تخصص، در یک مسیر یکپارچه.", "h2", "adin-title"),
                p(
                    "بیشتر افراد برای یکی از این‌ها می‌آیند و با هر چهار موردِ درهم‌تنیده می‌روند. از هر جا که هستی شروع کن.",
                    "adin-intro",
                ),
            ],
            cls="adin-head",
        ),
        *[wrap(section) for section in service_sections],
    ],
    cls="adin-sec",
    anchor="services",
)

# ---------------------------------------------------------------- 7. method
method_cards = [
    ("شناخت", "بازبینی عمیق الگوها، جایگاه و برداشت دیگران؛ پیش از آن‌که هیچ توصیه‌ای داده شود."),
    ("تعریف", "یک جمله که هویتت را یک‌جا نگه می‌دارد و فیلتر هر تصمیم بعدی می‌شود."),
    ("بیان", "لحن، تصویر و روایت در تمام سطوحی که نام تو را حمل می‌کنند یک‌دست می‌شود."),
    ("تثبیت", "ریتمی از بازبینی و اصلاح که نمی‌گذارد رشد پس از نخستین موفقیت متوقف شود."),
]

method = sec(
    [
        col(
            100,
            [
                p("۰۴ — روش کار", "adin-label adin-label--light"),
                h("چهار گام. یک خودِ منسجم.", "h2", "adin-title"),
                p(
                    "چه روی یک گذار شغلی کار کنیم، چه روی حضور یک بنیان‌گذار یا جهت‌گیری یک تیم، ساختار یکی است.",
                    "adin-intro",
                ),
            ],
            cls="adin-head",
        ),
        wrap(sec(
            [
                col(30, [html(DIAGRAM, "adin-diagram")], inner=True),
                col(40, [iconbox(title, desc) for title, desc in method_cards], cls="adin-method-cards", inner=True),
                col(
                    30,
                    [img("method-interior.webp", "فضای داخلی آرام با سقف بلند، میزی کوتاه و نور نرم روز", "adin-media")],
                    inner=True,
                ),
            ],
            inner=True,
        )),
    ],
    cls="adin-sec adin-method",
    anchor="method",
)

# ---------------------------------------------------------------- 8. journal
post_data = [
    (
        "article-1.webp",
        "دفتر یادداشت بسته، خودکار و فنجانی روی میز چوبی",
        "جستار · ۶ دقیقه مطالعه",
        "کارِ آرامِ شدن",
        "چرا خودآگاهی کم‌جاذبه‌ترین و در همان حال پربازده‌ترین سرمایه‌گذاری زندگی توست.",
    ),
    (
        "article-2.webp",
        "لپ‌تاپ و فنجان قهوه روی میزی مرتب کنار پنجره",
        "برندسازی · ۸ دقیقه مطالعه",
        "برند یک تصمیم است، نه یک بردِ احساسی",
        "سه پرسشی که برند شخصی را از تزئین به جهت تبدیل می‌کند.",
    ),
    (
        "article-3.webp",
        "دست‌هایی که در جریان یک جلسه کوچک در دفتر یادداشت می‌نویسند",
        "رهبری · ۵ دقیقه مطالعه",
        "رهبری بدون بلندکردن صدا",
        "اقتدار به‌ندرت بلندتر است. چهار عادت رهبرانی که مردم آگاهانه دنبالشان می‌کنند.",
    ),
]

journal = sec(
    [
        col(
            100,
            [
                p("۰۵ — مقالات", "adin-label"),
                h("یادداشت‌هایی برای شدن.", "h2", "adin-title"),
                p(
                    "جستارهایی که برای مراجعان نوشته و آرام منتشر می‌شوند. بدون فهرست‌های زرد، بدون میان‌بر.",
                    "adin-intro",
                ),
            ],
            cls="adin-head",
        ),
        wrap(sec(
            [
                col(
                    33,
                    [
                        img(image, alt, "adin-media"),
                        p(meta, "adin-meta"),
                        h(title, "h3", "adin-card-title"),
                        p(excerpt, "adin-card-text"),
                        btn("خواندن جستار", "#contact", "adin-linkbtn"),
                    ],
                    inner=True,
                )
                for image, alt, meta, title, excerpt in post_data
            ],
            inner=True,
        )),
    ],
    cls="adin-sec",
    anchor="journal",
)

# ---------------------------------------------------------------- 9. testimonials
quotes = [
    (
        "آمده بودم عنوان بهتری بگیرم. با درک روشن‌تری از آنچه واقعاً نماینده آن هستم بیرون آمدم — و پیشنهاد هم از پی آن آمد.",
        "آرام کاویانی",
        "مدیر محصول، برلین",
        "avatar-1.webp",
    ),
    (
        "این کار آرام و دقیق است. شش ماه بعد، تیم رهبری ما به یک زبان صحبت می‌کند و قیف فروش‌مان هم بازتاب همان است.",
        "دانیال رستمی",
        "بنیان‌گذار، کپنهاگ",
        "avatar-2.webp",
    ),
    (
        "آدین پیش از آن‌که حرفی زده باشی، منظور تو را می‌شنود. جایگاه من سرانجام شبیه خودم شده است — و مذاکره‌ها جور دیگری بسته می‌شوند.",
        "سوفیا محمدی",
        "مشاور مستقل، میلان",
        "avatar-3.webp",
    ),
]

testimonials = sec(
    [
        col(
            100,
            [p("۰۶ — سخن‌ها", "adin-label"), h("مراجعان بعدها چه می‌گویند.", "h2", "adin-title")],
            cls="adin-head",
        ),
        wrap(sec(
            [col(33, [quote(text, name, job, avatar)], inner=True) for text, name, job, avatar in quotes],
            inner=True,
        )),
    ],
    cls="adin-sec adin-sec--tint",
    anchor="testimonials",
)

# ---------------------------------------------------------------- 10. CTA
cta = sec(
    [
        col(
            100,
            [
                p("۰۷ — شروع", "adin-label adin-label--light"),
                h("فصل تازه‌ات را آگاهانه آغاز کن.", "h2", "adin-cta-title"),
                p(
                    "گفت‌وگویی سی‌دقیقه‌ای برای روشن‌کردن اینکه کجایی، کجا می‌خواهی باشی و کوتاه‌ترین مسیر صادقانه میان این دو چیست.",
                    "adin-cta-text",
                ),
                sec(
                    [
                        col(
                            30,
                            [
                                btn(
                                    "شروع مسیر",
                                    "mailto:hello@adinbranding.com?subject=%D8%AF%D8%B1%D8%AE%D9%88%D8%A7%D8%B3%D8%AA%20%D8%AC%D9%84%D8%B3%D9%87%20%D8%A2%D8%B4%D9%86%D8%A7%DB%8C%DB%8C",
                                    "adin-btn adin-btn--light",
                                )
                            ],
                            inner=True,
                        ),
                        col(
                            40,
                            [p('<a href="mailto:hello@adinbranding.com">hello@adinbranding.com</a>', "adin-mail")],
                            inner=True,
                        ),
                    ],
                    cls="adin-cta-actions",
                    inner=True,
                ),
                p("در حال پذیرش چهار مراجع جدید برای فصل پیش رو.", "adin-cta-note"),
            ],
        )
    ],
    cls="adin-cta",
    anchor="contact",
)

# ---------------------------------------------------------------- 11. footer
footer_brand = sec(
    [
        col(
            100,
            [
                img("logo-adin-branding.jpg", "لوگوی آدین برندینگ", "adin-footer-logo"),
                h("آدین برندینگ", "div", "adin-brand-name", align="right"),
                h("AdinBranding", "div", "adin-brand-suffix", align="right"),
            ],
            inner=True,
        )
    ],
    cls="adin-footer-brand",
    inner=True,
)

footer = sec(
    [
        col(
            40,
            [
                footer_brand,
                p(
                    "کوچینگ و مشاوره برای کسانی که می‌خواهند در اندیشه، رهبری و نامشان یگانه و فراموش‌نشدنی باشند.",
                    "adin-footer-text",
                ),
                ilist(
                    [
                        ("", "https://www.linkedin.com/", "fab fa-linkedin-in", "fa-brands"),
                        ("", "https://www.instagram.com/", "fab fa-instagram", "fa-brands"),
                        ("", "https://x.com/", "fab fa-x-twitter", "fa-brands"),
                        ("", "https://www.youtube.com/", "fab fa-youtube", "fa-brands"),
                    ],
                    cls="adin-social",
                    space=10,
                ),
            ],
        ),
        col(
            20,
            [
                h("مسیرها", "h2", "adin-footer-heading"),
                links(
                    [
                        ("خانه", "#top"),
                        ("درباره من", "#about"),
                        ("خدمات", "#services"),
                        ("مقالات", "#journal"),
                        ("سخن‌ها", "#testimonials"),
                        ("تماس", "#contact"),
                    ]
                ),
            ],
        ),
        col(
            20,
            [
                h("خدمات", "h2", "adin-footer-heading"),
                links(
                    [
                        ("توسعه فردی", "#personal-development"),
                        ("خودآگاهی", "#self-awareness"),
                        ("برندسازی شخصی", "#branding"),
                        ("توسعه کسب‌وکار", "#business-growth"),
                        ("روش کار", "#method"),
                    ]
                ),
            ],
        ),
        col(
            20,
            [
                h("تماس", "h2", "adin-footer-heading"),
                links(
                    [
                        ("hello@adinbranding.com", "mailto:hello@adinbranding.com"),
                        ("تهران، ایران", ""),
                        ("جلسات آنلاین در سراسر جهان", ""),
                    ]
                ),
            ],
        ),
        col(
            100,
            [
                p(
                    '<a href="mailto:hello@adinbranding.com?subject=%D8%B9%D8%B6%D9%88%DB%8C%D8%AA%20%D8%AF%D8%B1%20%D8%AE%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D9%87">عضویت در خبرنامه آرام</a> — ماهی یک جستار اندیشیده. بدون هیاهو، بدون فروش.',
                    "adin-footer-text",
                ),
                p("© ۱۴۰۵ آدین برندینگ — تمامی حقوق محفوظ است.", "adin-footer-bottom"),
            ],
        ),
    ],
    cls="adin-footer",
)

template = {
    "content": [nav, hero, strip, about, principles, services, method, journal, testimonials, cta, footer],
    "page_settings": {"template": "elementor_canvas"},
    "version": "0.4",
    "title": "Adinbranding — صفحه اصلی",
    "type": "page",
}

out = pathlib.Path("wordpress/elementor-templates/adin-home.json")
out.write_text(json.dumps(template, ensure_ascii=False, indent=1), encoding="utf-8")
print("written", out, out.stat().st_size, "bytes")
