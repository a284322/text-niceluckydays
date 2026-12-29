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
        "UTF-8 바이트 계산과 EUC-KR 추정치 비교",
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
          "acceptedAnswer": { "@type": "Answer", "text": "‘가’ 한 글자는 UTF-8로 3바이트입니다. 이 도구의 EUC-KR 값은 영문 A와 같은 ASCII 문자는 1바이트, 한글 음절은 2바이트로 잡은 추정치입니다. 이모지처럼 해당 문자셋으로 표현할 수 없는 기호는 이 값으로 파일 크기를 판단하기 어렵습니다." }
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
  <p class="lede">자소서나 과제를 붙여 넣으면 공백 포함·제외 글자수, 바이트, 200자 원고지 매수와 읽는 시간이 나옵니다. 입력한 글은 이 브라우저에 자동 저장됩니다.</p>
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
      <div class="stat"><span class="label">EUC-KR 추정치</span><span class="value" id="statByteEuc">0<small>B</small></span></div>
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
      <p>빈 줄에 점자 공백을 넣고 원본의 글자수와 해시태그 개수를 확인합니다.</p>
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

<section class="section container" aria-labelledby="exampleTitle">
  <div class="section-head">
    <h2 id="exampleTitle">두 줄로 쓴 도시 이름은 몇 자일까요?</h2>
    <p>아래 예문에서 도시 이름과 영문 사이를 한 칸씩 띄웠습니다. 마지막 B 뒤에는 줄바꿈이 없습니다.</p>
  </div>
  <div class="guide-grid">
    <div class="guide-item"><h3>두 줄 예문</h3><textarea readonly aria-label="복사할 두 줄 예문" rows="2" style="min-height:0;padding:8px 12px;line-height:1.55">서울 A
부산 B</textarea></div>
    <div class="guide-item"><h3>공백 포함 9자</h3><p>첫 줄 4자와 둘째 줄 4자에 줄바꿈 1자를 더합니다. 화면 폭이 좁아 글이 저절로 꺾이면 글자 수는 그대로입니다.</p></div>
    <div class="guide-item"><h3>공백 제외 6자</h3><p>띄어쓰기 두 칸과 줄바꿈 하나가 빠집니다. 한글 4자와 영문 2자가 남습니다.</p></div>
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
      <p>위의 두 줄 예문은 EUC-KR 추정치로 13B, UTF-8로 17B입니다. <a href="byte.html#exampleTitle">같은 예문의 바이트 계산 과정</a>에서 한글과 공백이 각각 몇 바이트인지 확인하세요.</p>
    </div>
    <div class="guide-item">
      <h3>원고지 200자 매수</h3>
      <p>글자수를 200으로 나눈 값입니다. 공백 포함 1,000자면 5매, 1,050자면 5.25매입니다. 실제로 원고지를 제출할 때는 소수점을 올려 6장을 준비합니다.</p>
    </div>
  </div>

  <div class="section-head" style="margin-top:26px">
    <h2>이모지는 한 글자인데 왜 2자로 나오나요?</h2>
    <p>이 도구는 자바스크립트 문자열의 길이인 UTF-16 코드 단위로 셉니다. 예를 들어 🙂는 한 표정으로 보이지만 2자로 집계됩니다. 목표 글자수도 공백을 포함한 이 숫자로 계산합니다.</p>
  </div>
  <div class="table-wrap">
    <table>
      <caption class="sr-only">같은 입력의 공백 포함·제외 글자수와 UTF-8 바이트 비교</caption>
      <thead><tr><th>입력</th><th>공백 포함</th><th>공백 제외</th><th>UTF-8</th></tr></thead>
      <tbody>
        <tr><td>가</td><td>1자</td><td>1자</td><td>3B</td></tr>
        <tr><td>가 A</td><td>3자</td><td>2자</td><td>5B</td></tr>
        <tr><td>가 🙂</td><td>4자</td><td>3자</td><td>8B</td></tr>
      </tbody>
    </table>
  </div>
  <p class="note">제출처에서 화면에 보이는 글자 단위로 세면 결과가 달라질 수 있습니다. 제출 전에는 해당 입력창의 숫자도 확인하세요.</p>
</section>

<section class="section container" id="faq" aria-labelledby="faqTitle">
  <div class="section-head">
    <h2 id="faqTitle">자주 묻는 질문</h2>
  </div>
  <div class="faq">
    <details open><summary>글자수는 공백을 포함해서 세나요?</summary><p>사이트마다 다릅니다. 자소서·보고서는 보통 공백 포함 글자수를 쓰고, 일부 공공기관과 학교 과제는 공백 제외를 씁니다. 이 사이트는 두 숫자를 동시에 보여주니 제출처 기준에 맞는 쪽을 보면 됩니다.</p></details>
    <details><summary>한글 한 글자는 몇 바이트인가요?</summary><p>‘가’ 한 글자는 UTF-8로 3바이트입니다. 이 도구의 EUC-KR 값은 영문 A와 같은 ASCII 문자는 1바이트, 한글 음절은 2바이트로 잡은 추정치입니다. 이모지처럼 해당 문자셋으로 표현할 수 없는 기호는 이 값으로 파일 크기를 판단하기 어렵습니다.</p></details>
    <details><summary>200자 원고지 매수는 어떻게 계산하나요?</summary><p>글자수를 200으로 나누면 됩니다. 공백 포함 1,000자면 5매, 1,050자면 5.25매입니다. 원고지를 실제로 넘길 때는 올림해서 6장이 필요합니다.</p></details>
    <details><summary>입력한 글이 서버에 저장되나요?</summary><p>아니요. 모든 계산은 브라우저 안에서만 이루어지고 글은 어디로도 전송되지 않습니다. 다만 새로고침해도 글이 남도록 이 브라우저의 임시저장소(localStorage)에만 보관합니다. 지우기 버튼을 누르면 저장된 내용도 함께 지워집니다.</p></details>
    <details><summary>읽기 시간과 말하기 시간은 어떤 기준인가요?</summary><p>한국어 읽기를 분당 500자, 발표 말하기를 분당 350자로 잡고 계산합니다. 실제 시간은 글의 난이도와 말하는 속도에 따라 달라지니 대략적인 기준으로 보세요.</p></details>
    <details><summary>휴대폰에서도 쓸 수 있나요?</summary><p>네. 같은 주소를 휴대폰 브라우저로 열면 그대로 동작합니다. 카카오톡·메모 앱에서 글을 복사해 붙여넣으면 글자수가 바로 계산됩니다.</p></details>
  </div>
  <p class="note">모든 도구는 무료이며 회원가입이 없습니다. 광고 수익으로 운영합니다.</p>
</section>

<section class="container">
""" + ad("2808135239", "bottom") + """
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
        "UTF-8 바이트 계산과 EUC-KR 추정치 비교"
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
  <p class="lede">세특이나 자소서의 분량을 맞출 때 예시 버튼을 누르거나 제출처에서 안내한 바이트 수를 직접 입력하세요. 남은 양과 초과량은 UTF-8로 계산합니다. 줄바꿈 한 번은 1B로 셉니다.</p>
  <ul class="badges">
    <li>한글 음절 3바이트(UTF-8) 기준</li>
    <li>EUC-KR 추정치 표시</li>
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
      <div class="stat"><span class="label">EUC-KR 추정치</span><span class="value" id="byteEuc">0<small>B</small></span></div>
      <div class="stat"><span class="label">줄수</span><span class="value" id="byteLines">0<small>줄</small></span></div>
    </div>
  </div>

""" + ad("6595337008", "top") + """
</section>

<section class="section container" aria-labelledby="exampleTitle">
  <div class="section-head">
    <h2 id="exampleTitle">같은 9자가 왜 13B와 17B로 나올까요?</h2>
    <p>이 계산기는 영문 두 글자, 공백 두 칸, 줄바꿈 한 번을 각각 1B로 세어 총 5B를 더합니다.</p>
  </div>
  <div class="guide-grid">
    <div class="guide-item"><h3>두 줄 예문</h3><textarea readonly aria-label="복사할 두 줄 예문" rows="2" style="min-height:0;padding:8px 12px;line-height:1.55">서울 A
부산 B</textarea></div>
    <div class="guide-item"><h3>EUC-KR 추정치 13B</h3><p>한글 4자에 2B씩 쓰면 8B입니다. 여기에 5B를 더하면 13B가 됩니다.</p></div>
    <div class="guide-item"><h3>UTF-8 기준 17B</h3><p>한글 4자에 3B씩 쓰면 12B입니다. 여기에 5B를 더하면 17B입니다. 제출처가 줄바꿈을 다르게 셀 수 있으니 최종 입력창에서도 확인하세요.</p></div>
  </div>
</section>

<section class="section container" id="guide" aria-labelledby="byteGuideTitle">
  <div class="section-head">
    <h2 id="byteGuideTitle">바이트 계산, 이 세 가지만 알면 됩니다</h2>
  </div>
  <div class="guide-grid">
    <div class="guide-item">
      <h3>1,500B에 502자를 쓰는 예</h3>
      <p>한글 음절 499자에 띄어쓰기 세 칸을 더하면 499 × 3 + 3 = 1,500B입니다. 한글 음절만 쓰면 500자, 이 예처럼 공백을 넣으면 총 502자가 됩니다.</p>
    </div>
    <div class="guide-item">
      <h3>줄바꿈은 1~2바이트</h3>
      <p>위 예문에서 줄바꿈은 한 번입니다. 제출처가 줄바꿈 한 번을 2B로 센다면 17B에 1B를 더한 18B가 됩니다. 화면 폭 때문에 저절로 넘어간 줄은 더하지 않습니다.</p>
    </div>
    <div class="guide-item">
      <h3>넘치면 어디를 줄일까</h3>
      <p>같은 내용이면 띄어쓰기를 줄이는 것보다 군더더기 문장을 지우는 편이 낫습니다. 남은 바이트가 0에 가까우면 활동의 결과와 배운 점만 남기고 과정 설명을 덜어 보세요.</p>
    </div>
  </div>

  <div class="table-wrap">
    <table>
      <caption class="sr-only">프리셋별 예시 바이트와 한글 음절만 입력할 때의 글자수</caption>
      <thead><tr><th>프리셋</th><th>한글만 입력</th><th>예시 기준</th></tr></thead>
      <tbody>
        <tr><td>세부능력 및 특기사항</td><td class="num">500자</td><td class="num">1,500B</td></tr>
        <tr><td>행동특성 및 종합의견</td><td class="num">500자</td><td class="num">1,500B</td></tr>
        <tr><td>진로활동</td><td class="num">700자</td><td class="num">2,100B</td></tr>
        <tr><td>자율활동</td><td class="num">500자</td><td class="num">1,500B</td></tr>
        <tr><td>동아리활동</td><td class="num">500자</td><td class="num">1,500B</td></tr>
      </tbody>
    </table>
  </div>
  <p class="note">EUC-KR 숫자는 한글 음절을 2B로 잡은 추정치입니다. 🙂처럼 EUC-KR로 표현할 수 없는 문자가 섞인 문장은 이 값으로 파일 크기를 판단하기 어렵습니다.</p>
  <p class="note">영역별 기준은 교육청·학교 안내에 따라 조금씩 다를 수 있습니다. 입력한 기준 바이트는 직접 고칠 수 있으니 학교 안내문 숫자를 넣어 쓰세요.</p>
</section>

<section class="section container" id="faq" aria-labelledby="byteFaqTitle">
  <div class="section-head"><h2 id="byteFaqTitle">자주 묻는 질문</h2></div>
  <div class="faq">
    <details open><summary>1,500바이트면 한글로 몇 자인가요?</summary><p>한글만으로 채우면 500자입니다. 띄어쓰기와 영문·숫자는 1바이트라, 띄어쓰기가 많을수록 글자수는 500자보다 조금 늘어납니다.</p></details>
    <details><summary>나이스에 붙여넣으면 왜 바이트가 다르게 보이나요?</summary><p>줄바꿈이나 특수문자를 세는 방식이 다를 수 있습니다. 먼저 위 두 줄 예문을 넣어 각각의 결과를 비교하고 최종 분량은 실제 제출 화면에서 확인하세요.</p></details>
    <details><summary>공기업 자소서는 몇 바이트로 맞추나요?</summary><p>공고의 단위가 ‘800바이트’라면 기준 칸에 800을 입력하세요. ‘공백 포함 800자’라면 <a href="/#goalInput">목표 글자수</a>를 800자로 맞추세요.</p></details>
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
        "빈 줄을 점자 공백으로 변환",
        "원본의 해시태그 개수 확인",
        "원본의 캡션 글자수 확인",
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
  <h1>인스타 줄바꿈 변환기 – <em>빈 줄에 점자 공백 넣기</em></h1>
  <p class="lede">인스타그램이나 스레드에 쓸 글을 붙여 넣으세요. 글자가 없는 줄과 공백만 있는 줄을 점자 공백(⠀) 한 글자로 바꿉니다. 원본과 변환본을 따로 복사해 비교할 수 있습니다.</p>
  <ul class="badges">
    <li>빈 줄 자동 변환</li>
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
      <div class="stat is-key"><span class="label">원본 글자수</span><span class="value" id="igChar">0 / 2,200자</span></div>
      <div class="stat"><span class="label">해시태그</span><span class="value" id="igTags">0 / 30개</span></div>
    </div>

    <p class="note">2,200자와 30개는 이 도구에서 비교용으로 표시하는 숫자입니다. 게시 가능한 분량과 해시태그 수는 앱의 작성 화면에서 확인하세요.</p>
    <div class="preview">
      <div class="preview-head"><span aria-hidden="true">📷</span> 변환본 미리보기</div>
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
      <p>‘변환본 복사’를 누르고 캡션에 붙여 넣으세요. 점자 공백이 네모로 보인다면 ‘원본 복사’로 바꿔 보세요.</p>
    </div>
    <div class="guide-item">
      <h3>3. 해시태그 목록 확인</h3>
      <p>이 도구는 # 뒤에 공백 없이 이어지는 내용을 셉니다. 예를 들어 #산책 #산책은 같은 말이어도 두 번 집계합니다.</p>
    </div>
  </div>
  <p class="note">점자 공백(⠀, U+2800)은 화면에는 빈칸처럼 보이지만 실제로는 글자입니다. 그래서 캡션 글자수에 포함되고, 복사한 곳에 따라 빈 사각형으로 보일 수도 있습니다. 줄 간격이 꼭 필요할 때만 쓰세요.</p>
</section>

<section class="section container" id="faq" aria-labelledby="igFaqTitle">
  <div class="section-head"><h2 id="igFaqTitle">자주 묻는 질문</h2></div>
  <div class="faq">
    <details open><summary>변환 후에는 몇 글자가 되나요?</summary><p>첫 줄에 ‘봄’, 둘째 줄은 빈 줄, 셋째 줄에 ‘산책’을 쓰면 원본은 줄바꿈 두 번을 포함해 5자입니다. 빈 줄에 점자 공백을 넣은 변환본은 6자입니다. 변환본을 복사한 뒤 <a href="/#textInput">글자수 세기</a>에서 비교할 수 있습니다.</p></details>
    <details><summary>스레드에서도 되나요?</summary><p>같은 방식으로 붙여 넣을 수 있습니다. 글꼴이나 앱에 따라 간격이 달라질 수 있으니 게시 전에 확인하세요.</p></details>
    <details><summary>빈 줄을 없애고 싶을 때는 어떻게 하나요?</summary><p>점자 공백을 넣기 전 원본을 <a href="convert.html#cvInput">텍스트 정리 변환기</a>에 붙여 넣고 ‘빈 줄 모두 지우기’를 선택하세요.</p></details>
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
        <label><input type="checkbox" id="optNlComma"> 줄바꿈 → 쉼표</label>
        <label><input type="checkbox" id="optCommaNl"> 쉼표 → 줄바꿈</label>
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

<section class="section container" aria-labelledby="exampleTitle">
  <div class="section-head">
    <h2 id="exampleTitle">여행 준비물에서 중복 줄과 빈 줄 지우기</h2>
    <p>정리 전 목록을 복사해 위 입력창에 붙여 넣고 ‘중복 줄 제거’와 ‘빈 줄 모두 지우기’만 선택해 보세요.</p>
  </div>
  <div class="guide-grid">
    <div class="guide-item"><h3>정리 전 · 5줄</h3><textarea readonly aria-label="복사할 정리 전 목록" rows="5" style="min-height:0;padding:8px 12px;line-height:1.55">충전기
우산
충전기

물병</textarea></div>
    <div class="guide-item"><h3>정리 후 · 3줄</h3><textarea readonly aria-label="복사할 정리 후 목록" rows="3" style="min-height:0;padding:8px 12px;line-height:1.55">충전기
우산
물병</textarea></div>
    <div class="guide-item"><h3>빈 줄을 남기려면</h3><p>‘중복 줄 제거’만 선택하세요. 처음 나온 충전기는 남고 두 번째 충전기만 사라집니다. 우산과 물병 사이의 빈 줄까지 합쳐 4줄입니다.</p></div>
  </div>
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
      <p>‘줄바꿈 → 쉼표’를 선택하면 두 줄로 쓴 서울과 부산이 ‘서울, 부산’으로 합쳐집니다. 목록으로 나눌 때는 ‘쉼표 → 줄바꿈’만 선택하세요. 두 방향 중 한 가지씩 쓰면 됩니다.</p>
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
      <p>공백 포함·제외 글자수, 단어수, 줄수, EUC-KR 추정치와 UTF-8 바이트, 200자 원고지 매수, 읽기·말하기 시간을 한 화면에 보여줍니다.</p>
    </div>
    <div class="guide-item">
      <h3>바이트 계산기</h3>
      <p>나이스 세특 1,500B, 행특 1,500B, 진로활동 2,100B와 공기업 자소서 바이트를 프리셋으로 골라 남은 양을 확인합니다.</p>
    </div>
    <div class="guide-item">
      <h3>인스타 줄바꿈·텍스트 정리</h3>
      <p>빈 줄에 점자 공백을 넣고 원본의 해시태그 개수를 셉니다. 복사한 글의 빈 줄·중복 줄·태그도 정리합니다.</p>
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
        "가입 없이 무료로 글자수를 셉니다. 공백 포함·제외 글자수, UTF-8 바이트와 EUC-KR 추정치, 단어수, 줄수, 200자 원고지 매수, 읽기·말하기 시간까지 붙여넣기 한 번에. 자소서 목표 글자수 게이지와 자동 임시저장 포함.",
        "/",
        "글자수 세기, 무료 글자수, 글자수 세는 법, 공백 제외 글자수, 바이트 계산, 원고지 매수, 자소서 글자수, 글자수 카운터",
        HOME_LD, HOME_BODY, "home"),
    "byte.html": page(
        "무료 바이트 계산기 – 생기부 세특 1500B·자소서 바이트 실시간 | 글자수 상자",
        "세특 1,500B, 진로활동 2,100B, 자소서 800B 등 예시 기준을 고르거나 직접 입력해 남은 UTF-8 바이트를 확인하세요. 띄어쓰기와 줄바꿈이 결과에 미치는 차이도 예문으로 보여 드립니다.",
        "/byte.html",
        "바이트 계산기, 무료 바이트 계산, 생기부 바이트, 세특 1500바이트, 진로활동 2100바이트, 자소서 바이트, 한글 3바이트, 나이스 글자수",
        BYTE_LD, BYTE_BODY, "byte"),
    "instagram.html": page(
        "인스타 줄바꿈 변환기 – 빈 줄에 점자 공백 넣기 | 글자수 상자",
        "인스타그램·스레드에서 쓸 글의 빈 줄에 점자 공백을 넣습니다. 원본의 글자수와 해시태그 개수를 확인하고 변환본과 원본을 따로 복사할 수 있습니다.",
        "/instagram.html",
        "인스타 줄바꿈, 인스타그램 빈줄, 줄바꿈 공백 변환, 해시태그 개수, 인스타 캡션 글자수, 스레드 줄바꿈, 점자 공백",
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
        if name == 'convert.html':
            html = html.replace('</head>', '  <link rel="stylesheet" href="reading-guide.css?v=20261214">\n</head>')
            html = html.replace('</body>', '<script src="reading-guide.js?v=20261214"></script>\n</body>')
            html = html.replace('src="convert.js?v=', 'src="convert.js?v=guide-')
        # 12월 쿠팡 파트너스 시범 운영. 지정한 페이지에만 한 곳씩 표시한다.
        partner_before = {'index.html': '<section class="section container" id="faq"', 'convert.html': '<section class="container">\n  <div class="ad-slot"'}.get(name)
        if partner_before:
            if html.count(partner_before) != 1:
                raise ValueError("광고 위치 확인 필요 " + name)
            html = html.replace('</head>', '<link rel="stylesheet" href="partner-feature.css?v=261214b">\n' + '</head>')
            html = html.replace(partner_before, '<aside id="nld-partner" aria-label="쿠팡 파트너스 광고" hidden></aside>\n<script defer src="partner-feature.js?v=261214"></script>\n' + partner_before)
        if name.endswith('.html'):
            html = html.replace('href="index.html"', 'href="/"')
        f.write(html)
    print("wrote", name, len(html))

# 본문·표제 등 주요 변경이 확인된 페이지만 실제 공개일을 기록한다.
SITEMAP = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://text.niceluckydays.com/</loc><changefreq>weekly</changefreq><priority>1.0</priority></url>
  <url><loc>https://text.niceluckydays.com/byte.html</loc><changefreq>weekly</changefreq><priority>0.9</priority></url>
  <url><loc>https://text.niceluckydays.com/instagram.html</loc><changefreq>weekly</changefreq><priority>0.9</priority></url>
  <url><loc>https://text.niceluckydays.com/convert.html</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>
  <url><loc>https://text.niceluckydays.com/about.html</loc><changefreq>monthly</changefreq><priority>0.3</priority></url>
  <url><loc>https://text.niceluckydays.com/privacy.html</loc><changefreq>yearly</changefreq><priority>0.2</priority></url>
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
