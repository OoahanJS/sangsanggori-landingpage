"""상상고리 랜딩 페이지 자동 점검.

    python tools/check.py          # 올리기 전: 파일·링크·버전·지킬 것
    python tools/check.py --live   # 올린 뒤: 실제 사이트가 열리고 최신인지

통과하면 마지막 줄이 "점검 통과", 하나라도 걸리면 "점검 실패"와 이유가 나온다.
"""
import pathlib, re, subprocess, sys, time, urllib.request, urllib.error

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html", "producers.html", "privacy/index.html", "terms/index.html", "uploader/index.html"]
INNER = ["privacy/internal.html"]  # 사이트맵에는 안 넣는 안내
SITE = "https://sangsanggori.com"
fails, warns = [], []


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def ok(msg):
    print("  OK  ", msg)


def fail(msg):
    fails.append(msg)
    print("  실패", msg)


def warn(msg):
    warns.append(msg)
    print("  주의", msg)


def local_refs(text):
    refs = re.findall(r'(?:href|src|srcset|data-src|data-video|poster)="([^"]+)"', text)
    refs += re.findall(r'url\(([^)]+)\)', text)
    out = []
    for r in refs:
        r = r.strip("'\"")
        if re.match(r'^(https?:|mailto:|tel:|data:|#|//)', r) or r in ("./", ""):
            continue
        out.append(r.split("?")[0].split("#")[0])
    return out


def check_files():
    print("1. 페이지가 부르는 파일이 모두 있는가")
    for name in PAGES + INNER + ["style.css"]:
        missing = [r for r in local_refs(read(name)) if not ((ROOT / name).parent / r).exists()]
        if missing:
            fail(f"{name}: 없는 파일 {missing}")
        else:
            ok(f"{name}: 부르는 파일 모두 있음")


def check_versions():
    print("2. CSS·JS 캐시 버전(?v=)이 두 페이지에서 같고, 고친 파일은 버전도 올렸는가")
    seen = {}
    for name in PAGES + INNER:
        for f, v in re.findall(r'(style\.css|app\.js|player\.js|services\.js)\?v=([\w]+)', read(name)):
            seen.setdefault(f, set()).add(v)
    for f, vs in seen.items():
        (ok if len(vs) == 1 else fail)(f"{f} 버전 {sorted(vs)}")
    try:
        changed = subprocess.run(["git", "diff", "HEAD", "--name-only"], cwd=ROOT,
                                 capture_output=True, text=True, encoding="utf-8").stdout.split()
        html_diff = subprocess.run(["git", "diff", "HEAD", "--", *PAGES], cwd=ROOT,
                                   capture_output=True, text=True, encoding="utf-8").stdout
    except FileNotFoundError:
        warn("git이 없어 버전 올림 여부는 건너뜀")
        return
    for f in ("style.css", "app.js", "player.js", "services.js"):
        if f in changed and not re.search(r'^\+.*' + re.escape(f) + r'\?v=', html_diff, re.M):
            fail(f"{f}를 고쳤는데 HTML의 {f}?v= 를 안 올림")


def check_rules():
    print("3. 지킬 것 (개인정보·푸터·연락처·도메인)")
    texts = {n: read(n) for n in PAGES + INNER + ["contact.vcf"]}
    for n, t in texts.items():
        if re.search(r'@gmail\.com', t):
            fail(f"{n}: 개인 지메일 주소가 들어 있음")
        if re.search(r'\d{6}-[1-4]\d{6}', t):
            fail(f"{n}: 주민등록번호 모양의 숫자가 있음")
        if re.search(r'서구\s+\S+(로|길)\s*\d', t):
            fail(f"{n}: 주소가 '서구' 뒤 도로명까지 나옴")
    idx = texts["index.html"]
    for must in ["JsisOn OÜ (Estonia, 2025)", "한국 독점 라이선스 운영: 상상고리",
                 "contact@sangsanggori.com", "427-52-00878"]:
        (ok if must in idx else fail)(f"index.html에 '{must}'")
    (ok if "contact@sangsanggori.com" in texts["contact.vcf"] else fail)("contact.vcf 메일")
    (ok if read("CNAME").strip() == "sangsanggori.com" else fail)("CNAME = sangsanggori.com")
    for n in PAGES:  # 구글 앱 심사 조건: 모든 페이지 아래에 처리방침·약관
        up = "../" if "/" in n else ""
        miss = [p for p in ("privacy/", "terms/", "uploader/") if f'href="{up}{p}"' not in texts[n]]
        (fail if miss else ok)(f"{n} 아래에 개인정보처리방침·이용약관·업로더 링크" + (f" 빠짐 {miss}" if miss else ""))
    flat = re.sub(r"<[^>]+>", "", texts["privacy/index.html"])
    for must in ["Sangsanggori's use and transfer of information received from Google APIs to any other app will adhere to "
                 "the Google API Services User Data Policy, including the Limited Use requirements.", "youtube.upload"]:
        (ok if must in flat else fail)(f"개인정보처리방침에 '{must[:45]}…'")
    for n in ("privacy/index.html", "terms/index.html", "uploader/index.html"):
        (ok if "상상고리 업로더" in texts[n] and 'id="english"' in texts[n] else fail)(f"{n}에 앱 이름 「상상고리 업로더」와 영문")
    sm = read("sitemap.xml")
    for p in PAGES:
        url = SITE + "/" + p.removesuffix("index.html")
        (ok if f"<loc>{url}</loc>" in sm else fail)(f"sitemap.xml에 {url}")
    if (ROOT / "v2").exists() or (ROOT / "hero.js").exists():
        warn("예전 시안 파일(v2/, hero.js)이 남아 있음")


def fetch(url, follow=True):
    req = urllib.request.Request(url, headers={"User-Agent": "landing-check"})
    if not follow:
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *a, **k):
                return None
        opener = urllib.request.build_opener(NoRedirect)
    else:
        opener = urllib.request.build_opener()
    try:
        r = opener.open(req, timeout=20)
        return r.status, r.headers, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, b""


def check_live():
    print("4. 실제 사이트 (올린 뒤)")
    # 먼저 방금 올린 내용이 반영됐는지: 로컬 index.html과 같아질 때까지 최대 3분 기다린다
    norm = lambda b: b.replace(b"\r\n", b"\n").strip()
    local = norm(read("index.html").encode("utf-8"))
    for i in range(12):
        _, _, body = fetch(f"{SITE}/?check={int(time.time())}")
        if norm(body) == local:
            ok("사이트의 index.html이 지금 파일과 같음 (반영 완료)")
            break
        time.sleep(15)
    else:
        fail("3분이 지나도 사이트가 지금 파일과 다름 (올렸는지, GitHub Pages 빌드 확인)")
    for p in ["/", "/producers.html", "/privacy/", "/privacy", "/privacy/internal.html", "/terms/", "/uploader/", "/contact.vcf", "/assets/og.png"]:
        code, _, _ = fetch(SITE + p)
        (ok if code == 200 else fail)(f"{SITE}{p} → {code}")
    for p in ["/README.md", "/CLAUDE.md", "/tools/check.py"]:
        code, _, _ = fetch(f"{SITE}{p}?check={int(time.time())}")  # 주소 뒤 ?check= 는 CDN 캐시 피하기
        (ok if code == 404 else fail)(f"내부 문서가 사이트에 안 보임 {p} → {code}")
    code, h, _ = fetch("http://sangsanggori.com/", follow=False)
    (ok if code in (301, 308) and h.get("Location", "").startswith("https://") else fail)(
        f"http → https 넘김 ({code})")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    check_files(); check_versions(); check_rules()
    if "--live" in sys.argv:
        check_live()
    print()
    if fails:
        print(f"점검 실패 {len(fails)}건:"); [print(" -", f) for f in fails]
        sys.exit(1)
    print("점검 통과" + (f" (주의 {len(warns)}건)" if warns else ""))
