# -*- coding: utf-8 -*-
"""글자수 상자 (text.niceluckydays.com) 정적 페이지 생성기.

사용:  GA_ID=G-XXXXXXX python3 build.py
-> index.html, byte.html, instagram.html, convert.html, about.html, privacy.html, sitemap.xml
"""
import os

SITE = "글자수 상자"
HOST = "https://text.niceluckydays.com"
PUB = "ca-pub-7905972440351261"
GA_ID = os.environ.get("GA_ID", "")
CSS_VER = "2026-12-07a"
UPDATED = "2026년 12월 4일"
OUT = os.path.dirname(os.path.abspath(__file__))

FAMILY = [
    ("🧮", "계산기", "https://tools.niceluckydays.com/", "tools"),
    ("🔮", "운세", "https://fortune.niceluckydays.com/", "fortune"),
    ("🧠", "게임", "https://game.niceluckydays.com/", "game"),
    ("✨", "이모지", "https://emoji.niceluckydays.com/", "emoji"),
    ("✍️", "글자수", "https://text.niceluckydays.com/", "text"),
    ("🧪", "테스트", "https://test.niceluckydays.com/", "test"),
]

NAV = [
    ("index.html", "글자수", "글자수", "home"),
    ("byte.html", "바이트", "바이트", "byte"),
    ("instagram.html", "인스타", "인스타 줄바꿈", "instagram"),
    ("convert.html", "정리", "텍스트 정리", "convert"),
]


def family_bar(current):
    items = []
    for ico, label, href, key in FAMILY:
        cur = ' class="is-current" aria-current="page"' if key == current else ""
        items.append(
            '    <a href="%s"%s><span class="fb-ico" aria-hidden="true">%s</span>%s</a>'
            % (href, cur, ico, label)
        )
    return (
        '<nav class="family-bar" aria-label="같은 곳에서 만든 무료 사이트">\n'
        '  <div class="container family-bar-inner">\n'
        + "\n".join(items)
        + "\n  </div>\n</nav>"
    )


def site_header(active):
    nav = []
    for href, short, full, key in NAV:
        cls = ' class="is-active" aria-current="page"' if key == active else ""
        if short == full:
            label = full
        else:
            label = ('<span class="lbl-full">%s</span>'
                     '<span class="lbl-short">%s</span>') % (full, short)
        nav.append('<a href="%s"%s>%s</a>' % (href, cls, label))
    return """<a class="skip-link" href="#main">본문으로 바로가기</a>

%s

<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="%s 홈">
      <span class="brand-mark" aria-hidden="true">✍️</span>
      <span class="brand-name">%s</span>
    </a>
    <nav class="site-nav" aria-label="글자 도구 메뉴">
      %s
    </nav>
  </div>
</header>""" % (family_bar("text"), SITE, SITE, "".join(nav))


COUPANG_BANNER = '''<section class="coupang-banner" aria-label="쿠팡 파트너스 추천 특가 상품">
  <div class="container">
    <div class="cp-head">
      <div>
        <div class="cp-brand">
          <span class="cp-ad">AD</span>
          <img class="cp-logo" src="https://image7.coupangcdn.com/image/coupang/common/logo_coupang_w350.png" alt="coupang" width="86" height="18" loading="lazy">
          <span class="cp-title">오늘 많이 사는 쿠팡 특가</span>
        </div>
        <p class="cp-sub">가격·재고는 쿠팡에서 확인할 수 있어요</p>
      </div>
      <a class="cp-more" href="https://link.coupang.com/a/jcfRvK0oFg" target="_blank" rel="sponsored noopener noreferrer">골드박스 더 보기 →</a>
    </div>
    <ul class="cp-grid">
      <li class="cp-item">
        <a class="cp-card" href="https://link.coupang.com/a/jg6G4gheCa" target="_blank" rel="sponsored noopener noreferrer">
          <span class="cp-thumb"><img src="https://thumbnail8.coupangcdn.com/thumbnails/remote/492x492ex/image/retail/images/2026/06/03/11/7/da6f5ca4-2d72-49de-b890-200d633da0f7.jpg" alt="에이지투웨니스 시그니처 에센스 팩트 인텐스 커버 세트, 21N, 1개" width="200" height="200" loading="lazy"></span>
          <span class="cp-info">
            <span class="cp-name">에이지투웨니스 시그니처 에센스 팩트 인텐스 커버</span>
            <span class="cp-prices"><span class="cp-off">45%</span><span class="cp-price">20,900원</span></span>
            <img class="cp-rocket" src="https://image5.coupangcdn.com/image/rds/delivery_badge_ext/badge_1998ab96bf7.png" alt="로켓배송" height="13" loading="lazy">
          </span>
        </a>
      </li>
      <li class="cp-item">
        <a class="cp-card" href="https://link.coupang.com/a/jg6IlmoWSO" target="_blank" rel="sponsored noopener noreferrer">
          <span class="cp-thumb"><img src="https://thumbnail2.coupangcdn.com/thumbnails/remote/492x492ex/image/retail/images/43977781-93dc-41b3-ba16-050ecbec39eb14082933304488015757.png" alt="KitKat F1 초콜릿 3p, 36g, 3개" width="200" height="200" loading="lazy"></span>
          <span class="cp-info">
            <span class="cp-name">KitKat F1 초콜릿 3p, 36g, 3개</span>
            <span class="cp-prices"><span class="cp-off">28%</span><span class="cp-price">8,850원</span></span>
            <img class="cp-rocket" src="https://image5.coupangcdn.com/image/rds/delivery_badge_ext/badge_1998ab96bf7.png" alt="로켓배송" height="13" loading="lazy">
          </span>
        </a>
      </li>
      <li class="cp-item">
        <a class="cp-card" href="https://link.coupang.com/a/jg6JKFbQe4" target="_blank" rel="sponsored noopener noreferrer">
          <span class="cp-thumb"><img src="https://thumbnail8.coupangcdn.com/thumbnails/remote/492x492ex/image/retail/images/493960544712195-0665ed4a-462c-4f37-a23d-1f7d8a8da4e1.jpg" alt="크리넥스 안심 3겹 뽑아쓰는 천연펄프 키친타월, 140매, 4개" width="200" height="200" loading="lazy"></span>
          <span class="cp-info">
            <span class="cp-name">크리넥스 안심 3겹 뽑아쓰는 키친타월 140매 4개</span>
            <span class="cp-prices"><span class="cp-off">57%</span><span class="cp-price">6,280원</span></span>
            <img class="cp-rocket" src="https://image5.coupangcdn.com/image/rds/delivery_badge_ext/badge_1998ab96bf7.png" alt="로켓배송" height="13" loading="lazy">
          </span>
        </a>
      </li>
    </ul>
    <p class="cb-disclosure">이 페이지는 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</p>
  </div>
</section>'''

FOOTER = """<footer class="site-footer">
  <div class="container footer-inner">
    <div>
      <strong>글자수 상자</strong> · text.niceluckydays.com<br>
      붙여넣기만 하면 되는 무료 글자 도구. 회원가입·설치 없이 씁니다.
    </div>
    <div class="links">
      <a href="index.html">글자수 세기</a>
      <a href="byte.html">바이트 계산기</a>
      <a href="instagram.html">인스타 줄바꿈</a>
      <a href="convert.html">텍스트 정리</a>
      <a href="about.html">사이트 소개</a>
      <a href="privacy.html">개인정보처리방침</a>
    </div>
  </div>
</footer>"""


def head(title, desc, path, keywords, ld, extra=""):
    url = HOST + path
    ga = ""
    if GA_ID:
        ga = """<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', '%s');
</script>
""" % (GA_ID, GA_ID)
    return """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
%s<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="keywords" content="%s">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="author" content="%s">
<meta name="theme-color" content="#0f6b5c">
<link rel="canonical" href="%s">

<!-- Open Graph / Twitter -->
<meta property="og:type" content="website">
<meta property="og:site_name" content="%s">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s/assets/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%s">
<meta name="twitter:description" content="%s">
<meta name="twitter:image" content="%s/assets/og-cover.png">

<link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%%3E%%3Crect width='64' height='64' rx='16' fill='%%230f6b5c'/%%3E%%3Ctext x='32' y='46' font-size='34' text-anchor='middle'%%3E%%E2%%9C%%8D%%EF%%B8%%8F%%3C/text%%3E%%3C/svg%%3E">
<link rel="stylesheet" href="styles.css?v=%s">

<!-- Google AdSense -->
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s" crossorigin="anonymous"></script>

<script type="application/ld+json">
%s
</script>
%s</head>
<body>
""" % (ga, title, desc, keywords, SITE, url, SITE, title, desc, url, HOST,
       title, desc, HOST, CSS_VER, PUB, ld, extra)


def ad(slot, pos):
    return """  <div class="ad-slot" aria-label="광고">
    <ins class="adsbygoogle"
         style="display:block"
         data-ad-client="%s"
         data-ad-slot="%s"
         data-ad-format="auto"
         data-full-width-responsive="true"></ins>
    <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
  </div>""" % (PUB, slot)


def page(title, desc, path, keywords, ld, body, active, scripts=""):
    html = head(title, desc, path, keywords, ld)
    html += site_header(active) + "\n\n"
    html += body
    html += "\n\n" + COUPANG_BANNER
    html += "\n\n" + FOOTER
    html += '\n<script src="app.js?v=%s"></script>\n%s</body>\n</html>\n' % (CSS_VER, scripts)
    return html


# ------------------------------------------------------------------ 홈
HOME_LD = """{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebSite",
      "@id": "https://text.niceluckydays.com/#website",
      "url": "https://text.niceluckydays.com/",
      "name": "글자수 상자",
      "inLanguage": "ko-KR",
      "description": "공백 포함·제외 글자수, 바이트, 원고지 매수, 단어수, 읽기 시간을 붙여넣기 한 번에 세는 무료 글자수 세기 사이트."
    },
    {
      "@type": "WebApplication",
      "@id": "https://text.niceluckydays.com/#app",
      "name": "무료 글자수 세기",
      "url": "https://text.niceluckydays.com/",
      "applicationCategory": "UtilitiesApplication",
      "operatingSystem": "Web",
      "inLanguage": "ko-KR",
      "isAccessibleForFree": true,
      "offers": { "@type": "Offer", "price": "0", "priceCurrency": "KRW" },
      "featureList": [
        "공백 포함 글자수와 공백 제외 글자수 동시 계산",
        "한글 2바이트(EUC-KR)와 3바이트(UTF-8) 바이트 계산",
        "단어수, 줄수, 200자 원고지 매수 계산",
        "예상 읽기 시간과 말하기 시간",
        "자소서 목표 글자수 게이지",
        "입력 내용 브라우저 자동 임시저장"
      ]
    },
    {
      "@type": "FAQPage",
      "@id": "https://text.niceluckydays.com/#faq",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "글자수는 공백을 포함해서 세나요?",
          "acceptedAnswer": { "@type": "Answer", "text": "사이트마다 다릅니다. 자소서·보고서는 보통 공백 포함 글자수를 쓰고, 일부 공공기관과 학교 과제는 공백 제외를 씁니다. 이 사이트는 두 숫자를 동시에 보여주니 제출처 기준에 맞는 쪽을 보면 됩니다." }
        },
        {
          "@type": "Question",
          "name": "한글 한 글자는 몇 바이트인가요?",
          "acceptedAnswer": { "@type": "Answer", "text": "EUC-KR(CP949)에서는 한글 1자가 2바이트, UTF-8에서는 3바이트입니다. 영문·숫자·공백은 두 방식 모두 1바이트입니다. 나이스 생기부처럼 바이트 제한이 있는 곳은 보통 한글 3바이트(UTF-8) 기준입니다." }
        },
        {
          "@type": "Question",
          "name": "200자 원고지 매수는 어떻게 계산하나요?",
          "acceptedAnswer": { "@type": "Answer", "text": "글자수를 200으로 나누면 됩니다. 공백 포함 1,000자면 5매, 1,050자면 5.25매입니다. 원고지를 실제로 넘길 때는 올림해서 6장이 필요합니다." }
        },
        {
          "@type": "Question",
          "name": "입력한 글이 서버에 저장되나요?",
          "acceptedAnswer": { "@type": "Answer", "text": "아니요. 모든 계산은 브라우저 안에서만 이루어지고 글은 어디로도 전송되지 않습니다. 다만 새로고침해도 글이 남도록 이 브라우저의 임시저장소(localStorage)에만 보관합니다. 지우기 버튼을 누르면 저장된 내용도 함께 지워집니다." }
        },
        {
          "@type": "Question",
          "name": "읽기 시간과 말하기 시간은 어떤 기준인가요?",
          "acceptedAnswer": { "@type": "Answer", "text": "한국어 읽기를 분당 500자, 발표 말하기를 분당 350자로 잡고 계산합니다. 실제 시간은 글의 난이도와 말하는 속도에 따라 달라지니 대략적인 기준으로 보세요." }
        },
        {
          "@type": "Question",
          "name": "휴대폰에서도 쓸 수 있나요?",
          "acceptedAnswer": { "@type": "Answer", "text": "네. 같은 주소를 휴대폰 브라우저로 열면 그대로 동작합니다. 카카오톡·메모 앱에서 글을 복사해 붙여넣으면 글자수가 바로 계산됩니다." }
        }
      ]
    }
  ]
}"""

HOME_BODY = """<main id="main">
<section class="hero container">
  <span class="eyebrow">무료 · 회원가입 없음</span>
  <h1>무료 글자수 세기 – <em>붙여넣으면 바로</em> 공백·바이트까지</h1>
  <p class="lede">자소서, 블로그, 인스타그램, 학교 과제. 글자수 맞출 때마다 다른 사이트를 찾지 마세요. 글을 붙여넣기만 하면 공백 포함·제외 글자수, 한글 바이트, 200자 원고지 매수, 읽는 시간까지 한 화면에 나옵니다. 입력한 글은 서버로 보내지 않고 브라우저 안에서만 셉니다.</p>
  <ul class="badges">
    <li>입력 즉시 계산</li>
    <li>서버 전송 없음</li>
    <li>새로고침해도 자동 임시저장</li>
  </ul>
</section>

<section class="tool container" aria-labelledby="toolTitle">
  <div class="tool-card">
    <div class="tool-head">
      <h2 id="toolTitle">글자수 세기</h2>
      <span class="hint">Ctrl+V로 붙여넣으면 바로 계산됩니다</span>
    </div>
    <label class="sr-only" for="textInput">글자수를 셀 글</label>
    <textarea id="textInput" placeholder="여기에 글을 붙여넣거나 직접 입력하세요.&#10;&#10;공백 포함·제외 글자수, 한글 2·3바이트, 단어수, 줄수, 원고지 매수, 읽기 시간이 아래에 바로 나옵니다."></textarea>
    <div class="tool-actions">
      <button class="btn btn-primary" id="copyBtn" type="button">📋 전체 복사</button>
      <button class="btn" id="clearBtn" type="button">지우기</button>
      <span class="save-state" id="saveState"><span class="dot"></span><span class="txt">자동 저장 켜짐</span></span>
    </div>

    <div class="stats" id="statGrid">
      <div class="stat is-key"><span class="label">공백 포함</span><span class="value" id="statWithSpace">0<small>자</small></span></div>
      <div class="stat"><span class="label">공백 제외</span><span class="value" id="statNoSpace">0<small>자</small></span></div>
      <div class="stat"><span class="label">단어수</span><span class="value" id="statWords">0<small>개</small></span></div>
      <div class="stat"><span class="label">줄수</span><span class="value" id="statLines">0<small>줄</small></span></div>
      <div class="stat"><span class="label">바이트 (EUC-KR)</span><span class="value" id="statByteEuc">0<small>B</small></span></div>
      <div class="stat"><span class="label">바이트 (UTF-8)</span><span class="value" id="statByteUtf8">0<small>B</small></span></div>
      <div class="stat"><span class="label">원고지 200자</span><span class="value" id="statManuscript">0.0<small>매</small></span></div>
      <div class="stat"><span class="label">읽기 시간</span><span class="value" id="statRead">0초</span></div>
      <div class="stat"><span class="label">말하기 시간</span><span class="value" id="statSpeak">0초</span></div>
    </div>

    <div class="goal">
      <div class="goal-top">
        <label for="goalInput">목표 글자수</label>
        <input id="goalInput" type="number" min="1" inputmode="numeric" placeholder="예: 1000">
        <div class="goal-presets">
          <button class="chip" type="button" data-goal="500">500자</button>
          <button class="chip" type="button" data-goal="800">800자</button>
          <button class="chip" type="button" data-goal="1000">1,000자</button>
          <button class="chip" type="button" data-goal="1500">1,500자</button>
          <button class="chip" type="button" data-goal="2000">2,000자</button>
        </div>
      </div>
      <div class="gauge" role="progressbar" aria-label="목표 글자수 진행률" aria-valuemin="0" aria-valuemax="100"><div class="gauge-fill" id="gaugeFill"></div></div>
      <div class="goal-bottom">
        <span id="gaugeText">목표 글자수를 넣으면 진행률이 보여요.</span>
        <span id="gaugeLeft"></span>
      </div>
    </div>
  </div>

""" + ad("6595337008", "top") + """
</section>

<section class="section container" aria-labelledby="otherTitle">
  <div class="section-head">
    <h2 id="otherTitle">글자수 말고도 필요할 때</h2>
    <p>바이트 제한, 인스타 줄바꿈, 지저분한 텍스트 정리까지 한 사이트에서 끝냅니다.</p>
  </div>
  <div class="tools-grid">
    <a class="tool-link" href="byte.html">
      <span class="ico" aria-hidden="true">🔢</span>
      <h3>무료 바이트 계산기</h3>
      <p>생기부 세특 1,500B, 행특 1,500B, 진로활동 2,100B와 공기업 자소서 바이트를 실시간으로 확인합니다.</p>
      <span class="more">바이트 세러 가기 →</span>
    </a>
    <a class="tool-link" href="instagram.html">
      <span class="ico" aria-hidden="true">📷</span>
      <h3>인스타·스레드 줄바꿈</h3>
      <p>빈 줄이 사라지지 않게 점자 공백으로 바꾸고, 해시태그 30개 제한까지 같이 셉니다.</p>
      <span class="more">줄바꿈 변환기 →</span>
    </a>
    <a class="tool-link" href="convert.html">
      <span class="ico" aria-hidden="true">🧹</span>
      <h3>텍스트 정리 변환기</h3>
      <p>빈 줄·중복 줄·연속 공백 정리, 중복 줄 제거, 대소문자 변환, HTML 태그 제거를 한 번에.</p>
      <span class="more">텍스트 정리하기 →</span>
    </a>
  </div>
</section>

<section class="section container" id="guide" aria-labelledby="guideTitle">
  <div class="section-head">
    <h2 id="guideTitle">글자수, 어디까지 세고 있나요?</h2>
    <p>같은 글도 공백을 세느냐, 한글을 몇 바이트로 잡느냐에 따라 숫자가 달라집니다.</p>
  </div>
  <div class="guide-grid">
    <div class="guide-item">
      <h3>공백 포함 vs 공백 제외</h3>
      <p>공백 포함은 띄어쓰기와 줄바꿈을 모두 글자로 셉니다. 자소서·보고서·블로그는 대부분 공백 포함 기준이고, 일부 학교 과제와 공공기관 양식은 공백 제외를 씁니다. 두 숫자가 같이 나오니 제출처 기준만 확인하면 됩니다.</p>
    </div>
    <div class="guide-item">
      <h3>한글 1자 = 2바이트? 3바이트?</h3>
      <p>EUC-KR(CP949)은 한글 1자를 2바이트로, UTF-8은 3바이트로 셉니다. 영문·숫자·공백은 둘 다 1바이트입니다. 나이스 생기부와 요즘 자소서 시스템은 한글 3바이트 기준이 많아 UTF-8 숫자를 보면 됩니다.</p>
    </div>
    <div class="guide-item">
      <h3>원고지 200자 매수</h3>
      <p>글자수를 200으로 나눈 값입니다. 공백 포함 1,000자면 5매, 1,050자면 5.25매입니다. 실제로 원고지를 제출할 때는 소수점을 올려 6장을 준비합니다.</p>
    </div>
  </div>

  <div class="section-head" style="margin-top:26px">
    <h2>상황별로 몇 자가 맞을까</h2>
    <p>제출처 안내문이 있으면 그쪽이 우선입니다. 아래는 널리 쓰이는 기준입니다.</p>
  </div>
  <div class="table-wrap">
    <table>
      <caption class="sr-only">상황별 권장 글자수</caption>
      <thead><tr><th>상황</th><th>기준</th><th>비고</th></tr></thead>
      <tbody>
        <tr><td>공기업·대기업 자소서</td><td class="num">500 ~ 1,000자</td><td>문항마다 다르며 공백 포함 기준이 일반적</td></tr>
        <tr><td>나이스 세부능력·특기사항</td><td class="num">500자 (1,500B)</td><td>한글 3바이트 기준</td></tr>
        <tr><td>나이스 진로활동</td><td class="num">700자 (2,100B)</td><td>학교별로 조금 다를 수 있음</td></tr>
        <tr><td>인스타그램 캡션</td><td class="num">2,200자</td><td>해시태그는 30개까지</td></tr>
        <tr><td>스레드 한 게시물</td><td class="num">500자</td><td>넘으면 이어쓰기로 분리</td></tr>
        <tr><td>X(트위터)</td><td class="num">280자</td><td>한글은 2자당 1자로 계산되기도 함</td></tr>
        <tr><td>블로그 검색 노출용 글</td><td class="num">1,500 ~ 3,000자</td><td>주제에 따라 다르며 길이보다 내용이 우선</td></tr>
      </tbody>
    </table>
  </div>
</section>

<section class="section container" id="faq" aria-labelledby="faqTitle">
  <div class="section-head">
    <h2 id="faqTitle">자주 묻는 질문</h2>
  </div>
  <div class="faq">
    <details open><summary>글자수는 공백을 포함해서 세나요?</summary><p>사이트마다 다릅니다. 자소서·보고서는 보통 공백 포함 글자수를 쓰고, 일부 공공기관과 학교 과제는 공백 제외를 씁니다. 이 사이트는 두 숫자를 동시에 보여주니 제출처 기준에 맞는 쪽을 보면 됩니다.</p></details>
    <details><summary>한글 한 글자는 몇 바이트인가요?</summary><p>EUC-KR(CP949)에서는 한글 1자가 2바이트, UTF-8에서는 3바이트입니다. 영문·숫자·공백은 두 방식 모두 1바이트입니다. 나이스 생기부처럼 바이트 제한이 있는 곳은 보통 한글 3바이트(UTF-8) 기준입니다.</p></details>
    <details><summary>200자 원고지 매수는 어떻게 계산하나요?</summary><p>글자수를 200으로 나누면 됩니다. 공백 포함 1,000자면 5매, 1,050자면 5.25매입니다. 원고지를 실제로 넘길 때는 올림해서 6장이 필요합니다.</p></details>
    <details><summary>입력한 글이 서버에 저장되나요?</summary><p>아니요. 모든 계산은 브라우저 안에서만 이루어지고 글은 어디로도 전송되지 않습니다. 다만 새로고침해도 글이 남도록 이 브라우저의 임시저장소(localStorage)에만 보관합니다. 지우기 버튼을 누르면 저장된 내용도 함께 지워집니다.</p></details>
    <details><summary>읽기 시간과 말하기 시간은 어떤 기준인가요?</summary><p>한국어 읽기를 분당 500자, 발표 말하기를 분당 350자로 잡고 계산합니다. 실제 시간은 글의 난이도와 말하는 속도에 따라 달라지니 대략적인 기준으로 보세요.</p></details>
    <details><summary>휴대폰에서도 쓸 수 있나요?</summary><p>네. 같은 주소를 휴대폰 브라우저로 열면 그대로 동작합니다. 카카오톡·메모 앱에서 글을 복사해 붙여넣으면 글자수가 바로 계산됩니다.</p></details>
  </div>
  <p class="note">마지막 업데이트: %s · 모든 도구는 무료이며 회원가입이 없습니다. 광고 수익으로 운영합니다.</p>
</section>

<section class="container">
""" % UPDATED + ad("2808135239", "bottom") + """
</section>
</main>"""


# ------------------------------------------------------------------ 바이트
BYTE_LD = """{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebApplication",
      "@id": "https://text.niceluckydays.com/byte.html#app",
      "name": "무료 바이트(Byte) 계산기",
      "url": "https://text.niceluckydays.com/byte.html",
      "applicationCategory": "UtilitiesApplication",
      "operatingSystem": "Web",
      "inLanguage": "ko-KR",
      "isAccessibleForFree": true,
      "offers": { "@type": "Offer", "price": "0", "priceCurrency": "KRW" },
      "featureList": [
        "나이스 생기부 세특 1,500바이트 실시간 확인",
        "행동특성 1,500바이트, 진로활동 2,100바이트 프리셋",
        "공기업 자소서 800·1,000바이트 확인",
        "한글 3바이트(UTF-8)와 2바이트(EUC-KR) 동시 계산"
      ]
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "글자수 상자", "item": "https://text.niceluckydays.com/" },
        { "@type": "ListItem", "position": 2, "name": "바이트 계산기", "item": "https://text.niceluckydays.com/byte.html" }
      ]
    }
  ]
}"""

BYTE_BODY = """<main id="main">
<section class="hero container">
  <span class="eyebrow">무료 · 바이트 제한 실시간 확인</span>
  <h1>무료 바이트(Byte) 계산기 – <em>1,500B·2,100B</em> 남은 양까지</h1>
  <p class="lede">생기부 세특을 1,500바이트에 맞춰야 하는데 한글은 1자에 3바이트라 감이 안 오죠. 글을 붙여넣고 기준 바이트만 고르면 남은 바이트와 넘친 양이 바로 보입니다. 학교(나이스)와 공기업 자소서 기준을 프리셋으로 넣어 뒀습니다.</p>
  <ul class="badges">
    <li>한글 3바이트(UTF-8) 기준</li>
    <li>2바이트(EUC-KR) 동시 표시</li>
    <li>입력 내용 서버 전송 없음</li>
  </ul>
</section>

<section class="tool container" aria-labelledby="byteTitle">
  <div class="tool-card">
    <div class="tool-head">
      <h2 id="byteTitle">바이트 계산기</h2>
      <span class="hint">프리셋을 누르면 기준이 바뀝니다</span>
    </div>

    <div class="tool-actions" style="margin:0 0 12px">
      <button class="preset-chip chip" type="button" data-limit="1500" data-name="세부능력 및 특기사항">세특 1,500B</button>
      <button class="preset-chip chip" type="button" data-limit="1500" data-name="행동특성 및 종합의견">행특 1,500B</button>
      <button class="preset-chip chip" type="button" data-limit="2100" data-name="진로활동">진로활동 2,100B</button>
      <button class="preset-chip chip" type="button" data-limit="1500" data-name="자율활동">자율활동 1,500B</button>
      <button class="preset-chip chip" type="button" data-limit="1500" data-name="동아리활동">동아리 1,500B</button>
      <button class="preset-chip chip" type="button" data-limit="800" data-name="자기소개서">자소서 800B</button>
      <button class="preset-chip chip" type="button" data-limit="1000" data-name="자기소개서">자소서 1,000B</button>
    </div>

    <label class="sr-only" for="byteInput">바이트를 셀 글</label>
    <textarea id="byteInput" placeholder="세특·행특·자소서 내용을 붙여넣으세요."></textarea>

    <div class="tool-actions">
      <label for="limitName" class="sr-only">기준 이름</label>
      <input id="limitName" type="text" placeholder="기준 이름 (예: 세부능력 및 특기사항)" style="flex:1 1 200px; min-width:0; padding:9px 12px; border:1.5px solid var(--line); border-radius:10px; font-family:var(--font); font-size:14.5px; color:var(--ink); background:#fffefb">
      <label for="limitInput" class="sr-only">기준 바이트</label>
      <input id="limitInput" type="number" min="1" inputmode="numeric" placeholder="기준 B" style="width:120px; padding:9px 12px; border:1.5px solid var(--line); border-radius:10px; font-family:var(--font); font-size:14.5px; font-weight:700; color:var(--ink); background:#fffefb">
      <button class="btn btn-primary" id="byteCopy" type="button">📋 복사</button>
      <button class="btn" id="byteClear" type="button">지우기</button>
      <span class="save-state" id="byteSaveState"><span class="dot"></span><span class="txt">자동 저장 켜짐</span></span>
    </div>

    <div class="gauge" style="margin-top:16px">
      <div class="gauge-fill" id="byteGaugeFill"></div>
    </div>
    <div class="goal-bottom">
      <span id="byteGaugeText">기준 바이트를 넣으면 남은 양이 보여요.</span>
      <span id="byteOver" hidden></span>
    </div>

    <div class="stats">
      <div class="stat is-key"><span class="label">현재 바이트 (UTF-8)</span><span class="value" id="byteUtf8">0<small>B</small></span></div>
      <div class="stat"><span class="label">남은 바이트</span><span class="value" id="byteLeft">–</span></div>
      <div class="stat"><span class="label">글자수 (공백 포함)</span><span class="value" id="byteChars">0<small>자</small></span></div>
      <div class="stat"><span class="label">글자수 (공백 제외)</span><span class="value" id="byteNoSpace">0<small>자</small></span></div>
      <div class="stat"><span class="label">바이트 (EUC-KR)</span><span class="value" id="byteEuc">0<small>B</small></span></div>
      <div class="stat"><span class="label">줄수</span><span class="value" id="byteLines">0<small>줄</small></span></div>
    </div>
  </div>

""" + ad("6595337008", "top") + """
</section>

<section class="section container" id="guide" aria-labelledby="byteGuideTitle">
  <div class="section-head">
    <h2 id="byteGuideTitle">바이트 계산, 이 세 가지만 알면 됩니다</h2>
  </div>
  <div class="guide-grid">
    <div class="guide-item">
      <h3>한글 3바이트가 기준</h3>
      <p>나이스 생기부와 대부분의 자소서 시스템은 한글 1자를 3바이트로 셉니다. 그래서 1,500바이트는 한글로 꽉 채우면 500자, 2,100바이트는 700자와 거의 같습니다. 띄어쓰기를 하면 그만큼 글자가 줄어듭니다.</p>
    </div>
    <div class="guide-item">
      <h3>줄바꿈은 1~2바이트</h3>
      <p>이 계산기는 줄바꿈을 1바이트로 셉니다. 나이스는 줄바꿈을 2바이트로 세는 경우가 있어, 줄을 여러 번 바꿨다면 줄 수만큼 여유를 두는 편이 안전합니다.</p>
    </div>
    <div class="guide-item">
      <h3>넘치면 어디를 줄일까</h3>
      <p>같은 내용이면 띄어쓰기를 줄이는 것보다 군더더기 문장을 지우는 편이 낫습니다. 남은 바이트가 0에 가까우면 활동의 결과와 배운 점만 남기고 과정 설명을 덜어 보세요.</p>
    </div>
  </div>

  <div class="table-wrap">
    <table>
      <caption class="sr-only">나이스 생기부 영역별 글자수와 바이트</caption>
      <thead><tr><th>영역</th><th>글자수</th><th>바이트</th></tr></thead>
      <tbody>
        <tr><td>세부능력 및 특기사항</td><td class="num">500자</td><td class="num">1,500B</td></tr>
        <tr><td>행동특성 및 종합의견</td><td class="num">500자</td><td class="num">1,500B</td></tr>
        <tr><td>진로활동</td><td class="num">700자</td><td class="num">2,100B</td></tr>
        <tr><td>자율활동</td><td class="num">500자</td><td class="num">1,500B</td></tr>
        <tr><td>동아리활동</td><td class="num">500자</td><td class="num">1,500B</td></tr>
      </tbody>
    </table>
  </div>
  <p class="note">영역별 기준은 교육청·학교 안내에 따라 조금씩 다를 수 있습니다. 입력한 기준 바이트는 직접 고칠 수 있으니 학교 안내문 숫자를 넣어 쓰세요.</p>
</section>

<section class="section container" id="faq" aria-labelledby="byteFaqTitle">
  <div class="section-head"><h2 id="byteFaqTitle">자주 묻는 질문</h2></div>
  <div class="faq">
    <details open><summary>1,500바이트면 한글로 몇 자인가요?</summary><p>한글만으로 채우면 500자입니다. 띄어쓰기와 영문·숫자는 1바이트라, 띄어쓰기가 많을수록 글자수는 500자보다 조금 늘어납니다.</p></details>
    <details><summary>나이스에 붙여넣으면 왜 바이트가 다르게 보이나요?</summary><p>나이스는 줄바꿈을 2바이트로 세는 등 자체 규칙이 있습니다. 이 계산기에서 남은 바이트가 20~30B 정도 남을 때 나이스에 넣으면 대체로 통과합니다. 여유를 두고 쓰세요.</p></details>
    <details><summary>공기업 자소서는 몇 바이트로 맞추나요?</summary><p>기관마다 다릅니다. 800바이트, 1,000바이트, 1,300바이트 등이 흔하고, 최근에는 글자수(500자·800자)로 안내하는 곳도 많습니다. 공고문의 기준을 그대로 넣고 확인하세요.</p></details>
  </div>
</section>

<section class="container">
""" + ad("2808135239", "bottom") + """
</section>
</main>"""


# ------------------------------------------------------------------ 인스타
IG_LD = """{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebApplication",
      "@id": "https://text.niceluckydays.com/instagram.html#app",
      "name": "무료 인스타·스레드 줄바꿈 공백 변환기",
      "url": "https://text.niceluckydays.com/instagram.html",
      "applicationCategory": "UtilitiesApplication",
      "operatingSystem": "Web",
      "inLanguage": "ko-KR",
      "isAccessibleForFree": true,
      "offers": { "@type": "Offer", "price": "0", "priceCurrency": "KRW" },
      "featureList": [
        "빈 줄을 점자 공백으로 바꿔 인스타그램에서도 줄바꿈 유지",
        "해시태그 개수 30개 제한 카운터",
        "캡션 2,200자 제한 확인",
        "변환본과 원본 각각 원클릭 복사"
      ]
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "글자수 상자", "item": "https://text.niceluckydays.com/" },
        { "@type": "ListItem", "position": 2, "name": "인스타 줄바꿈 변환기", "item": "https://text.niceluckydays.com/instagram.html" }
      ]
    }
  ]
}"""

IG_BODY = """<main id="main">
<section class="hero container">
  <span class="eyebrow">무료 · 인스타그램·스레드</span>
  <h1>무료 인스타 줄바꿈 변환기 – <em>빈 줄 안 붙게</em> + 해시태그 30개</h1>
  <p class="lede">인스타그램에 정성껏 줄을 바꿔 썼는데 올리면 빈 줄이 사라져 답답했죠. 빈 줄을 보이지 않는 점자 공백(⠀)으로 바꾸면 그 간격이 그대로 유지됩니다. 캡션 2,200자와 해시태그 30개 제한도 옆에서 같이 셉니다.</p>
  <ul class="badges">
    <li>빈 줄 그대로 유지</li>
    <li>해시태그 개수 카운터</li>
    <li>변환본·원본 따로 복사</li>
  </ul>
</section>

<section class="tool container" aria-labelledby="igTitle">
  <div class="tool-card">
    <div class="tool-head">
      <h2 id="igTitle">줄바꿈 변환기</h2>
      <span class="hint" id="igBlankCount">빈 줄이 없어서 그대로 써도 돼요</span>
    </div>
    <label class="sr-only" for="igInput">변환할 인스타그램 글</label>
    <textarea id="igInput" placeholder="인스타그램에 올릴 글을 붙여넣으세요.&#10;&#10;빈 줄은 자동으로 점자 공백으로 바뀝니다."></textarea>
    <div class="tool-actions">
      <button class="btn btn-primary" id="igCopy" type="button">📋 변환본 복사</button>
      <button class="btn" id="igCopyRaw" type="button">원본 복사</button>
      <button class="btn" id="igClear" type="button">지우기</button>
      <span class="save-state" id="igSaveState"><span class="dot"></span><span class="txt">자동 저장 켜짐</span></span>
    </div>

    <div class="stats">
      <div class="stat is-key"><span class="label">캡션 글자수</span><span class="value" id="igChar">0 / 2,200자</span></div>
      <div class="stat"><span class="label">해시태그</span><span class="value" id="igTags">0 / 30개</span></div>
    </div>

    <div class="preview">
      <div class="preview-head"><span aria-hidden="true">📷</span> 인스타그램에 이렇게 보여요</div>
      <div class="preview-body" id="igPreview"><span class="ph">왼쪽에 글을 붙여넣으면 변환된 모습이 여기에 보여요.</span></div>
    </div>
    <div id="igTagList" class="tag-list"></div>
  </div>

""" + ad("6595337008", "top") + """
</section>

<section class="section container" aria-labelledby="igGuideTitle">
  <div class="section-head">
    <h2 id="igGuideTitle">이렇게 쓰세요</h2>
  </div>
  <div class="guide-grid">
    <div class="guide-item">
      <h3>1. 인스타에 올릴 글 붙여넣기</h3>
      <p>메모 앱이나 다른 곳에서 쓰던 글을 그대로 붙여넣으세요. 빈 줄은 몇 개든 자동으로 점자 공백으로 바뀝니다.</p>
    </div>
    <div class="guide-item">
      <h3>2. 변환본 복사</h3>
      <p>‘변환본 복사’를 누른 뒤 인스타그램 앱을 열어 캡션에 붙여넣으면 됩니다. 줄 간격이 그대로 남습니다.</p>
    </div>
    <div class="guide-item">
      <h3>3. 해시태그 30개 확인</h3>
      <p>해시태그가 30개를 넘으면 인스타그램이 게시를 막거나 일부를 지웁니다. 카운터가 빨개지면 덜어내세요.</p>
    </div>
  </div>
  <p class="note">점자 공백(⠀, U+2800)은 화면에는 빈칸처럼 보이지만 실제로는 글자입니다. 그래서 캡션 글자수에 포함되고, 복사한 곳에 따라 빈 사각형으로 보일 수도 있습니다. 줄 간격이 꼭 필요할 때만 쓰세요.</p>
</section>

<section class="section container" id="faq" aria-labelledby="igFaqTitle">
  <div class="section-head"><h2 id="igFaqTitle">자주 묻는 질문</h2></div>
  <div class="faq">
    <details open><summary>인스타그램에서 빈 줄이 사라지는 이유는?</summary><p>인스타그램이 연속된 줄바꿈을 하나로 합쳐서 표시하기 때문입니다. 빈 줄 자리에 공백 문자를 넣어 두면 ‘빈 줄’이 아니라 ‘공백이 있는 줄’이 되어 사라지지 않습니다.</p></details>
    <details><summary>스레드에서도 되나요?</summary><p>네. 스레드도 같은 방식으로 줄 간격이 유지됩니다. 다만 스레드는 한 게시물 500자 제한이 있으니 글자수를 함께 보세요.</p></details>
    <details><summary>해시태그는 몇 개까지 붙일 수 있나요?</summary><p>인스타그램은 한 게시물에 30개까지 허용합니다. 30개를 넘으면 게시가 거절되거나 일부가 잘릴 수 있어, 10~20개로 핵심만 남기는 편이 노출에 유리합니다.</p></details>
  </div>
</section>

<section class="container">
""" + ad("2808135239", "bottom") + """
</section>
</main>"""


# ------------------------------------------------------------------ 변환
CV_LD = """{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebApplication",
      "@id": "https://text.niceluckydays.com/convert.html#app",
      "name": "무료 텍스트 변환기",
      "url": "https://text.niceluckydays.com/convert.html",
      "applicationCategory": "UtilitiesApplication",
      "operatingSystem": "Web",
      "inLanguage": "ko-KR",
      "isAccessibleForFree": true,
      "offers": { "@type": "Offer", "price": "0", "priceCurrency": "KRW" },
      "featureList": [
        "빈 줄과 연속 공백 정리",
        "중복 줄 제거",
        "대소문자 변환",
        "HTML 태그 제거",
        "줄바꿈과 쉼표 상호 변환"
      ]
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "글자수 상자", "item": "https://text.niceluckydays.com/" },
        { "@type": "ListItem", "position": 2, "name": "텍스트 변환기", "item": "https://text.niceluckydays.com/convert.html" }
      ]
    }
  ]
}"""

CV_BODY = """<main id="main">
<section class="hero container">
  <span class="eyebrow">무료 · 복사한 글 정리</span>
  <h1>무료 텍스트 변환기 – <em>빈 줄·중복 줄</em> 한 번에 정리</h1>
  <p class="lede">웹페이지나 PDF에서 긁어온 글은 빈 줄과 군더더기 공백으로 지저분합니다. 옵션만 고르면 정리된 결과가 바로 나오고, 필요하면 결과를 다시 입력으로 넣어 한 번 더 다듬을 수 있습니다.</p>
  <ul class="badges">
    <li>옵션 고르면 즉시 변환</li>
    <li>HTML 태그 제거</li>
    <li>서버 전송 없음</li>
  </ul>
</section>

<section class="tool container" aria-labelledby="cvTitle">
  <div class="tool-card">
    <div class="tool-head">
      <h2 id="cvTitle">텍스트 정리</h2>
      <span class="hint" id="cvSummary">결과 0자</span>
    </div>
    <label class="sr-only" for="cvInput">정리할 글</label>
    <textarea id="cvInput" placeholder="정리할 글을 붙여넣으세요. 오른쪽 옵션을 고르면 아래 결과가 바로 바뀝니다."></textarea>

    <div class="opt-groups">
      <div class="opt-group">
        <h3>정리</h3>
        <label><input type="checkbox" id="optTrimAll"> 앞뒤 공백 지우기</label>
        <label><input type="checkbox" id="optTrimLines"> 줄 앞뒤 공백 지우기</label>
        <label><input type="checkbox" id="optCollapseSpaces"> 연속 공백 1칸으로</label>
        <label><input type="checkbox" id="optDropEmpty"> 빈 줄 모두 지우기</label>
        <label><input type="checkbox" id="optCollapseBlank"> 연속 빈 줄 1개로</label>
        <label><input type="checkbox" id="optDedupe"> 중복 줄 제거</label>
      </div>
      <div class="opt-group">
        <h3>변환</h3>
        <label><input type="checkbox" id="optStripHtml"> HTML 태그 제거</label>
        <label><input type="checkbox" id="optNewlineToComma"> 줄바꿈 → 쉼표</label>
        <label><input type="checkbox" id="optCommaToNewline"> 쉼표 → 줄바꿈</label>
        <label><input type="checkbox" id="optNumbering"> 줄마다 번호 붙이기</label>
        <label><input type="radio" name="cvCase" value="none" checked> 대소문자 그대로</label>
        <label><input type="radio" name="cvCase" value="upper"> 대문자로</label>
        <label><input type="radio" name="cvCase" value="lower"> 소문자로</label>
        <label><input type="radio" name="cvCase" value="capital"> 문장 첫 글자만 대문자</label>
      </div>
    </div>

    <div class="tool-actions">
      <button class="btn btn-primary" id="cvCopy" type="button">📋 결과 복사</button>
      <button class="btn" id="cvUse" type="button">결과를 입력으로</button>
      <button class="btn" id="cvClear" type="button">지우기</button>
      <span class="save-state" id="cvSaveState"><span class="dot"></span><span class="txt">자동 저장 켜짐</span></span>
    </div>

    <div class="out-box" id="cvOut" aria-live="polite"></div>
  </div>

""" + ad("6595337008", "top") + """
</section>

<section class="section container" aria-labelledby="cvGuideTitle">
  <div class="section-head">
    <h2 id="cvGuideTitle">이런 때 씁니다</h2>
  </div>
  <div class="guide-grid">
    <div class="guide-item">
      <h3>웹페이지 글 복사할 때</h3>
      <p>뉴스·블로그에서 긁어오면 줄마다 빈 줄이 끼고 태그가 섞입니다. ‘HTML 태그 제거’와 ‘연속 빈 줄 1개로’를 켜면 읽기 좋게 정리됩니다.</p>
    </div>
    <div class="guide-item">
      <h3>명단·목록 중복 확인</h3>
      <p>엑셀에서 복사한 이름 목록의 중복 줄을 지울 때 씁니다. 순서는 처음 나온 줄을 기준으로 유지됩니다.</p>
    </div>
    <div class="guide-item">
      <h3>줄바꿈 ↔ 쉼표 바꾸기</h3>
      <p>메일 주소나 태그 목록을 한 줄로 붙일 때 ‘줄바꿈 → 쉼표’, 반대로 다시 목록으로 만들 때 ‘쉼표 → 줄바꿈’을 켜세요.</p>
    </div>
  </div>
</section>

<section class="container">
""" + ad("2808135239", "bottom") + """
</section>
</main>"""


# ------------------------------------------------------------------ 소개·개인정보
ABOUT_BODY = """<main id="main">
<section class="hero container">
  <span class="eyebrow">사이트 소개</span>
  <h1>글자수 상자</h1>
  <p class="lede">글자수 세기, 바이트 계산, 인스타 줄바꿈, 텍스트 정리를 한곳에 모은 무료 도구입니다. 회원가입도 설치도 없고, 입력한 글은 서버로 보내지 않습니다.</p>
</section>

<section class="section container">
  <div class="section-head"><h2>왜 만들었나</h2></div>
  <p>자소서를 쓸 때마다 글자수 세기 사이트를 새로 검색하고, 광고창을 닫고, 로그인을 하라는 화면을 지나야 했습니다. 생기부 바이트를 맞출 때는 한글 3바이트 계산이 맞는지 헷갈렸고요. 그래서 붙여넣기만 하면 필요한 숫자가 한 번에 나오는 도구를 만들었습니다.</p>

  <div class="section-head" style="margin-top:26px"><h2>무엇을 할 수 있나</h2></div>
  <div class="guide-grid">
    <div class="guide-item">
      <h3>글자수 세기</h3>
      <p>공백 포함·제외 글자수, 단어수, 줄수, EUC-KR·UTF-8 바이트, 200자 원고지 매수, 읽기·말하기 시간을 한 화면에 보여줍니다.</p>
    </div>
    <div class="guide-item">
      <h3>바이트 계산기</h3>
      <p>나이스 세특 1,500B, 행특 1,500B, 진로활동 2,100B와 공기업 자소서 바이트를 프리셋으로 골라 남은 양을 확인합니다.</p>
    </div>
    <div class="guide-item">
      <h3>인스타 줄바꿈·텍스트 정리</h3>
      <p>빈 줄을 점자 공백으로 바꿔 줄 간격을 유지하고, 해시태그 30개를 셉니다. 복사한 글의 빈 줄·중복 줄·태그도 정리합니다.</p>
    </div>
  </div>

  <div class="section-head" style="margin-top:26px"><h2>같은 곳에서 만든 무료 사이트</h2></div>
  <div class="tools-grid">
    <a class="tool-link" href="https://tools.niceluckydays.com/"><span class="ico" aria-hidden="true">🧮</span><h3>스마트 라이프 툴즈</h3><p>연말정산 환급금, 자동차세, 실업급여, 연봉 실수령액 등 생활 계산기.</p><span class="more">계산기 열기 →</span></a>
    <a class="tool-link" href="https://fortune.niceluckydays.com/"><span class="ico" aria-hidden="true">🔮</span><h3>운세 상자</h3><p>2027 신년운세, 토정비결, 타로, 삼재를 무료로 봅니다.</p><span class="more">운세 보기 →</span></a>
    <a class="tool-link" href="https://game.niceluckydays.com/"><span class="ico" aria-hidden="true">🧠</span><h3>두뇌 건강 게임</h3><p>초성 퀴즈, 기억력, 지뢰찾기, 스도쿠, 숨은 단어 찾기.</p><span class="more">게임 하기 →</span></a>
    <a class="tool-link" href="https://emoji.niceluckydays.com/"><span class="ico" aria-hidden="true">✨</span><h3>이모지 상자</h3><p>특수문자·이모티콘·카오모지·하트를 복사해 씁니다.</p><span class="more">이모지 찾기 →</span></a>
  </div>

  <p class="note">문의나 오류 제보는 사이트 운영자 메일로 보내 주세요. 광고 수익으로 서버와 도메인 비용을 충당하며 모든 도구는 무료입니다.</p>
</section>
</main>"""

PRIVACY_BODY = """<main id="main">
<section class="hero container">
  <span class="eyebrow">개인정보처리방침</span>
  <h1>개인정보처리방침</h1>
  <p class="lede">글자수 상자(text.niceluckydays.com)는 회원가입을 받지 않으며, 이용자가 입력한 글을 서버로 전송하거나 저장하지 않습니다.</p>
</section>

<section class="section container">
  <div class="section-head"><h2>1. 입력한 글의 처리</h2></div>
  <p>글자수·바이트·줄바꿈 변환은 모두 이용자의 브라우저 안에서 자바스크립트로 계산됩니다. 입력한 내용은 어느 서버로도 보내지 않습니다. 새로고침 후에도 남도록 브라우저의 임시저장소(localStorage)에만 보관하며, ‘지우기’ 버튼을 누르거나 브라우저 데이터를 삭제하면 사라집니다.</p>

  <div class="section-head" style="margin-top:26px"><h2>2. 수집하는 정보</h2></div>
  <p>별도의 회원 정보를 수집하지 않습니다. 다만 방문 통계를 위해 Google Analytics(GA4)를 사용하며, 이 과정에서 쿠키와 접속 기록(방문 페이지, 브라우저 종류, 대략적인 지역)이 구글에 수집될 수 있습니다. 이 정보는 개인을 식별하는 데 쓰이지 않습니다.</p>

  <div class="section-head" style="margin-top:26px"><h2>3. 광고</h2></div>
  <p>이 사이트는 Google AdSense 광고를 게재합니다. 구글과 그 파트너는 쿠키를 사용해 이용자의 이전 방문 기록을 바탕으로 광고를 표시할 수 있습니다. 구글의 광고 쿠키는 <a href="https://policies.google.com/technologies/ads?hl=ko" rel="noopener" target="_blank">광고 관련 정책 페이지</a>에서 거부할 수 있습니다.</p>

  <div class="section-head" style="margin-top:26px"><h2>4. 외부 링크</h2></div>
  <p>같은 곳에서 만든 다른 무료 사이트로 이동하는 링크가 있습니다. 이동한 사이트의 개인정보처리방침이 각각 적용됩니다.</p>

  <div class="section-head" style="margin-top:26px"><h2>5. 문의</h2></div>
  <p>개인정보 관련 문의는 사이트 운영자 메일로 받습니다. 방침이 바뀌면 이 페이지에 반영합니다.</p>
  <p class="note">시행일: %s</p>
</section>
</main>""" % UPDATED


# ------------------------------------------------------------------ 쓰기
PAGES = {
    "index.html": page(
        "무료 글자수 세기 – 공백 포함·제외·바이트·원고지 매수 한 번에 | 글자수 상자",
        "가입 없이 무료로 글자수를 셉니다. 공백 포함·제외 글자수, 한글 2바이트(EUC-KR)·3바이트(UTF-8), 단어수, 줄수, 200자 원고지 매수, 읽기·말하기 시간까지 붙여넣기 한 번에. 자소서 목표 글자수 게이지와 자동 임시저장 포함.",
        "/",
        "글자수 세기, 무료 글자수, 글자수 세는 법, 공백 제외 글자수, 바이트 계산, 원고지 매수, 자소서 글자수, 글자수 카운터",
        HOME_LD, HOME_BODY, "home"),
    "byte.html": page(
        "무료 바이트 계산기 – 생기부 세특 1500B·자소서 바이트 실시간 | 글자수 상자",
        "무료 바이트 계산기. 나이스 세부능력·특기사항 1,500B, 행동특성 1,500B, 진로활동 2,100B와 공기업 자소서 800·1,000바이트를 붙여넣기만 하면 남은 바이트까지 바로 확인합니다. 한글 3바이트(UTF-8)와 2바이트(EUC-KR) 동시 계산.",
        "/byte.html",
        "바이트 계산기, 무료 바이트 계산, 생기부 바이트, 세특 1500바이트, 진로활동 2100바이트, 자소서 바이트, 한글 3바이트, 나이스 글자수",
        BYTE_LD, BYTE_BODY, "byte"),
    "instagram.html": page(
        "무료 인스타 줄바꿈 변환기 – 빈 줄 안 붙게 + 해시태그 30개 카운터 | 글자수 상자",
        "인스타그램·스레드에 올리면 사라지는 빈 줄을 점자 공백으로 바꿔 그대로 유지합니다. 무료로 쓰고, 캡션 2,200자와 해시태그 30개 제한도 함께 셉니다. 변환본·원본 원클릭 복사.",
        "/instagram.html",
        "인스타 줄바꿈, 인스타그램 빈줄, 줄바꿈 공백 변환, 해시태그 30개, 인스타 캡션 글자수, 스레드 줄바꿈, 점자 공백",
        IG_LD, IG_BODY, "instagram"),
    "convert.html": page(
        "무료 텍스트 변환기 – 빈 줄·중복 줄 정리, HTML 태그 제거, 대소문자 | 글자수 상자",
        "복사한 글의 빈 줄, 연속 공백, 중복 줄을 한 번에 정리합니다. HTML 태그 제거, 대소문자 변환, 줄바꿈↔쉼표 변환, 줄 번호 붙이기까지 무료로 쓰고 결과는 바로 복사합니다.",
        "/convert.html",
        "텍스트 변환기, 빈 줄 제거, 중복 줄 제거, 공백 정리, html 태그 제거, 대소문자 변환, 줄바꿈 변환, 무료 텍스트 정리",
        CV_LD, CV_BODY, "convert"),
    "about.html": page(
        "무료 글자수·바이트·줄바꿈 도구 소개 – 글자수 상자",
        "글자수 상자는 글자수 세기, 바이트 계산, 인스타 줄바꿈, 텍스트 정리를 한곳에 모은 무료 도구입니다. 회원가입·설치 없이 쓰고 입력한 글은 서버로 보내지 않습니다.",
        "/about.html",
        "글자수 상자, 무료 글자 도구, 사이트 소개",
        '{"@context":"https://schema.org","@type":"AboutPage","url":"https://text.niceluckydays.com/about.html","name":"사이트 소개"}',
        ABOUT_BODY, "about"),
    "privacy.html": page(
        "개인정보처리방침 – 무료 글자수 상자",
        "무료 글자수 상자는 회원가입을 받지 않고 입력한 글을 서버로 보내지 않습니다. 쿠키·광고·방문 통계 처리 방침을 안내합니다.",
        "/privacy.html",
        "개인정보처리방침, 글자수 상자",
        '{"@context":"https://schema.org","@type":"WebPage","url":"https://text.niceluckydays.com/privacy.html","name":"개인정보처리방침"}',
        PRIVACY_BODY, "privacy"),
}

SCRIPT = {
    "index.html": "",
    "byte.html": '<script src="byte.js?v=%s"></script>\n' % CSS_VER,
    "instagram.html": '<script src="instagram.js?v=%s"></script>\n' % CSS_VER,
    "convert.html": '<script src="convert.js?v=%s"></script>\n' % CSS_VER,
    "about.html": "",
    "privacy.html": "",
}

for name, html in PAGES.items():
    html = html.replace("</body>", SCRIPT[name] + "</body>") if SCRIPT[name] else html
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", name, len(html))

SITEMAP = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://text.niceluckydays.com/</loc><lastmod>2026-12-04</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>
  <url><loc>https://text.niceluckydays.com/byte.html</loc><lastmod>2026-12-04</lastmod><changefreq>weekly</changefreq><priority>0.9</priority></url>
  <url><loc>https://text.niceluckydays.com/instagram.html</loc><lastmod>2026-12-04</lastmod><changefreq>weekly</changefreq><priority>0.9</priority></url>
  <url><loc>https://text.niceluckydays.com/convert.html</loc><lastmod>2026-12-04</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>
  <url><loc>https://text.niceluckydays.com/about.html</loc><lastmod>2026-12-04</lastmod><changefreq>monthly</changefreq><priority>0.3</priority></url>
  <url><loc>https://text.niceluckydays.com/privacy.html</loc><lastmod>2026-12-04</lastmod><changefreq>yearly</changefreq><priority>0.2</priority></url>
</urlset>
"""
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(SITEMAP)
print("wrote sitemap.xml")

ROBOTS = """User-agent: *
Allow: /

Sitemap: https://text.niceluckydays.com/sitemap.xml
"""
with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(ROBOTS)
print("wrote robots.txt")
