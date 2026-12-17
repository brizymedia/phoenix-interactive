# -*- coding: utf-8 -*-
"""
피닉스인터랙티브(행사 음향 · 조명 · 무대 · 섭외) 홈페이지 생성기.

  python tools/build_site.py

index · about · equipment · stage · gallery · casting · notice · notice-admin · contact · 404 와 sitemap.xml · robots.txt · llms.txt 를 만든다.
글 · 사진 목록은 이 파일 맨 위(회사 정보 · 자료)를 고치고 다시 돌린다. 결과 HTML 을 손으로 고치지 말 것.
사진은 assets/img/p/ (tools/import_photos.py 로 넣는다). 공지는 assets/data/notices.json.
글의 바탕은 기존 홈페이지 www.sound.kr (2026-12-17 받아 둠, _raw/) — 메뉴 · 「Sounds good!」 · 인사말 · 장비 15종 · 갤러리 6건 · 섭외 5팀을 그대로 살렸다.
"""
import os, json, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ════════════════════════ 회사 정보 (기존 홈페이지 sound.kr 바닥글 기준) ════════════════════════
NAME = '피닉스인터랙티브'
NAME_EN = 'PHOENIX INTERACTIVE'
NAME_FULL = '피닉스인터랙티브 · 행사 음향 · 조명 · 무대'
CEO = '신연선'
BIZNO = '109-86-52395'
ADDR = '경기도 성남시 분당구 판교역로10번길 6, B1'
ADDR2 = '경기도 이천시 마장면 덕이로 17'
TEL = '02-555-1560'
TEL_RAW = TEL.replace('-', '')
EMAIL = 'pro@sound.kr'
KAKAO = ''            # 카카오톡 채널 주소를 받으면 여기에
REPO = 'brizymedia/phoenix-interactive'   # 공지 관리자가 올린 공지(photos 가지)를 읽는 레포
BASE = 'https://brizymedia.github.io/phoenix-interactive'   # 도메인(sound.kr) 연결 뒤 여기만 바꾸고 다시 실행
NOINDEX = True        # 대표 확인 · 오픈 뒤 False
VERIFY = ''           # 네이버 · 구글 소유확인 태그(등록 뒤 넣는다 — 지우면 등록이 풀린다)
VER = "1"
EDIT_HASH = '52d665f76ea817c279a0ac416819bc566f7e5d0c0bfcc2a86877b366b8feedd6'   # 사장님 직접 수정 열쇠의 sha256 (열쇠 자체는 큰길브리지 Desktop 메모에만)
FORM_ENDPOINT = ''    # 문의 서버(Apps Script) 배포 뒤 /exec 주소. 비어 있으면 메일 앱으로 연결
MAP1 = 'https://map.naver.com/p/search/' + '%ED%8C%90%EA%B5%90%EC%97%AD%EB%A1%9C10%EB%B2%88%EA%B8%B8%206'
MAP2 = 'https://map.naver.com/p/search/' + '%EC%9D%B4%EC%B2%9C%EC%8B%9C%20%EB%A7%88%EC%9E%A5%EB%A9%B4%20%EB%8D%95%EC%9D%B4%EB%A1%9C%2017'
OG = BASE + '/assets/img/og.png'

NAV = [('about.html', '회사 소개'), ('equipment.html', '음향 장비'), ('stage.html', '조명 · 무대'),
       ('gallery.html', '행사 갤러리'), ('casting.html', '섭외'), ('contact.html', '견적 문의')]

# ════════════════════════ 자료 ════════════════════════
# 기존 대문 인사말 (원문 그대로 — 줄 단위로 스크롤에 맞춰 밝아진다)
WELCOME = [
    '영화 ‘쇼생크 탈출’에서',
    '남자 주인공 Tim Robbins가 독방에 갇힐 것을 각오하면서까지',
    '교도소 전체에 오페라 아리아를 들려주는 장면이 나옵니다.',
    '음악을 들으며 Morgan Freeman이 이런 독백을 하는데요.',
    '‘마치 아름다운 새 한 마리가 우리가 갇힌 새장에 날아 들어와',
    '그 벽을 무너뜨린 것 같았다. 그리고 아주 짧은 한 순간',
    '쇼생크의 모두는 자유를 느꼈다…’',
    '',
    '갸날픈 바이얼린의 선율이든',
    '무명의 인디 밴드 공연이든',
    '위대한 영웅의 스피치든',
    '<em>작은 소리를 큰 울림으로</em> 만들어야 할 때',
    '그들로 하여금 자유와 감동을 느끼게 하고 싶을 때',
    '저희가 함께 하겠습니다.',
    '감사합니다.',
]

# 장비 15종 — (코드, 이름, 분류, 한 줄 설명). 이름 · 사진은 기존 홈페이지 EQUIPMENT 그대로, 설명은 제품 종류만 적었다(수량 · 단가는 대표 확인 뒤)
EQ_CATS = [('all', '전체'), ('mic', '마이크'), ('wl', '무선 시스템'), ('mix', '믹싱 콘솔'), ('amp', '앰프'), ('spk', '스피커')]
EQ_CATN = dict(EQ_CATS)
EQUIP = [
    ('eq01', 'Shure BETA58', 'mic', '보컬용 다이내믹 마이크'),
    ('eq02', 'Shure KSM141', 'mic', '악기 · 합창용 콘덴서 마이크'),
    ('eq03', 'Shure ULXP4', 'wl', 'UHF 무선 마이크 수신기'),
    ('eq04', 'Shure ULXD 4Q', 'wl', '4채널 디지털 무선 수신기'),
    ('eq05', 'Shure UR4D', 'wl', '2채널 UHF-R 무선 수신기'),
    ('eq06', 'Countryman B3', 'mic', '옷깃에 다는 초소형 핀 마이크'),
    ('eq07', 'Midas M32R', 'mix', '컴팩트 디지털 믹싱 콘솔'),
    ('eq08', 'Midas M32', 'mix', '디지털 믹싱 콘솔'),
    ('eq09', 'ALLEN & HEATH Avantis', 'mix', '대형 디지털 믹싱 콘솔'),
    ('eq10', 'Powersoft M50Q', 'amp', '4채널 파워 앰프'),
    ('eq11', 'db Technologies ES802', 'spk', '컬럼형 포터블 PA 스피커'),
    ('eq12', 'HK AUDIO Polar 12', 'spk', '컬럼형 PA 스피커'),
    ('eq13', 'EAW SM109Z', 'spk', '무대 모니터 스피커'),
    ('eq14', 'Turbosound TXD-12M', 'spk', '무대 모니터 스피커'),
    ('eq15', 'HK AUDIO Contour Array', 'spk', '라인 어레이 스피커 시스템'),
]
BRANDS = ['SHURE', 'MIDAS', 'ALLEN &amp; HEATH', 'POWERSOFT', 'dB TECHNOLOGIES', 'HK AUDIO', 'EAW', 'TURBOSOUND', 'COUNTRYMAN']

# 조명 · 영상 · 무대 (기존 LIGHTING & STAGE)
STAGE = [
    ('light', '조명', 'LIGHTING', 'ls1', '무대와 객석의 분위기를 만드는 조명. 행사 성격과 공간 크기에 맞춰 무빙 라이트 · 워시 · 스팟 조명을 구성하고, 리허설 때 장면별로 맞춥니다.'),
    ('video', '영상', 'VIDEO', 'ls2', 'LED 스크린 · 프로젝터 · 카메라 중계. 발표 자료와 무대 영상, 현장 중계까지 한 흐름으로 송출합니다.'),
    ('stage', '무대', 'STAGE', 'ls3', '트러스 · 단상 · 백월. 실내 컨벤션홀부터 야외 광장까지, 행사장에 가장 잘 어울리는 무대를 제안합니다.'),
]

# 섭외 (기존 CASTING 게시판 5팀)
CAST = [('c1', '삼순이', '트로트 걸그룹'), ('c2', '아리현', '팝페라 아티스트'), ('c3', '제니스', '한국 대중 아카펠라의 정점'),
        ('c4', '김다솜', '아나운서'), ('c5', '시아(SIA)', '크로스오버 국악팀')]

# 행사 갤러리 (기존 GALLERY 게시판 6건 — 기간 · 장소 · 주최 · 규모는 게시글 그대로)
G_CATS = [('all', '전체'), ('corp', '기업 · 기관'), ('show', '연예 · 팬 행사'), ('fest', '축제 · 박람회')]
G_CATN = dict(G_CATS)
EVENTS = [
    dict(k='hd', n='현대 BS&C 창립 10주년 기념식', d='2018. 11. 02', p='플로팅 아일랜드 2F 컨벤션홀', h='현대 BS&C', s='300명', c='corp', i=['hd1', 'hd2', 'hd3', 'hd4']),
    dict(k='gx', n='삼성전자 Galaxy Note10 Unpack (미국 동시 중계)', d='2019. 08. 08', p='삼성전자 본사 7F 대강당', h='삼성전자', s='300명', c='corp', i=['gx1', 'gx2', 'gx3', 'gx4', 'gx5']),
    dict(k='tf', n='여행 FESTA 2019', d='2019. 10. 18 ~ 20', p='삼성동 코엑스 동문 앞 광장', h='강남구 · 한국경제신문', s='400명', c='fest', i=['tf1', 'tf2', 'tf3', 'tf4', 'tf5', 'tf6']),
    dict(k='jn', n='블랙핑크 제니 Press Interview', d='2018. 11. 12', p='서울 청담동 플랫폼엘', h='YG엔터테인먼트', s='50명', c='show', i=['jn1', 'jn2', 'jn3', 'jn4']),
    dict(k='sj', n='탤런트 송지효님 팬 싸인회', d='2019. 03. 10', p='스타필드 고양', h='CELDERMA', s='200명', c='show', i=['sj1', 'sj2', 'sj3', 'sj4']),
    dict(k='bh', n='문재인 대통령 취임 2년, 출입기자와의 만남', d='2019. 10. 25', p='청와대 녹지원', h='청와대', s='360명', c='corp', i=[]),   # 남은 사진이 방송 화면 갈무리뿐이라 싣지 않는다
]
CAPN = {c: e['n'] for e in EVENTS for c in e['i']}
CAPN.update({c: n for c, n, *_ in EQUIP})
CAPN.update({c: n for c, n, _ in CAST})

FAQ = [
    ('장비만 빌릴 수도 있나요?', '네. 마이크 · 무선 시스템 · 믹싱 콘솔 · 스피커를 필요한 만큼만 빌리실 수 있습니다. 행사 규모를 알려 주시면 알맞은 구성을 먼저 제안해 드립니다.'),
    ('엔지니어도 같이 오나요?', '음향 · 조명 운영이 필요한 행사는 장비와 함께 운영 인력이 현장에 나갑니다. 설치부터 리허설, 행사 진행, 철수까지 맡습니다.'),
    ('조명 · 영상 · 무대까지 한 번에 맡길 수 있나요?', '네. 음향과 함께 조명 · LED 영상 · 무대를 묶어 하나의 견적으로 드립니다. 업체를 따로 부를 필요가 없습니다.'),
    ('가수나 사회자 섭외도 되나요?', '현장에서 검증된 가수 · 공연팀 · 사회자를 행사 성격에 맞게 추천하고 섭외 · 진행을 도와 드립니다.'),
    ('견적은 어떻게 받나요?', f'전화({TEL}), 이메일, 견적 문의 양식 어느 쪽이든 괜찮습니다. 행사 날짜 · 장소 · 인원 · 필요한 장비를 알려 주시면 견적을 정리해 드립니다.'),
    ('어느 지역까지 가나요?', '판교 본점과 이천 사무소에서 출발해 서울 · 경기를 중심으로 행사를 지원합니다. 지방 행사는 일정과 운반 거리를 보고 안내드립니다.'),
]
NOTICES = json.load(open(os.path.join(ROOT, 'assets/data/notices.json'), encoding='utf-8'))
NJ = html.escape(json.dumps(NOTICES, ensure_ascii=False), quote=True).replace("'", '&#39;')

# ════════════════════════ 조각 ════════════════════════
esc = lambda s: html.escape(str(s), quote=True)
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'
CLOSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
PREV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>'
NEXT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'
PLUS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'


def img(code, cls='', alt=None, w=None, h=None, eager=False):
    ld = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    sz = f' width="{w}" height="{h}"' if (w and h) else ''
    return f'<img class="{cls}" src="assets/img/p/{code}.webp" alt="{esc(alt if alt is not None else CAPN.get(code, NAME))}"{sz}{ld}>'


def btn(href, text, cls='', ext=False):
    t = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a class="btn {cls}" href="{href}"{t}>{text}<span class="ar">{ARROW}</span></a>'


def eb(t):
    return f'<span class="eb"><i></i>{t}</span>'


def header(cur):
    items = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a>' for h, t in NAV)
    sheet = ''.join(f'<a class="m" href="{h}"><small>0{i + 1}</small>{t}</a>' for i, (h, t) in enumerate(NAV))
    return f'''<a class="skip" href="#main">본문으로 바로가기</a>
<header class="hdr"><div class="bar">
  <a class="logo" href="index.html" aria-label="{NAME} 처음으로"><img src="assets/img/logo-mark.png?v={VER}" alt="" width="40" height="40"><span class="lt"><b>PHOENIX</b><small>INTERACTIVE</small></span></a>
  <nav aria-label="주 메뉴">{items}</nav>
  <a class="tel" href="tel:{TEL_RAW}">{PHONE}{TEL}</a>
  <button class="mbtn" aria-label="메뉴 열기" aria-expanded="false" aria-controls="sheet"><i></i><i></i><i></i></button>
</div></header>
<div class="sheet" id="sheet">{sheet}
  <div class="sub"><a href="notice.html">공지사항</a><a href="quote.html">자동 견적서</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
  <div class="btns" style="margin-top:24px">{btn("tel:" + TEL_RAW, "전화 " + TEL, "acc")}</div>
</div>'''


def footer():
    return f'''<footer class="ft"><div class="wrap">
  <div class="ftop"><img src="assets/img/logo-h.webp" alt="{NAME_EN}" width="720" height="310" loading="lazy"><p class="motto">Sounds good!</p></div>
  <div class="grid">
    <div class="info"><b>{NAME}</b> · 대표 {CEO}<br>사업자등록번호 {BIZNO}<br>본점 {ADDR}<br>이천 사무소 {ADDR2}<br>대표전화 <a href="tel:{TEL_RAW}">{TEL}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></div>
    <div><h4>COMPANY</h4><a href="about.html">회사 소개</a><a href="gallery.html">행사 갤러리</a><a href="notice.html">공지사항</a></div>
    <div><h4>SERVICE</h4><a href="equipment.html">음향 장비</a><a href="stage.html">조명 · 영상 · 무대</a><a href="casting.html">가수 · 사회자 섭외</a><a href="quote.html">자동 견적서</a></div>
    <div><h4>CONTACT</h4><a href="contact.html">견적 문의</a><a href="tel:{TEL_RAW}">전화 {TEL}</a><a href="mailto:{EMAIL}">이메일</a></div>
  </div>
  <div class="copy"><span>COPYRIGHT © SINCE 2024 {NAME_EN}. ALL RIGHTS RESERVED.</span><span>작은 소리를 큰 울림으로</span></div>
  <div class="admin-entry"><a href="office.html" rel="nofollow"><svg viewBox="0 0 24 24" width="12" height="12" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>관리자 모드</a></div>
</div></footer>
<div class="dock"><a href="tel:{TEL_RAW}">전화 상담</a><a href="contact.html#form">견적 문의</a></div>
<script src="assets/app.js?v={VER}"></script>
<script src="assets/edit.js?v={VER}" defer></script>
<script defer src="https://www.ai-make.co.kr/stats/stats.js" data-site="phoenix"></script>'''


def jsonld_biz():
    d = {
        '@context': 'https://schema.org', '@type': 'ProfessionalService', '@id': BASE + '/#business', 'name': NAME, 'alternateName': [NAME_EN, '피닉스 인터랙티브'],
        'url': BASE + '/', 'image': OG, 'logo': BASE + '/assets/img/logo-h.png', 'telephone': TEL, 'email': EMAIL,
        'description': '행사 음향 장비 렌탈 · 운영, 조명 · 영상 · 무대, 가수 · 사회자 섭외까지 행사의 소리와 무대를 맡는 회사.',
        'address': {'@type': 'PostalAddress', 'addressCountry': 'KR', 'addressRegion': '경기도', 'addressLocality': '성남시 분당구', 'streetAddress': '판교역로10번길 6, B1'},
        'founder': {'@type': 'Person', 'name': CEO},
        'areaServed': {'@type': 'Country', 'name': '대한민국'},
        'knowsAbout': ['행사 음향', '음향 장비 렌탈', '무선 마이크', '디지털 믹싱 콘솔', '라인 어레이 스피커', '무대 조명', 'LED 영상', '무대 설치', '가수 섭외', '사회자 섭외'],
    }
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'


def jsonld_faq():
    d = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'


def page(fn, title, desc, body, cur='', extra_head='', cls=''):
    url = BASE + '/' + ('' if fn == 'index.html' else fn)
    robots = '<meta name="robots" content="noindex,nofollow">' if NOINDEX else ''
    edit_meta = ('<meta name="phx-edit" content="' + EDIT_HASH + '">') if fn not in ('notice-admin.html', '404.html') else ''
    out = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}
<meta name="theme-color" content="#0F0642">
{edit_meta}
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="assets/img/favicon.png?v={VER}">
<meta property="og:type" content="website"><meta property="og:locale" content="ko_KR"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{OG}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=IBM+Plex+Mono:wght@500;600&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="assets/style.css?v={VER}">
{extra_head}
</head>
<body class="{cls}">
{header(cur)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''
    open(os.path.join(ROOT, fn), 'w', encoding='utf-8', newline='\n').write(out)
    print('wrote', fn)


def phead(crumb, ebt, h1, lead='', bg=''):
    bgi = f'<div class="pbg" aria-hidden="true">{img(bg, "", alt="", eager=True)}</div>' if bg else ''
    return f'''<section class="phead">{bgi}<canvas class="embers" aria-hidden="true"></canvas><div class="wrap">
  <p class="crumb"><a href="index.html">HOME</a> / {crumb}</p>
  {eb(ebt)}
  <h1 class="rv">{h1}</h1>
  {f'<p class="lead rv d1">{lead}</p>' if lead else ''}
</div></section>'''


def cta_band(title='행사 날짜와 장소만 알려 주세요', sub='장비 · 조명 · 무대 · 섭외 중 필요한 것을 알려 주시면 행사에 맞는 구성과 견적을 정리해 드립니다.'):
    return f'''<section class="cta"><div class="wrap"><div class="box rv">
  <canvas class="embers" aria-hidden="true"></canvas>
  {eb('CONTACT US')}
  <h2>{title}</h2>
  <p>{sub}</p>
  <a class="phone" href="tel:{TEL_RAW}">{TEL}</a>
  <div class="btns">{btn("contact.html#form", "견적 문의하기", "acc")}{btn("mailto:" + EMAIL, "이메일 보내기", "line")}</div>
</div></div></section>'''


def eq_card(e, i, pick=True):
    code, n, c, sp = e
    add = f'<button type="button" class="add" data-add="{code}" aria-pressed="false" aria-label="{esc(n)} 견적에 담기">{PLUS}<span>담기</span></button>' if pick else ''
    return (f'<article class="eq rv d{i % 4 + 1}" data-c="{c}" data-code="{code}"><div class="im">{img(code, "", alt=n, w=600, h=600)}</div>'
            f'<div class="tx"><small>{EQ_CATN[c]}</small><h3>{esc(n)}</h3><p>{esc(sp)}</p></div>{add}</article>')


def meter(n=28):
    return '<div class="meter" aria-hidden="true">' + ''.join(f'<i style="--i:{k}"></i>' for k in range(n)) + '</div>'


def welcome_block():
    wl = ''.join(f'<span class="wl">{t}</span>' if t else '<span class="wl gap"></span>' for t in WELCOME)
    return f'''<section class="sec welcome" id="welcome"><div class="wrap wgrid">
  <div class="wside"><img src="assets/img/logo-v.webp" alt="" width="455" height="520" loading="lazy">{eb('WELCOME MESSAGE')}<p class="sig">{NAME}<br><b>대표 {CEO}</b></p></div>
  <p class="wtext" id="wtext">{wl}</p>
</div></section>'''


# ════════════════════════ 대문 ════════════════════════
def build_index():
    brands = ''.join(f'<span>{b}</span>' for b in BRANDS) * 2
    svc = [
        ('equipment.html', 'SOUND', '음향 장비', '마이크 · 무선 시스템 · 디지털 콘솔 · 라인 어레이까지, 행사장 크기에 맞춰 소리를 설계합니다.', 'desk'),
        ('stage.html', 'LIGHTING', '조명 · 영상', '무대 조명과 LED 영상, 현장 중계까지. 장면마다 빛과 화면을 맞춥니다.', 'ls1'),
        ('stage.html#stage', 'STAGE', '무대', '트러스 · 단상 · 백월. 행사장에 가장 잘 어울리는 무대를 제안합니다.', 'ls3'),
        ('casting.html', 'CASTING', '섭외 · 진행', '현장에서 검증된 가수 · 공연팀 · 사회자 섭외와 진행을 도와 드립니다.', 'tf5'),
    ]
    svcs = ''.join(f'<a class="svc rv d{i + 1}" href="{h}">{img(c, "", alt=t)}<div class="in"><span class="no">0{i + 1} · {e}</span><h3>{t}</h3><p>{p}</p><span class="more">자세히 보기{ARROW}</span></div></a>' for i, (h, e, t, p, c) in enumerate(svc))
    rack = ''.join(eq_card(e, i, pick=False) for i, e in enumerate(EQUIP[:8]))
    evs = [e for e in EVENTS if e['i']]
    gal = ''.join(f'<a class="gcard g{i} rv d{i % 3 + 1}" href="gallery.html#{e["k"]}">{img(e["i"][0], "", alt=e["n"])}<div class="cap"><small>{e["d"]} · {esc(e["p"])}</small><b>{esc(e["n"])}</b></div></a>' for i, e in enumerate(evs))
    cast = ''.join(f'<a class="cast rv d{i % 5 + 1}" href="casting.html">{img(c, "", alt=n)}<div class="cap"><b>{n}</b><small>{d}</small></div></a>' for i, (c, n, d) in enumerate(CAST))
    notes = ''.join(f'<li><a href="notice.html#n{i}"><time>{esc(n["d"])}</time><span class="t">{esc(n["t"])}</span></a></li>' for i, n in enumerate(NOTICES[:3]))
    faq = ''.join(f'<details class="rv"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ[:5])
    sw = ''.join(f'<button type="button" data-img="assets/img/p/{c}.webp" aria-pressed="{"true" if k == 0 else "false"}">{n}</button>' for k, (_, n, _e, c, _p) in enumerate(STAGE))
    body = f'''
<section class="hero" aria-label="{NAME} 소개">
  <canvas class="embers" id="heroEmbers" aria-hidden="true"></canvas>
  <div class="ring" aria-hidden="true"></div>
  <div class="wrap hgrid">
    <div class="htxt">
      {eb('SOUND · LIGHTING · STAGE · CASTING')}
      <h1><span class="l1">작은 소리를</span><span class="l2"><em>큰 울림</em>으로</span></h1>
      <p class="sub">음향 장비와 엔지니어, 조명 · 영상 · 무대, 가수와 사회자 섭외까지. 행사의 소리와 무대를 한 팀이 맡습니다.</p>
      <div class="btns">{btn("contact.html#form", "견적 문의", "acc")}{btn("equipment.html", "보유 장비 보기", "line")}</div>
    </div>
    <div class="monitor">
      <div class="scr"><video autoplay muted loop playsinline preload="metadata" poster="assets/video/hero.jpg" aria-label="음향 콘솔을 다루는 엔지니어 영상"><source src="assets/video/hero.mp4" type="video/mp4"></video>
        <span class="rec"><i></i>LIVE MIX</span><span class="tc" id="tc">00:00:00:00</span></div>
      {meter()}
      <div class="mlabel"><span>MASTER L/R</span><span>Sounds good!</span></div>
    </div>
  </div>
  <a class="scroll" href="#welcome" aria-label="인사말로 내려가기"><span>SCROLL</span></a>
</section>
<div class="ticker" aria-hidden="true"><div class="tr">{brands}</div></div>

{welcome_block()}

<section class="sec" id="service"><div class="wrap">
  <div class="sechead"><div>{eb('WHAT WE DO')}<h2 class="h2 rv">행사의 <span class="gd">소리와 무대</span>를 맡습니다</h2></div>
    <p class="lead rv">음향만, 조명만 따로 부르지 않으셔도 됩니다. 필요한 것만 골라 한 팀에게 맡기세요.</p></div>
  <div class="svcs">{svcs}</div>
</div></section>

<section class="sec rackbg" id="equipment"><div class="wrap">
  <div class="sechead"><div>{eb('EQUIPMENT')}<h2 class="h2 rv">현장에서 쓰는 <span class="gd">장비</span></h2></div>{btn("equipment.html", "장비 15종 전체 보기", "ghost sm")}</div>
  <div class="rack">{rack}</div>
</div></section>

<section class="sec" id="gallery"><div class="wrap">
  <div class="sechead"><div>{eb('GALLERY')}<h2 class="h2 rv">함께한 <span class="gd">현장</span></h2></div>{btn("gallery.html", "행사 갤러리 전체", "ghost sm")}</div>
  <div class="ggrid">{gal}</div>
</div></section>

<section class="sec stagesec" id="stage"><div class="wrap two">
  <div>{eb('LIGHTING &amp; STAGE')}<h2 class="h2 rv">빛과 화면, <span class="gd">무대</span>까지</h2>
    <p class="lead rv">고객님의 행사장에 가장 잘 어울리는 조명 · 영상 시스템과 무대를 제안 드립니다.</p>
    <div class="btns rv d1" style="margin-top:26px">{btn("stage.html", "조명 · 무대 보기", "line")}</div></div>
  <div class="spot rv d1" id="spot">{img("ls1", "", alt="조명 · 영상 · 무대")}<div class="beam" aria-hidden="true"></div><div class="sw" role="group" aria-label="장면 바꾸기">{sw}</div></div>
</div></section>

<section class="sec" id="casting"><div class="wrap">
  <div class="sechead"><div>{eb('CASTING')}<h2 class="h2 rv">현장에서 검증된 <span class="gd">가수 · 공연팀 · 사회자</span></h2></div>{btn("casting.html", "섭외 &amp; 진행 문의", "ghost sm")}</div>
  <div class="casts">{cast}</div>
</div></section>

<section class="sec paper" id="faq"><div class="wrap two">
  <div>{eb('FAQ')}<h2 class="h2 rv">자주 묻는 <span class="gd">질문</span></h2>
    <ul class="notes rv d1">{notes}</ul><div style="margin-top:18px">{btn("notice.html", "공지 전체 보기", "ghost sm")}</div></div>
  <div class="faq">{faq}</div>
</div></section>

<section class="sec" id="office"><div class="wrap">
  <div class="sechead"><div>{eb('LOCATION')}<h2 class="h2 rv">판교 본점 · <span class="gd">이천 사무소</span></h2></div></div>
  <div class="offices">
    <a class="office rv d1" href="{MAP1}" target="_blank" rel="noopener"><small>HEAD OFFICE</small><b>본점</b><span>{ADDR}</span><em>네이버 지도 {ARROW}</em></a>
    <a class="office rv d2" href="{MAP2}" target="_blank" rel="noopener"><small>ICHEON OFFICE</small><b>이천 사무소</b><span>{ADDR2}</span><em>네이버 지도 {ARROW}</em></a>
    <a class="office rv d3" href="tel:{TEL_RAW}"><small>CALL</small><b>{TEL}</b><span>{EMAIL}</span><em>전화 걸기 {ARROW}</em></a>
  </div>
</div></section>
{cta_band()}
'''
    page('index.html', f'{NAME} | 행사 음향 장비 · 조명 · 영상 · 무대 · 가수 사회자 섭외', '피닉스인터랙티브(PHOENIX INTERACTIVE) — 행사 음향 장비 렌탈과 운영, 조명 · LED 영상 · 무대, 가수 · 공연팀 · 사회자 섭외. 판교 본점 · 이천 사무소. 02-555-1560',
         body, 'index.html', extra_head=VERIFY + jsonld_biz() + jsonld_faq(), cls='home')


# ════════════════════════ 회사 소개 ════════════════════════
def build_about():
    info = f'''<div><dt>상호</dt><dd>{NAME} ({NAME_EN})</dd></div><div><dt>대표</dt><dd>{CEO}</dd></div>
    <div><dt>사업자등록번호</dt><dd>{BIZNO}</dd></div><div><dt>본점</dt><dd>{ADDR}</dd></div><div><dt>이천 사무소</dt><dd>{ADDR2}</dd></div>
    <div><dt>대표전화</dt><dd><a href="tel:{TEL_RAW}">{TEL}</a></dd></div><div><dt>이메일</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>'''
    cards = [('SOUND', '음향', ['행사 음향 장비 렌탈', '음향 엔지니어 운영', '무선 마이크 · 콘솔 · 스피커 구성']),
             ('LIGHTING · VIDEO', '조명 · 영상', ['무대 · 객석 조명', 'LED 스크린 · 프로젝터', '현장 촬영 · 중계 송출']),
             ('STAGE', '무대', ['트러스 · 단상 · 백월', '실내 컨벤션 · 야외 광장', '설치부터 철수까지']),
             ('CASTING', '섭외', ['가수 · 공연팀 섭외', '전문 사회자 · 아나운서', '공연 진행 지원'])]
    cs = ''.join(f'<div class="card rv d{i + 1}"><small>{e}</small><h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in L)}</ul></div>' for i, (e, t, L) in enumerate(cards))
    body = phead('회사 소개', 'ABOUT US', '작은 소리를<br><span class="gd">큰 울림</span>으로', '갸날픈 바이얼린의 선율이든, 위대한 영웅의 스피치든. 행사의 소리를 맡는 피닉스인터랙티브입니다.', bg='desk') + welcome_block() + f'''
<section class="sec"><div class="wrap">
  <div class="sechead"><div>{eb('WHAT WE DO')}<h2 class="h2 rv">피닉스인터랙티브가 <span class="gd">하는 일</span></h2></div></div>
  <div class="cards4">{cs}</div>
</div></section>

<section class="sec logosec"><div class="wrap two">
  <div class="rv lgwrap"><img class="biglogo" src="assets/img/logo-v.webp" alt="{NAME_EN} 로고" width="455" height="520" loading="lazy"></div>
  <div>{eb('BRAND')}<h2 class="h2 rv">불사조처럼, <span class="gd">다시 날아오르는 소리</span></h2>
    <p class="lead rv d1">로고의 불사조는 꺼진 무대에 다시 불이 들어오는 순간을, 둥근 호는 소리가 퍼져 나가는 울림을 닮았습니다. 금빛에서 붉은빛으로 번지는 색은 조명이 켜지는 첫 장면의 색입니다.</p></div>
</div></section>

<section class="sec paper"><div class="wrap two">
  <div>{eb('INFO')}<h2 class="h2 rv">회사 정보</h2></div>
  <dl class="info2 rv d1">{info}</dl>
</div></section>
{cta_band()}
'''
    page('about.html', f'회사 소개 | {NAME}', '피닉스인터랙티브(PHOENIX INTERACTIVE) 회사 소개. 행사 음향 · 조명 · 영상 · 무대 · 섭외. 대표 신연선, 판교 본점 · 이천 사무소.', body, 'about.html')


# ════════════════════════ 음향 장비 ════════════════════════
def build_equipment():
    cnt = {k: sum(1 for e in EQUIP if e[2] == k) for k, _ in EQ_CATS}; cnt['all'] = len(EQUIP)
    filt = ''.join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{n}<small>{cnt[k]}</small></button>' for k, n in EQ_CATS)
    cards = ''.join(eq_card(e, i) for i, e in enumerate(EQUIP))
    body = phead('음향 장비', 'EQUIPMENT', '현장에서 쓰는<br><span class="gd">음향 장비</span>', '마이크부터 무선 시스템, 디지털 콘솔, 앰프, 스피커까지. 필요한 장비를 담아 견적을 받아 보세요.', bg='desk2') + f'''
<section class="sec"><div class="wrap eqwrap">
  <div>
    <div class="filters" role="group" aria-label="장비 분류">{filt}</div>
    <div class="eqgrid" id="eqgrid">{cards}</div>
    <p class="note">장비 사진은 제품 예시입니다. 보유 수량과 행사별 구성은 문의 주시면 안내드립니다.</p>
  </div>
  <aside class="cart" id="cart" aria-live="polite">
    {eb('MY RACK')}
    <div class="cnt"><b id="cartN">0</b><small>개 담음</small></div>
    <ol id="cartList"></ol>
    <a class="btn acc" id="cartGo" href="contact.html#form">이 장비로 견적 문의<span class="ar">{ARROW}</span></a>
    <button type="button" class="clr" id="cartClr">비우기</button>
  </aside>
</div></section>

<section class="sec rackbg"><div class="wrap two">
  <div>{eb('ENGINEER')}<h2 class="h2 rv">장비만큼 중요한 건 <span class="gd">귀</span>입니다</h2></div>
  <div class="prose rv d1"><p>같은 장비라도 행사장의 울림, 객석의 크기, 연사의 목소리에 따라 소리가 달라집니다. 설치 뒤 리허설에서 소리를 먼저 잡고, 행사 내내 콘솔 앞을 지킵니다.</p>
  <ul class="ticks"><li>행사장 확인 · 장비 구성 제안</li><li>설치 · 사운드 체크 · 리허설</li><li>행사 진행 중 실시간 운영</li><li>철수 · 정리</li></ul></div>
</div></section>
{cta_band()}
'''
    page('equipment.html', f'음향 장비 | {NAME}', '피닉스인터랙티브 행사 음향 장비 — Shure 무선 마이크, Midas · Allen & Heath 디지털 콘솔, Powersoft 앰프, HK Audio · EAW · Turbosound 스피커. 장비를 담아 견적 문의.', body, 'equipment.html')


# ════════════════════════ 조명 · 영상 · 무대 ════════════════════════
def build_stage():
    rows = ''.join(f'''<article class="srow rv" id="{k}"><div class="im spotlit">{img(c, "", alt=n)}</div>
  <div class="tx"><span class="no">0{i + 1} · {e}</span><h2>{n}</h2><p>{p}</p>{btn("contact.html?cat=" + k + "#form", n + " 견적 문의", "ghost sm")}</div></article>''' for i, (k, n, e, c, p) in enumerate(STAGE))
    strip = ''.join(f'<figure>{img(c, "")}<figcaption>{esc(CAPN[c])}</figcaption></figure>' for c in ['hd4', 'tf2', 'jn1', 'gx1', 'hd3', 'tf1'])
    body = phead('조명 · 영상 · 무대', 'LIGHTING &amp; STAGE', '빛과 화면,<br><span class="gd">무대</span>까지', '고객님의 행사장에 가장 잘 어울리는 조명 영상 시스템과 무대를 제안 드립니다.', bg='lamp') + f'''
<section class="sec"><div class="wrap srows">{rows}</div></section>
<section class="sec rackbg"><div class="wrap">
  <div class="sechead"><div>{eb('ON STAGE')}<h2 class="h2 rv">현장에서는 <span class="gd">이렇게</span></h2></div>{btn("gallery.html", "행사 갤러리", "ghost sm")}</div>
  <div class="strip" tabindex="0" aria-label="현장 사진 가로 스크롤">{strip}</div>
</div></section>
{cta_band()}
'''
    page('stage.html', f'조명 · 영상 · 무대 | {NAME}', '피닉스인터랙티브 조명 · LED 영상 · 무대. 행사장에 가장 잘 어울리는 조명 영상 시스템과 무대를 제안합니다.', body, 'stage.html')


# ════════════════════════ 행사 갤러리 ════════════════════════
def build_gallery():
    cnt = {k: sum(1 for e in EVENTS if e['c'] == k) for k, _ in G_CATS}; cnt['all'] = len(EVENTS)
    filt = ''.join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{n}<small>{cnt[k]}</small></button>' for k, n in G_CATS)

    def card(i, e):
        meta = f'<dl><div><dt>기간</dt><dd>{e["d"]}</dd></div><div><dt>장소</dt><dd>{esc(e["p"])}</dd></div><div><dt>주최</dt><dd>{esc(e["h"])}</dd></div><div><dt>규모</dt><dd>{e["s"]}</dd></div></dl>'
        if e['i']:
            im = f'<div class="im">{img(e["i"][0], "", alt=e["n"])}<span class="cnt">{len(e["i"])} PHOTOS</span></div>'
            return f'<button type="button" class="pj rv d{i % 3 + 1}" id="{e["k"]}" data-c="{e["c"]}" data-k="{i}" aria-label="{esc(e["n"])} 사진 {len(e["i"])}장 보기">{im}<div class="tx"><small>{G_CATN[e["c"]]}</small><h3>{esc(e["n"])}</h3>{meta}</div></button>'
        return f'<div class="pj nophoto rv d{i % 3 + 1}" id="{e["k"]}" data-c="{e["c"]}"><div class="im"><img src="assets/img/logo-mark.png" alt="" loading="lazy"><span class="cnt">현장 기록</span></div><div class="tx"><small>{G_CATN[e["c"]]}</small><h3>{esc(e["n"])}</h3>{meta}</div></div>'
    cards = ''.join(card(i, e) for i, e in enumerate(EVENTS))
    data = html.escape(json.dumps([{'n': e['n'], 'c': e['d'] + ' · ' + e['p'], 'i': e['i']} for e in EVENTS], ensure_ascii=False), quote=True)
    body = phead('행사 갤러리', 'GALLERY', '함께한 <span class="gd">현장</span>', '기업 기념식, 제품 발표회, 축제, 팬 행사까지. 피닉스인터랙티브가 소리를 맡은 현장입니다.', bg='hd4') + f'''
<section class="sec"><div class="wrap">
  <div class="filters" role="group" aria-label="행사 분류">{filt}</div>
  <div class="pf" id="pf" data-p="{data}">{cards}</div>
  <p class="note">카드를 누르면 현장 사진을 크게 볼 수 있어요.</p>
</div></section>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="현장 사진 크게 보기">
  <button class="x" type="button" aria-label="닫기">{CLOSE}</button><button class="pv" type="button" aria-label="이전 사진">{PREV}</button><button class="nx" type="button" aria-label="다음 사진">{NEXT}</button>
  <figure><img src="" alt=""><figcaption></figcaption></figure>
</div>
{cta_band('우리 행사도 이렇게', '행사 성격과 규모를 알려 주시면 비슷한 현장의 장비 · 조명 · 무대 구성으로 견적을 드립니다.')}'''
    page('gallery.html', f'행사 갤러리 | {NAME}', '피닉스인터랙티브 행사 갤러리 — 현대 BS&C 창립 10주년, 삼성전자 Galaxy Note10 Unpack, 여행 FESTA 2019, 블랙핑크 제니 Press Interview, 송지효 팬 싸인회, 청와대 출입기자 행사.', body, 'gallery.html')


# ════════════════════════ 섭외 ════════════════════════
def build_casting():
    cards = ''.join(f'<article class="castc rv d{i % 3 + 1}"><div class="im">{img(c, "", alt=n)}</div><div class="tx"><small>CASTING 0{i + 1}</small><h3>{n}</h3><p>{d}</p>{btn("contact.html?cat=cast&amp;who=" + c + "#form", "섭외 문의", "ghost sm")}</div></article>' for i, (c, n, d) in enumerate(CAST))
    kinds = [('가수 · 공연팀', '트로트 · 팝페라 · 아카펠라 · 국악 크로스오버'), ('사회자', '아나운서 · 전문 MC · 행사 진행'), ('진행 지원', '리허설 · 큐시트 · 무대 음향 연계')]
    ks = ''.join(f'<li class="rv d{i + 1}"><b>{a}</b><span>{b}</span></li>' for i, (a, b) in enumerate(kinds))
    body = phead('섭외', 'CASTING', '현장에서 검증된<br><span class="gd">가수 · 공연팀 · 사회자</span>', '섭외 &amp; 진행 도와 드립니다.', bg='tf4') + f'''
<section class="sec"><div class="wrap"><div class="castgrid">{cards}</div></div></section>
<section class="sec rackbg"><div class="wrap two">
  <div>{eb('HOW')}<h2 class="h2 rv">무대와 소리를 아는 팀이 <span class="gd">섭외</span>합니다</h2>
    <p class="lead rv">공연팀이 서는 무대의 음향 · 조명을 같은 팀이 맡으니, 리허설부터 본 공연까지 손발이 맞습니다.</p></div>
  <ul class="kinds">{ks}</ul>
</div></section>
{cta_band('어떤 무대인지 알려 주세요', '행사 성격과 관객층, 예산을 알려 주시면 어울리는 가수 · 공연팀 · 사회자를 추천해 드립니다.')}'''
    page('casting.html', f'가수 · 공연팀 · 사회자 섭외 | {NAME}', '피닉스인터랙티브 섭외 — 트로트 걸그룹 삼순이, 팝페라 아리현, 아카펠라 제니스, 아나운서 김다솜, 크로스오버 국악팀 시아(SIA). 현장에서 검증된 가수 · 공연팀 · 사회자 섭외 & 진행.', body, 'casting.html')


# ════════════════════════ 공지 ════════════════════════
def build_notice():
    items = ''.join(f'<article class="nt rv" id="n{i}"><time>{esc(n["d"])}</time><h3>{esc(n["t"])}</h3><p>{esc(n["b"])}</p></article>' for i, n in enumerate(NOTICES))
    live = f'''<script>
(function(){{
  var box=document.getElementById('nlist'); if(!box||location.protocol.indexOf('http')!==0) return;
  function esc(t){{return String(t==null?'':t).replace(/[&<>"]/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c];}});}}
  fetch('https://raw.githubusercontent.com/{REPO}/photos/photos/notices.json?t='+Math.floor(Date.now()/120000),{{cache:'no-store'}}).then(function(r){{return r.ok?r.json():null;}}).then(function(j){{
    if(!j||!j.notices||!j.notices.length) return;
    var st=[]; try{{st=JSON.parse(box.getAttribute('data-static')||'[]');}}catch(x){{}}
    box.innerHTML=j.notices.concat(st).map(function(n,i){{return '<article class="nt in" id="n'+i+'"><time>'+esc(n.d)+'</time><h3>'+esc(n.t)+'</h3><p>'+esc(n.b||'')+'</p></article>';}}).join('');
  }}).catch(function(){{}});
}})();
</script>'''
    body = phead('공지사항', 'NOTICE', '공지사항', '새 소식과 행사 안내를 알려 드립니다.') + f'<section class="sec"><div class="wrap narrow" id="nlist" data-static=\'{NJ}\'>{items}</div></section>' + live + cta_band()
    page('notice.html', f'공지사항 | {NAME}', '피닉스인터랙티브 공지사항.', body, '')


def build_notice_admin():
    import re
    pd = open(os.path.join(ROOT, 'tools/port_docs.py'), encoding='utf-8').read()
    m = re.search(r"^GALLERY_URL\s*=\s*'([^']*)'", pd, re.M)
    gurl = m.group(1) if m else ''
    body = f"""<section class="phead" style="padding-bottom:30px"><div class="wrap">{eb('ADMIN')}<h1 style="font-size:clamp(30px,5vw,52px)">공지사항 관리</h1>
<p class="lead">공지를 쓰면 홈페이지 공지사항에 올라갑니다(몇 분 안에). 사진 올리기와 같은 비밀번호를 씁니다.</p></div></section>
<section class="sec" style="padding-top:20px"><div class="wrap" style="max-width:900px">
<div class="nadm">
<div id="setup" class="box" hidden></div>
<form class="form" id="login" style="max-width:420px"><label>비밀번호<input type="password" id="pw" autocomplete="current-password"></label><button class="btn acc" type="submit">들어가기<span class="ar">{ARROW}</span></button><p id="lmsg" class="msg err"></p></form>
<div id="panel" hidden>
  <form class="form box" id="nf"><input type="hidden" id="nid">
    <div class="row2"><label>날짜<input id="nd" placeholder="2026.12.20"></label><label>NEW 표시<select id="nn"><option value="1">표시함</option><option value="0">표시 안 함</option></select></label></div>
    <label>제목 *<input id="nt" maxlength="120"></label>
    <label>내용 (선택)<textarea id="nb" rows="4" maxlength="1500" placeholder="자세한 안내가 있으면 적어 주세요."></textarea></label>
    <div class="btns"><button class="btn acc" type="submit">저장하기<span class="ar">{ARROW}</span></button><button class="btn ghost" type="button" id="nreset">새로 쓰기<span class="ar">{ARROW}</span></button></div>
    <p id="nmsg" class="msg" role="status"></p>
  </form>
  <h2 class="h2" style="font-size:26px;margin:36px 0 6px">올린 공지</h2>
  <div id="nlist"></div>
</div>
</div>
<script>
(function(){{
  var SERVER = '{gurl}', KEY = 'phx-notice-pw';
  var $ = function(i){{ return document.getElementById(i); }};
  var pw = ''; try {{ pw = sessionStorage.getItem(KEY) || ''; }} catch(e) {{}}
  var list = [];
  function esc(t){{ return String(t==null?'':t).replace(/[&<>"]/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c];}}); }}
  function call(body){{ body.pw = pw; return fetch(SERVER, {{method:'POST', headers:{{'Content-Type':'text/plain;charset=utf-8'}}, body: JSON.stringify(body)}}).then(function(r){{return r.json();}}); }}
  function today(){{ var d=new Date(); return d.getFullYear()+'.'+('0'+(d.getMonth()+1)).slice(-2)+'.'+('0'+d.getDate()).slice(-2); }}
  function reset(){{ $('nid').value=''; $('nd').value=today(); $('nt').value=''; $('nb').value=''; $('nn').value='1'; }}
  function draw(){{
    $('nlist').innerHTML = list.length ? list.map(function(n,i){{
      return '<div class="nrow"><time>'+esc(n.d)+'</time><span class="t">'+esc(n.t)+(n.n?'<span class="new">NEW</span>':'')+(n.b?'<small>'+esc(n.b)+'</small>':'')+'</span><span class="btns"><button class="btn sm ghost" data-e="'+i+'">수정</button><button class="btn sm" data-x="'+i+'">삭제</button></span></div>';
    }}).join('') : '<p class="msg">아직 이 화면으로 올린 공지가 없습니다. (처음 열 때 홈페이지에 보이는 기본 공지는 사이트에 들어 있는 것입니다.)</p>';
  }}
  function open(){{
    $('login').hidden = true; $('panel').hidden = false; reset();
    call({{action:'notice-list'}}).then(function(j){{ if(j && j.ok){{ list=j.notices||[]; draw(); }} else {{ $('login').hidden=false; $('panel').hidden=true; $('lmsg').textContent=(j&&j.error)||'열 수 없습니다.'; }} }})
      .catch(function(){{ $('lmsg').textContent='서버에 연결하지 못했습니다.'; $('login').hidden=false; $('panel').hidden=true; }});
  }}
  if(!SERVER){{
    $('login').hidden = true;
    var s = $('setup'); s.hidden = false;
    s.innerHTML = '<b>아직 공지 서버가 연결되지 않았습니다.</b><br>큰길브리지가 사진 업로드 서버(apps-script/gallery)를 배포하고 주소를 넣으면 이 화면이 열립니다. 그 전에는 큰길브리지(1533-7295)에 공지 내용을 알려 주세요.';
  }}
  $('login').addEventListener('submit', function(e){{ e.preventDefault(); pw = $('pw').value; if(!pw) return; try {{ sessionStorage.setItem(KEY, pw); }} catch(x) {{}} open(); }});
  $('nf').addEventListener('submit', function(e){{
    e.preventDefault();
    var t = $('nt').value.trim(); if(!t){{ $('nmsg').textContent='제목을 적어 주세요.'; return; }}
    $('nmsg').textContent='저장하는 중…';
    call({{action:'notice-save', notice:{{id:$('nid').value, d:$('nd').value, t:t, b:$('nb').value, n:$('nn').value==='1'}}}})
      .then(function(j){{ if(j&&j.ok){{ list=j.notices; draw(); reset(); $('nmsg').textContent='저장했습니다. 홈페이지에는 몇 분 안에 보입니다.'; }} else $('nmsg').textContent=(j&&j.error)||'저장하지 못했습니다.'; }})
      .catch(function(){{ $('nmsg').textContent='서버에 연결하지 못했습니다.'; }});
  }});
  $('nreset').addEventListener('click', reset);
  $('nlist').addEventListener('click', function(e){{
    var b = e.target.closest('button'); if(!b) return;
    if(b.dataset.e){{ var n=list[+b.dataset.e]; $('nid').value=n.id; $('nd').value=n.d; $('nt').value=n.t; $('nb').value=n.b||''; $('nn').value=n.n?'1':'0'; scrollTo({{top:0,behavior:'smooth'}}); }}
    if(b.dataset.x && confirm('이 공지를 삭제할까요?')){{ var n2=list[+b.dataset.x]; call({{action:'notice-delete', id:n2.id}}).then(function(j){{ if(j&&j.ok){{ list=j.notices; draw(); }} else alert((j&&j.error)||'삭제하지 못했습니다.'); }}); }}
  }});
  if(SERVER && pw) open();
}})();
</script></div></section>"""
    page('notice-admin.html', f'공지사항 관리 | {NAME}', '공지사항 관리 화면', body, '', extra_head='' if NOINDEX else '<meta name="robots" content="noindex,nofollow">')


# ════════════════════════ 견적 문의 ════════════════════════
def build_contact():
    cats = [('sound', '음향 장비 · 엔지니어'), ('light', '조명'), ('video', '영상 · LED'), ('stage', '무대'), ('cast', '가수 · 사회자 섭외'), ('all', '행사 전체 운영')]
    chips = ''.join(f'<label class="chip"><input type="checkbox" name="cats" value="{k}" data-n="{esc(n)}"><span>{n}</span></label>' for k, n in cats)
    names = {c: n for c, n, *_ in EQUIP}
    names.update({c: n + ' (섭외)' for c, n, _ in CAST})
    eqd = html.escape(json.dumps(names, ensure_ascii=False), quote=True)
    faq = ''.join(f'<details class="rv"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ)
    body = phead('견적 문의', 'CONTACT US', '행사 날짜와 장소만<br><span class="gd">알려 주세요</span>', '전화, 이메일, 아래 양식 어느 쪽이든 괜찮습니다.') + f'''
<section class="sec"><div class="wrap cgrid">
  <form class="form rv" id="form" data-endpoint="{FORM_ENDPOINT}" data-tel="{TEL}" data-email="{EMAIL}" data-eq="{eqd}" novalidate>
    <h2>견적 문의</h2>
    <label>성함 · 회사명<input name="name" required autocomplete="organization" placeholder="예: ○○ 주식회사 홍길동 팀장"></label>
    <div class="row2"><label>연락처<input name="phone" required type="tel" inputmode="tel" autocomplete="tel" placeholder="010-0000-0000"></label><label>이메일 (선택)<input name="email" type="email" autocomplete="email" placeholder="name@company.com"></label></div>
    <fieldset class="fset"><legend>필요한 것 (여러 개 선택)</legend><div class="chips">{chips}</div></fieldset>
    <div class="picked" id="picked" hidden><b>담아 온 장비 · 섭외</b><ul></ul></div>
    <label>행사명<input name="event" placeholder="예: 2026 ○○ 창립 기념식"></label>
    <div class="row2"><label>행사 날짜<input name="date" placeholder="예: 3월 14일 / 미정"></label><label>예상 인원<input name="people" placeholder="예: 300명"></label></div>
    <label>장소<input name="place" placeholder="예: 판교 ○○ 컨벤션홀 / 야외 광장"></label>
    <label>문의 내용<textarea name="msg" rows="4" placeholder="행사 순서, 공연 여부, 필요한 마이크 수 등 알려 주실 내용"></textarea></label>
    <label class="agree"><input type="checkbox" name="agree" required> 문의 답변을 위해 성함 · 연락처 · 이메일을 사용하는 데 동의합니다.</label>
    <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
    <button class="btn acc" type="submit">문의 보내기<span class="ar">{ARROW}</span></button>
    <p class="fmsg" role="status" aria-live="polite"></p>
  </form>
  <aside class="rv d1">
    <a class="cc big" href="tel:{TEL_RAW}"><b>대표전화</b><span>{TEL}</span></a>
    <a class="cc" href="mailto:{EMAIL}"><b>이메일</b><span>{EMAIL}</span></a>
    <div class="cc plain"><b>본점</b><span>{ADDR}</span><a class="map" href="{MAP1}" target="_blank" rel="noopener">네이버 지도에서 보기 →</a></div>
    <div class="cc plain"><b>이천 사무소</b><span>{ADDR2}</span><a class="map" href="{MAP2}" target="_blank" rel="noopener">네이버 지도에서 보기 →</a></div>
    <a class="cc" href="quote.html"><b>자동 견적서</b><span>항목을 골라 바로 견적서 만들기</span></a>
  </aside>
</div></section>
<section class="sec paper"><div class="wrap two">
  <div>{eb('FAQ')}<h2 class="h2 rv">자주 묻는 <span class="gd">질문</span></h2></div>
  <div class="faq">{faq}</div>
</div></section>'''
    page('contact.html', f'견적 문의 | {NAME}', f'피닉스인터랙티브 행사 음향 · 조명 · 무대 · 섭외 견적 문의. 대표전화 {TEL}, {EMAIL}.', body, 'contact.html', extra_head=jsonld_faq())


def build_404():
    body = f'<section class="phead"><canvas class="embers" aria-hidden="true"></canvas><div class="wrap">{eb("404")}<h1>찾는 페이지가 없어요</h1><p class="lead">주소가 바뀌었거나 잘못 입력되었을 수 있어요.</p><div class="btns" style="margin-top:24px">{btn("index.html", "처음으로", "acc")}</div></div></section>'
    page('404.html', f'페이지를 찾을 수 없어요 | {NAME}', '페이지를 찾을 수 없습니다.', body)


def build_seo():
    pages = ['', 'about.html', 'equipment.html', 'stage.html', 'gallery.html', 'casting.html', 'notice.html', 'contact.html', 'quote.html']
    today = datetime.date.today().isoformat()
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{BASE}/{p}</loc><lastmod>{today}</lastmod></url>\n' for p in pages) + '</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write(sm)
    rb = ('User-agent: *\nDisallow: /\n' if NOINDEX else 'User-agent: *\nAllow: /\nDisallow: /contract.html\nDisallow: /statement.html\nDisallow: /office.html\nDisallow: /schedule.html\nDisallow: /upload.html\nDisallow: /notice-admin.html\n') + f'Sitemap: {BASE}/sitemap.xml\n'
    open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8', newline='\n').write(rb)
    ll = f'''# {NAME} ({NAME_EN})
> 행사 음향 장비 렌탈 · 운영, 조명 · LED 영상 · 무대, 가수 · 공연팀 · 사회자 섭외를 맡는 회사. 슬로건 「Sounds good!」 — 작은 소리를 큰 울림으로.

- 대표: {CEO} · 사업자등록번호 {BIZNO}
- 대표전화 {TEL} · {EMAIL}
- 본점: {ADDR} / 이천 사무소: {ADDR2}
- 음향 장비: {', '.join(n for _, n, *_ in EQUIP)}
- 조명 · 영상 · 무대: 무대 조명, LED 스크린 · 프로젝터 · 현장 중계, 트러스 · 단상 · 백월
- 섭외: {', '.join(f'{n}({d})' for _, n, d in CAST)}
- 주요 행사: {'; '.join(f"{e['n']}({e['d']}, {e['p']}, {e['s']})" for e in EVENTS)}

## 페이지
- [회사 소개]({BASE}/about.html)
- [음향 장비]({BASE}/equipment.html)
- [조명 · 영상 · 무대]({BASE}/stage.html)
- [행사 갤러리]({BASE}/gallery.html)
- [섭외]({BASE}/casting.html)
- [견적 문의]({BASE}/contact.html)
'''
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8', newline='\n').write(ll)


if __name__ == '__main__':
    build_index(); build_about(); build_equipment(); build_stage(); build_gallery(); build_casting()
    build_notice(); build_notice_admin(); build_contact(); build_404(); build_seo()
