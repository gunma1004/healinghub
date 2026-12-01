import datetime
import html
import json
from pathlib import Path

BASE_URL = "https://healinghub.dev"
SITE_NAME = "힐링허브"
SITE_DESCRIPTION = (
    "마사지와 바디테라피, 피부·뷰티, 남성 건강 정보를 전하는 힐링허브. "
    "테라피 업계 소식부터 미용·성형 트렌드, 테라피스트 취업 정보까지 만나보세요."
)
OG_IMAGE = f"{BASE_URL}/og-image.png"
NAVER_VERIFICATION = "발급받은_인증키_입력"
TODAY = datetime.date.today().isoformat()

CATEGORIES = [
    {
        "slug": "",
        "nav_name": "힐링허브",
        "title": "힐링허브 | 마사지·바디테라피·뷰티·건강 전문 가이드",
        "description": SITE_DESCRIPTION,
        "summary": "마사지·바디테라피·피부·뷰티·남성 건강의 실질적인 관리 기준과 업계·취업 정보를 한곳에서 정리합니다.",
        "points": [
            "검색 의도에 맞춘 핵심 해결책과 검증된 관리 기준 우선 제시",
            "카테고리별 시술·케어 원리, 권장 주기, 주의사항 비교 제공",
            "테라피 업계 동향, 미용·성형 트렌드, 테라피스트 구인·취업 정보 수록",
        ],
        "faqs": [
            {
                "q": "힐링허브에서는 어떤 정보를 다루나요?",
                "a": "방문마사지, 바디테라피, 피부·뷰티, 남성건강, 미용·성형, 업계 및 테라피스트 취업 뉴스를 다루며 실제 선택 기준과 원리를 중심으로 정리합니다.",
            },
            {
                "q": "콘텐츠는 어떤 기준으로 구성되나요?",
                "a": "단순 홍보 문구 대신 원인 분석, 비교 기준, 실전 체크리스트, 자주 묻는 질문(Q&A) 구조로 작성해 이용자가 찾는 문제를 빠르게 해결하도록 구성합니다.",
            },
        ],
    },
    {
        "slug": "home-massage",
        "nav_name": "방문마사지",
        "title": "방문마사지 선택 기준과 코스별 근육 이완 효과 | 힐링허브",
        "description": "출장·방문마사지 이용 전 반드시 확인해야 할 테라피스트 자격 기준과 스웨디시·아로마·스포츠 관리별 피로 회복 원리, 합리적인 가격 비교 가이드를 정리했습니다.",
        "summary": "방문마사지 이용 전 테라피스트 경력·압 조절 기준과 코스별(스웨디시·아로마·스포츠) 피로 회복 차이를 먼저 확인하세요.",
        "points": [
            "예약 전 확인 항목: 관리 시간(60/90/120분), 압 강도 조절 가능 여부, 추가 비용 고지 투명성",
            "코스별 특징: 스웨디시(근막·신경 이완), 아로마(향·순환 보조), 스포츠(국소 긴장 완화)",
            "무리한 강압 피하기: 통증이 날카롭게 퍼지거나 다음 날 멍이 심하게 들면 강도를 낮춰야 함",
        ],
        "faqs": [
            {
                "q": "방문마사지 코스는 60분과 90분 중 무엇이 적당한가요?",
                "a": "특정 부위(어깨·등 또는 다리) 집중 이완이면 60분, 전신 순환과 경직 해소를 원하면 90분 이상이 적합합니다.",
            },
            {
                "q": "관리 중 통증이 심하면 어떻게 해야 하나요?",
                "a": "참기 어려운 통증은 근육 보호 반사를 유발해 오히려 뭉침을 키울 수 있으므로 즉시 테라피스트에게 압을 낮춰달라고 요청해야 합니다.",
            },
        ],
    },
    {
        "slug": "body-therapy",
        "nav_name": "바디테라피",
        "title": "만성 통증과 체형 불균형을 잡는 바디테라피 원리 | 힐링허브",
        "description": "거북목, 승모근 뭉침, 하체 부종 등 부위별 통증 원인을 분석하고 근막 이완, 림프 순환, 아로마 테라피 등 실전 바디 케어 솔루션을 제시합니다.",
        "summary": "목·어깨·허리·하체 부종의 반복 원인을 파악하고 근막 이완과 생활 습관 교정을 병행하는 바디테라피 기준을 안내합니다.",
        "points": [
            "장시간 좌식·스마트폰 자세는 승모근·흉쇄유돌근 과긴장과 장요근 단축을 유발",
            "단발성 마사지보다 주 1~2회 관리와 가벼운 스트레칭·보행 습관 병행이 유지력에 유리",
            "급성 염증, 발열, 피부 질환 부위는 온열 및 강한 압박 관리를 피해야 함",
        ],
        "faqs": [
            {
                "q": "바디테라피는 얼마나 자주 받는 것이 좋나요?",
                "a": "뭉침이 심한 초기에는 주 1회 내외로 시작하고, 상태가 안정되면 2~3주 간격과 일상 스트레칭으로 유지하는 방식이 일반적입니다.",
            },
            {
                "q": "마사지 후 몸이 노곤하거나 뻐근한 이유는 무엇인가요?",
                "a": "혈류 변화와 근육 이완 과정에서 일시적인 피로감이나 근육통이 나타날 수 있으며, 충분한 수분 섭취와 휴식이 도움이 됩니다.",
            },
        ],
    },
    {
        "slug": "skin-beauty",
        "nav_name": "피부·뷰티",
        "title": "피부 장벽 회복과 성분별 맞춤 스킨케어 가이드 | 힐링허브",
        "description": "계절별 피부 트러블 원인과 에스테틱 관리 노하우를 다룹니다. 화장품 핵심 성분 분석부터 피부 타입별 홈케어 루틴까지 검증된 뷰티 정보를 확인하세요.",
        "summary": "피부 장벽 손상 원인을 줄이고 세라마이드·판테놀·진정 성분과 자외선 차단을 중심으로 루틴을 단순화하는 것이 핵심입니다.",
        "points": [
            "트러블 반복 시 각질 제거·고함량 제품 중복 사용을 멈추고 세정·보습·자외선 차단부터 점검",
            "건성·민감성은 장벽 지질 보충 성분, 지성·복합성은 과도한 유분·모공 막힘 유발 제형 회피가 중요",
            "에스테틱 관리 후에는 자극성 필링과 사우나·열감 노출을 일정 기간 피해야 함",
        ],
        "faqs": [
            {
                "q": "피부 트러블이 생겼을 때 가장 먼저 줄여야 할 습관은 무엇인가요?",
                "a": "잦은 세안, 강한 스크럽, 여러 기능성 제품의 동시 사용을 줄여 피부 장벽 자극을 최소화하는 것이 우선입니다.",
            },
            {
                "q": "홈케어와 에스테틱 관리는 어떻게 병행하나요?",
                "a": "일상은 순한 보습과 자외선 차단으로 유지하고, 순환·결 정돈이 필요한 시점에 에스테틱 관리를 보완적으로 활용합니다.",
            },
        ],
    },
    {
        "slug": "mens-health",
        "nav_name": "남성건강",
        "title": "3050 직장인을 위한 남성 활력·피로 회복 건강 백서 | 힐링허브",
        "description": "만성 피로, 전립선·비뇨기 관리, 스트레스성 수면 장애 등 남성들이 겪는 주요 건강 고민의 원인과 생활 습관 개선법, 맞춤형 바디 케어 기준을 안내합니다.",
        "summary": "수면 부족, 스트레스, 복부 비만, 좌식 생활은 남성 피로와 컨디션 저하의 핵심 요인으로 수면·운동·영양 균형이 우선입니다.",
        "points": [
            "카페인·야식·음주 패턴을 조정해 수면의 질과 회복 시간을 확보",
            "하체 근력 운동과 유산소 운동을 병행해 대사 지표와 혈류 순환 개선",
            "배뇨 불편감이나 지속적 무기력 등 이상 신호는 생활 관리와 함께 전문 진료를 병행",
        ],
        "faqs": [
            {
                "q": "주말 몰아자기로 평일 만성 피로를 회복할 수 있나요?",
                "a": "단기 피로에는 일부 도움이 되지만 기상 시간 편차가 커지면 수면 리듬이 흐트러질 수 있어 평일 수면 시간 확보가 더 중요합니다.",
            },
            {
                "q": "남성 건강 관리에서 가장 기본이 되는 습관은 무엇인가요?",
                "a": "규칙적인 수면, 하체 중심의 꾸준한 신체 활동, 음주·흡연 절제, 정기 건강검진 확인이 기본입니다.",
            },
        ],
    },
    {
        "slug": "aesthetic-surgery",
        "nav_name": "미용·성형",
        "title": "시술 전 필수 체크: 미용·성형 트렌드와 회복 관리 | 힐링허브",
        "description": "리프팅, 레이저 토닝 등 최신 미용 시술의 작용 원리와 부작용 예방법을 객관적으로 비교합니다. 시술 후 붓기 관리 및 회복 기간별 주의사항을 정리했습니다.",
        "summary": "시술·수술 전에는 기대 효과뿐 아니라 다운타임, 붓기·멍 경과, 피부·조직 반응 가능성을 함께 비교하고 사후 관리 수칙을 지켜야 합니다.",
        "points": [
            "장비·시술명보다 내 피부 두께·탄력·색소 양상에 맞는지와 시술 주기·강도 조절 기준을 확인",
            "시술 직후에는 고온 환경(사우나·찜질), 음주, 격한 운동, 자극적 화장품 사용을 제한",
            "붓기·통증·붉어짐이 예상 범위를 벗어나거나 악화되면 시술 기관에 즉시 문의",
        ],
        "faqs": [
            {
                "q": "시술 전 상담에서 반드시 확인해야 할 사항은 무엇인가요?",
                "a": "적응증 적합 여부, 예상 회복 기간, 발생할 수 있는 부작용과 사후 관리 방법, 추가 회차 필요 여부를 명확히 확인해야 합니다.",
            },
            {
                "q": "시술 후 붓기 관리는 어떻게 하는 것이 좋나요?",
                "a": "시술 종류에 따른 냉·온찜질 안내를 따르고, 염분을 줄이며 머리를 살짝 높게 유지하는 등 안내된 회복 수칙을 준수합니다.",
            },
        ],
    },
    {
        "slug": "news",
        "nav_name": "뉴스",
        "title": "테라피 업계 동향 및 테라피스트 구인·취업 뉴스 | 힐링허브",
        "description": "국내외 웰니스·뷰티 산업 트렌드, 스파·에스테틱 창업 및 운영 인사이트, 검증된 테라피스트 채용·취업 시장 동향을 빠르게 전달합니다.",
        "summary": "웰니스·뷰티 시장 변화와 샵 운영 기준, 테라피스트 채용 조건 및 실무 역량 트렌드를 정리해 구직자와 운영자 모두에게 실질적 기준을 제공합니다.",
        "points": [
            "구직 시 확인 사항: 근무 형태(정규·파트·위탁 등), 급여·인센티브 산정 기준, 교육 지원 및 근무 시간",
            "운영·창업 시 확인 사항: 위생·안전 기준, 고객 응대 매뉴얼, 재방문율 중심의 서비스 품질 관리",
            "단순 과장 공고보다 실제 근무 조건과 경력 성장 경로가 명확한 정보를 선별",
        ],
        "faqs": [
            {
                "q": "테라피스트 취업 공고를 볼 때 가장 먼저 확인할 점은 무엇인가요?",
                "a": "근무 시간과 휴무 체계, 기본급·수당 구조, 면접 및 실습 안내의 투명성, 실제 현장 근무 환경을 먼저 확인하는 것이 좋습니다.",
            },
            {
                "q": "초보 테라피스트가 실무 역량을 키우려면 무엇이 중요한가요?",
                "a": "기본 해부학·근육 위치 이해, 일정한 압과 자세 유지, 고객 컨디션 파악 및 소통 습관을 체계적으로 쌓는 것이 중요합니다.",
            },
        ],
    },
]

CATEGORY_MAP = {cat["slug"]: cat for cat in CATEGORIES if cat["slug"] != ""}


def normalize_domain_url(url: str) -> str:
    """healinghub.pages.dev 등 잘못된 호스트가 들어오면 BASE_URL로 치환합니다."""
    return url.replace("https://healinghub.pages.dev", BASE_URL).replace(
        "http://healinghub.pages.dev", BASE_URL
    )


def load_posts(posts_path: Path) -> list[dict]:
    if not posts_path.exists():
        return []
    raw_text = normalize_domain_url(posts_path.read_text(encoding="utf-8"))
    data = json.loads(raw_text)
    if not isinstance(data, list):
        raise ValueError("posts.json 최상위 구조는 배열([])이어야 합니다.")

    valid_posts = []
    for post in data:
        cat_slug = post.get("category_slug", "").strip()
        slug = post.get("slug", "").strip()
        if cat_slug not in CATEGORY_MAP:
            raise ValueError(f"알 수 없는 category_slug입니다: '{cat_slug}' (글 slug: '{slug}')")
        if not slug:
            raise ValueError("게시글의 'slug' 값이 비어 있습니다.")
        valid_posts.append(post)
    return valid_posts


def build_common_json_ld() -> str:
    nav_items = []
    for idx, cat in enumerate(CATEGORIES, start=1):
        url = f"{BASE_URL}/" if cat["slug"] == "" else f"{BASE_URL}/{cat['slug']}/"
        nav_items.append(
            {
                "@type": "SiteNavigationElement",
                "position": idx,
                "name": cat["nav_name"],
                "url": url,
            }
        )

    payload = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": f"{BASE_URL}/#website",
                "url": f"{BASE_URL}/",
                "name": SITE_NAME,
                "description": SITE_DESCRIPTION,
                "inLanguage": "ko-KR",
                "publisher": {"@id": f"{BASE_URL}/#organization"},
            },
            {
                "@type": "Organization",
                "@id": f"{BASE_URL}/#organization",
                "name": SITE_NAME,
                "url": f"{BASE_URL}/",
                "logo": {
                    "@type": "ImageObject",
                    "url": OG_IMAGE,
                    "width": 1200,
                    "height": 630,
                },
            },
            {
                "@type": "ItemList",
                "@id": f"{BASE_URL}/#navigation",
                "name": "주요 카테고리",
                "itemListElement": nav_items,
            },
        ],
    }
    return normalize_domain_url(json.dumps(payload, ensure_ascii=False, indent=2))


def build_category_json_ld(cat: dict) -> str:
    is_home = cat["slug"] == ""
    page_url = f"{BASE_URL}/" if is_home else f"{BASE_URL}/{cat['slug']}/"

    breadcrumbs = [
        {"@type": "ListItem", "position": 1, "name": SITE_NAME, "item": f"{BASE_URL}/"}
    ]
    if not is_home:
        breadcrumbs.append(
            {"@type": "ListItem", "position": 2, "name": cat["nav_name"], "item": page_url}
        )

    faq_entities = [
        {
            "@type": "Question",
            "name": item["q"],
            "acceptedAnswer": {"@type": "Answer", "text": item["a"]},
        }
        for item in cat.get("faqs", [])
    ]

    payload = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "BreadcrumbList", "itemListElement": breadcrumbs},
            {
                "@type": "Article",
                "headline": cat["title"],
                "description": cat["description"],
                "image": OG_IMAGE,
                "datePublished": TODAY,
                "dateModified": TODAY,
                "author": {
                    "@type": "Organization",
                    "name": f"{SITE_NAME} 에디토리얼 팀",
                    "url": f"{BASE_URL}/",
                },
                "publisher": {"@id": f"{BASE_URL}/#organization"},
                "mainEntityOfPage": {"@type": "WebPage", "@id": page_url},
            },
            {"@type": "FAQPage", "mainEntity": faq_entities},
        ],
    }
    return normalize_domain_url(json.dumps(payload, ensure_ascii=False, indent=2))


def build_post_json_ld(post: dict, cat: dict) -> str:
    cat_url = f"{BASE_URL}/{cat['slug']}/"
    post_url = f"{BASE_URL}/{cat['slug']}/{post['slug']}/"
    pub_date = post.get("date_published") or TODAY
    mod_date = post.get("date_modified") or pub_date

    breadcrumbs = [
        {"@type": "ListItem", "position": 1, "name": SITE_NAME, "item": f"{BASE_URL}/"},
        {"@type": "ListItem", "position": 2, "name": cat["nav_name"], "item": cat_url},
        {"@type": "ListItem", "position": 3, "name": post["title"], "item": post_url},
    ]

    faq_entities = [
        {
            "@type": "Question",
            "name": item["q"],
            "acceptedAnswer": {"@type": "Answer", "text": item["a"]},
        }
        for item in post.get("faqs", [])
    ]

    graph = [
        {"@type": "BreadcrumbList", "itemListElement": breadcrumbs},
        {
            "@type": "Article",
            "headline": post["title"],
            "description": post["description"],
            "articleSection": cat["nav_name"],
            "image": OG_IMAGE,
            "datePublished": pub_date,
            "dateModified": mod_date,
            "author": {
                "@type": "Organization",
                "name": f"{SITE_NAME} 에디토리얼 팀",
                "url": f"{BASE_URL}/",
            },
            "publisher": {"@id": f"{BASE_URL}/#organization"},
            "mainEntityOfPage": {"@type": "WebPage", "@id": post_url},
        },
    ]
    if faq_entities:
        graph.append({"@type": "FAQPage", "mainEntity": faq_entities})

    payload = {"@context": "https://schema.org", "@graph": graph}
    return normalize_domain_url(json.dumps(payload, ensure_ascii=False, indent=2))


def render_nav(active_slug: str) -> str:
    links = []
    for cat in CATEGORIES:
        slug = cat["slug"]
        href = "/" if slug == "" else f"/{slug}/"
        current = ' aria-current="page" class="active"' if slug == active_slug else ""
        links.append(f'<a href="{href}"{current}>{html.escape(cat["nav_name"])}</a>')
    return "\n      ".join(links)


def render_head(title: str, description: str, canonical: str, page_json_ld: str) -> str:
    canonical_clean = normalize_domain_url(canonical)
    title_esc = html.escape(normalize_domain_url(title))
    desc_esc = html.escape(normalize_domain_url(description))
    common_ld = build_common_json_ld()

    return f"""<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title_esc}</title>
  <meta name="description" content="{desc_esc}" />
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large" />
  <link rel="canonical" href="{canonical_clean}" />

  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="{SITE_NAME}" />
  <meta property="og:locale" content="ko_KR" />
  <meta property="og:title" content="{title_esc}" />
  <meta property="og:description" content="{desc_esc}" />
  <meta property="og:url" content="{canonical_clean}" />
  <meta property="og:image" content="{OG_IMAGE}" />

  <meta name="naver-site-verification" content="{NAVER_VERIFICATION}" />

  <script type="application/ld+json">
{common_ld}
  </script>

  <script type="application/ld+json">
{page_json_ld}
  </script>

  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Malgun Gothic", sans-serif; line-height: 1.65; margin: 0; color: #1f2937; background: #f9fafb; }}
    header {{ background: #ffffff; border-bottom: 1px solid #e5e7eb; padding: 16px 24px; }}
    .wrap {{ max-width: 920px; margin: 0 auto; }}
    .brand {{ font-size: 1.25rem; font-weight: 700; color: #111827; text-decoration: none; }}
    nav {{ display: flex; flex-wrap: wrap; gap: 12px; margin-top: 12px; }}
    nav a {{ text-decoration: none; color: #374151; font-size: 0.95rem; padding: 4px 8px; border-radius: 6px; }}
    nav a.active {{ background: #111827; color: #ffffff; }}
    main {{ padding: 28px 24px 56px; }}
    section {{ background: #ffffff; border: 1px solid #e5e7eb; border-radius: 10px; padding: 20px 24px; margin-bottom: 20px; }}
    h1 {{ margin: 0 0 10px; font-size: 1.6rem; color: #111827; }}
    h2 {{ margin: 0 0 12px; font-size: 1.2rem; color: #111827; }}
    h3 {{ margin: 0 0 6px; font-size: 1.02rem; color: #111827; }}
    .badge {{ display: inline-block; font-size: 0.8rem; background: #eef2ff; color: #1e40af; padding: 2px 8px; border-radius: 999px; margin-bottom: 8px; font-weight: 600; }}
    .summary {{ background: #f3f4f6; padding: 14px 16px; border-radius: 8px; font-weight: 500; }}
    .post-list {{ list-style: none; padding: 0; margin: 0; }}
    .post-list li {{ padding: 10px 0; border-top: 1px solid #f3f4f6; }}
    .post-list li:first-child {{ border-top: none; padding-top: 0; }}
    .post-list a {{ color: #111827; font-weight: 600; text-decoration: none; }}
    .post-list a:hover {{ text-decoration: underline; }}
    .faq-item {{ padding: 12px 0; border-top: 1px solid #f3f4f6; }}
    .faq-item:first-child {{ border-top: none; padding-top: 0; }}
    footer {{ text-align: center; color: #6b7280; font-size: 0.875rem; padding: 24px; }}
  </style>
</head>"""


def render_category_html(cat: dict, cat_posts: list[dict]) -> str:
    is_home = cat["slug"] == ""
    canonical = f"{BASE_URL}/" if is_home else f"{BASE_URL}/{cat['slug']}/"
    nav_html = render_nav(cat["slug"])

    points_html = "\n        ".join(
        f"<li>{html.escape(normalize_domain_url(pt))}</li>" for pt in cat["points"]
    )
    faqs_html = "\n        ".join(
        f"""<div class="faq-item">
          <h3>Q. {html.escape(normalize_domain_url(item["q"]))}</h3>
          <p>A. {html.escape(normalize_domain_url(item["a"]))}</p>
        </div>"""
        for item in cat.get("faqs", [])
    )

    posts_section = ""
    if cat_posts:
        items_html = "\n          ".join(
            f'<li><a href="/{html.escape(p["category_slug"])}/{html.escape(p["slug"])}/">{html.escape(normalize_domain_url(p["title"]))}</a></li>'
            for p in cat_posts
        )
        posts_section = f"""
    <section>
      <h2>등록된 가이드 글</h2>
      <ul class="post-list">
          {items_html}
      </ul>
    </section>"""

    head_html = render_head(
        title=cat["title"],
        description=cat["description"],
        canonical=canonical,
        page_json_ld=build_category_json_ld(cat),
    )

    return f"""<!DOCTYPE html>
<html lang="ko">
{head_html}
<body>
  <header>
    <div class="wrap">
      <a class="brand" href="/">{SITE_NAME}</a>
      <nav aria-label="주요 카테고리">
      {nav_html}
      </nav>
    </div>
  </header>

  <main class="wrap">
    <section>
      <h1>{html.escape(normalize_domain_url(cat["title"]))}</h1>
      <p class="summary">{html.escape(normalize_domain_url(cat["summary"]))}</p>
    </section>
{posts_section}
    <section>
      <h2>핵심 체크포인트 및 관리 기준</h2>
      <ul>
        {points_html}
      </ul>
    </section>

    <section>
      <h2>자주 묻는 질문 (Q&amp;A)</h2>
      {faqs_html}
    </section>
  </main>

  <footer>
    <p>{SITE_NAME} ({BASE_URL}) · 최종 업데이트: {TODAY}</p>
  </footer>
</body>
</html>
"""


def render_post_html(post: dict, cat: dict) -> str:
    cat_slug = post["category_slug"]
    slug = post["slug"]
    canonical = f"{BASE_URL}/{cat_slug}/{slug}/"
    nav_html = render_nav(cat_slug)
    pub_date = post.get("date_published") or TODAY

    sections_html = []
    for sec in post.get("sections", []):
        heading_html = (
            f"<h2>{html.escape(normalize_domain_url(sec['heading']))}</h2>"
            if sec.get("heading")
            else ""
        )
        paras_html = "\n        ".join(
            f"<p>{html.escape(normalize_domain_url(p))}</p>" for p in sec.get("paragraphs", [])
        )
        bullets_html = ""
        if sec.get("bullets"):
            lis = "\n          ".join(
                f"<li>{html.escape(normalize_domain_url(b))}</li>" for b in sec["bullets"]
            )
            bullets_html = f"\n        <ul>\n          {lis}\n        </ul>"
        sections_html.append(f"""    <section>
      {heading_html}
      {paras_html}{bullets_html}
    </section>""")

    faqs_html = "\n        ".join(
        f"""<div class="faq-item">
          <h3>Q. {html.escape(normalize_domain_url(item["q"]))}</h3>
          <p>A. {html.escape(normalize_domain_url(item["a"]))}</p>
        </div>"""
        for item in post.get("faqs", [])
    )

    faq_section = (
        f"""
    <section>
      <h2>자주 묻는 질문 (Q&amp;A)</h2>
      {faqs_html}
    </section>"""
        if faqs_html
        else ""
    )

    head_html = render_head(
        title=f"{post['title']} | {SITE_NAME}",
        description=post["description"],
        canonical=canonical,
        page_json_ld=build_post_json_ld(post, cat),
    )

    return f"""<!DOCTYPE html>
<html lang="ko">
{head_html}
<body>
  <header>
    <div class="wrap">
      <a class="brand" href="/">{SITE_NAME}</a>
      <nav aria-label="주요 카테고리">
      {nav_html}
      </nav>
    </div>
  </header>

  <main class="wrap">
    <section>
      <span class="badge">{html.escape(cat["nav_name"])} · {html.escape(pub_date)}</span>
      <h1>{html.escape(normalize_domain_url(post["title"]))}</h1>
      <p class="summary">{html.escape(normalize_domain_url(post["summary"]))}</p>
    </section>

{chr(10).join(sections_html)}
{faq_section}
  </main>

  <footer>
    <p>{SITE_NAME} ({BASE_URL}) · <a href="/{html.escape(cat_slug)}/">{html.escape(cat["nav_name"])} 목록으로</a></p>
  </footer>
</body>
</html>
"""


def write_sitemap_and_robots(out_dir: Path, posts: list[dict]) -> None:
    urls = []
    for cat in CATEGORIES:
        loc = f"{BASE_URL}/" if cat["slug"] == "" else f"{BASE_URL}/{cat['slug']}/"
        priority = "1.0" if cat["slug"] == "" else "0.8"
        urls.append(
            f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{priority}</priority>\n  </url>"
        )

    for post in posts:
        loc = f"{BASE_URL}/{post['category_slug']}/{post['slug']}/"
        lastmod = post.get("date_modified") or post.get("date_published") or TODAY
        urls.append(
            f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{html.escape(lastmod)}</lastmod>\n    <priority>0.7</priority>\n  </url>"
        )

    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    (out_dir / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    robots_txt = (
        "User-agent: *\n"
        "Allow: /\n\n"
        "User-agent: Yeti\n"
        "Allow: /\n\n"
        f"Sitemap: {BASE_URL}/sitemap.xml\n"
    )
    (out_dir / "robots.txt").write_text(robots_txt, encoding="utf-8")


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    out_dir = base_dir / "dist"
    posts_file = base_dir / "posts.json"

    posts = load_posts(posts_file)
    posts_by_cat: dict[str, list[dict]] = {slug: [] for slug in CATEGORY_MAP}
    for post in posts:
        posts_by_cat[post["category_slug"]].append(post)

    for cat in CATEGORIES:
        slug = cat["slug"]
        target_dir = out_dir if slug == "" else out_dir / slug
        target_dir.mkdir(parents=True, exist_ok=True)
        cat_posts = [] if slug == "" else posts_by_cat.get(slug, [])
        html_content = render_category_html(cat, cat_posts)
        (target_dir / "index.html").write_text(html_content, encoding="utf-8")

    for post in posts:
        cat = CATEGORY_MAP[post["category_slug"]]
        post_dir = out_dir / post["category_slug"] / post["slug"]
        post_dir.mkdir(parents=True, exist_ok=True)
        post_html = render_post_html(post, cat)
        (post_dir / "index.html").write_text(post_html, encoding="utf-8")

    write_sitemap_and_robots(out_dir, posts)
    print(f"정적 사이트 생성 완료 ({BASE_URL}): {out_dir} (카테고리 {len(CATEGORIES)}개, 개별 글 {len(posts)}개)")


if __name__ == "__main__":
    main()