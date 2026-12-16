# 상상고리 랜딩 페이지 설명서 — sangsanggori.com

명함 QR로 들어오는 상상고리(!Cbooks) 회사 소개 페이지. 이 한 장만 읽으면 처음 보는 사람도 혼자 고치고 올릴 수 있게 쓴다.
고친 뒤에는 [점검표](점검표.md)대로 확인한다.

## 한눈에

- **무엇**: 빌드 도구 없는 정적 사이트(HTML·CSS·JS 파일 그대로). 설치할 것 없음.
- **어디에 있나**: 이 폴더 = GitHub 저장소 `OoahanJS/sangsanggori-landingpage` (공개, `main` 브랜치).
- **어떻게 보이나**: GitHub Pages가 `main`을 그대로 띄운다. `main`에 올리면 1분쯤 뒤 https://sangsanggori.com 에 반영.
- **도메인·메일**: 워드프레스닷컴의 도메인 설정(DNS)에서 GitHub로 연결. 사이트를 워드프레스에서 만들지 않는다.

## 파일

| 파일 | 내용 |
|---|---|
| `index.html` | 첫 페이지 (기관·업체용). 순서: 펴내고 잇다 → 「나의 이름은」 → 하는 일 → 숫자·함께한 곳 → 해온 일 → 대표 → 연락처 |
| `producers.html` | 생산자 집짓기 페이지 (집 + 이야기방, 함께 짓는 방식, 약속). "홈페이지" 대신 "집"과 "이야기방"으로 부른다 |
| `privacy/index.html` | 개인정보처리방침 (`/privacy/`). **상상고리 업로더**의 구글 OAuth 검증용. 한국어 + 영문. **주소를 바꾸거나 지우면 구글 앱 설정도 같이 고쳐야 한다.** 본문을 고치면 한국어·영문을 같이 고치고 시행일도 바꾼다 |
| `terms/index.html` | 상상고리 업로더 이용약관 (`/terms/`). 한국어 + 영문 |
| `uploader/index.html` | 상상고리 업로더 소개 (`/uploader/`). 구글 앱 설정의 「애플리케이션 홈페이지」로 쓸 수 있다. 한국어 + 영문 |
| `privacy/internal.html` | 예전 처리방침. 회사 채널에만 쓰는 내부 도구(숏폼공장)용. 그 도구는 권한을 더 많이 쓰고 열쇠 보관 방식도 달라서 따로 둔다. 검색에는 안 나오게 해 둠 |
| `style.css` | 모든 페이지 공통 스타일. 색·글꼴은 맨 위 `:root`에 있다 |
| `app.js` | 왼쪽 선이 채워지는 효과, 단락이 떠오르는 효과 |
| `player.js` | 영상을 페이지 안 팝업에서 재생 (`data-yt`=유튜브, `data-video`=사이트 안 파일) |
| `assets/` | 로고, QR, 공유 이미지(`og.png`), `video/`(줄인 영상과 표지 사진) |
| `contact.vcf` | "연락처 저장" 버튼이 내려 주는 파일 |
| `CNAME` | `sangsanggori.com` 한 줄. 지우면 도메인이 끊긴다 |
| `robots.txt`, `sitemap.xml`, `favicon.ico` | 검색엔진용. 페이지를 새로 만들면 `sitemap.xml`에 한 줄 추가 |
| `tools/check.py` | 자동 점검 (점검표 참고) |
| `tools/make_qr.py` | QR 만들기: `python tools/make_qr.py "주소" assets/qr-이름.svg` |
| `CLAUDE.md` | AI 작업자에게 주는 기본 규칙 |
| `_config.yml` | 설명서·점검표·`tools/`를 사이트에 내보내지 않게 막는 설정 (GitHub Pages용). 문서·도구 파일을 새로 만들면 여기에도 추가 |

## 내 컴퓨터에서 미리 보기

```
python -m http.server 8123
```

브라우저에서 http://localhost:8123 을 연다. 파일을 고치고 새로고침하면 바로 보인다. (파일을 더블클릭해서 열면 영상 팝업이 제대로 안 될 수 있다.)

## 올리는 법

```
python tools/check.py
git add -A
git commit -m "무엇을 바꿨는지"
git pull --rebase origin main
git push origin main
python tools/check.py --live
```

- `git pull --rebase`를 빼먹지 않는다. GitHub가 가끔 `CNAME`을 스스로 고쳐 커밋해서, 빼먹으면 push가 거절된다.
- **캐시 버전**: `style.css`, `app.js`, `player.js`를 고치면 `index.html`·`producers.html` 안의 `?v=날짜` 를 새 값으로 바꾼다 (예: `?v=20261201`). 안 바꾸면 방문자 휴대폰에 예전 파일이 남는다. `check.py`가 빼먹었는지 잡아 준다.
- 로그인: GitHub CLI(`C:\Program Files\GitHub CLI\gh.exe`)로 로그인돼 있다. push가 401로 거절되면 터미널에서 `gh auth login` → GitHub.com → HTTPS → 브라우저 로그인.
- 리뉴얼 전 페이지는 태그 `v1-landing`에 남아 있다 (`git checkout v1-landing`으로 볼 수 있음).

## 자주 하는 업데이트

**실적 한 줄 추가** — `index.html`의 `<ul class="index">` 안, 최신 것이 위로 오게 넣는다.

```html
<li><span class="yr">2027</span><div><h3>기관 — 한 일</h3><p>한 줄 설명.</p></div></li>
```

유튜브 영상을 붙이려면 `</div>` 뒤에 넣는다 (세로 영상은 `data-shape="short"`).

```html
<a class="go" data-yt="영상ID" data-shape="wide" href="https://youtu.be/영상ID" rel="noopener">▶ 보기</a>
```

**함께한 기관·기업 추가** — `<p class="partners">` 안에 ` · 이름`을 잇는다. 10곳이 넘어가면 숫자 띠의 `10+`도 고친다.

**「나의 이름은」 얼굴 추가** — 원본 영상을 줄여 `assets/video/`에 넣고, `<ul class="faces">`의 `<li>` 하나를 복사해 이름·파일명만 바꾼다. (ffmpeg 필요. 영상 한 편 2~3MB가 되게 줄인다.)

```
ffmpeg -i 원본.mp4 -vf "scale=540:960,fps=30" -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p -c:a aac -b:a 80k -movflags +faststart assets/video/myname-이름-01.mp4
ffmpeg -ss 1.5 -i 원본.mp4 -frames:v 1 -vf "scale=540:960" -q:v 4 assets/video/myname-이름-01.jpg
```

**공유 이미지(`assets/og.png`)** — 첫 화면이 크게 바뀌면 1200×630으로 다시 캡처한다.

**QR 새로 만들기** — `python tools/make_qr.py "https://주소" assets/qr-이름.svg` 후 휴대폰으로 찍어 열리는지 꼭 확인.

## 도메인·메일 (워드프레스닷컴)

워드프레스닷컴 → 도메인 → `sangsanggori.com` 에서 본다. 요금제를 사거나 네임서버를 옮기지 않는다.

| 기록 | 값 | 하는 일 |
|---|---|---|
| A (@) | 185.199.108.153 / 109 / 110 / 111 | GitHub Pages로 연결 |
| AAAA (@) | 2606:50c0:8000::153 ~ 8003::153 | 같은 연결 (IPv6) |
| CNAME (www) | ooahanjs.github.io | www.sangsanggori.com도 연결 |
| MX | 워드프레스 메일 전달 | `contact@sangsanggori.com` 받기 |

- `contact@sangsanggori.com`은 메일함이 아니라 **전달 주소**다. 받은 메일은 지숙의 개인 메일로 넘어간다 (도메인 → 이메일 → 전달). 처음 받는 메일은 스팸함에 갈 수 있다.
- 답장은 개인 메일에서 나간다. 개인 메일 주소는 페이지에 쓰지 않는다.

## 문제가 생기면

| 증상 | 볼 곳 |
|---|---|
| 고쳤는데 사이트가 그대로 | 1~2분 기다림 → 저장소 Actions 탭의 pages 빌드 → 휴대폰이면 `?v=` 올렸는지 |
| 사이트가 아예 안 열림 / 인증서 경고 | 저장소 Settings → Pages: Custom domain이 `sangsanggori.com`, Enforce HTTPS 켜짐인지. `CNAME` 파일이 있는지. 워드프레스 DNS의 A 기록 |
| push 거절 (rejected) | `git pull --rebase origin main` 후 다시 push |
| push 거절 (401) | `gh auth login` |
| 영상이 팝업 대신 새 창으로 열림 | `player.js`가 안 불러와짐 → `?v=` 와 파일 경로 |
| 메일이 안 옴 | 스팸함 → 워드프레스 도메인 → 이메일 전달 설정 |

## 지킬 것 (지숙 결정)

- 주소는 **"대전광역시 서구"까지만**. 도로명·호수는 쓰지 않는다.
- 연락 메일은 `contact@sangsanggori.com`. 개인 메일 주소는 페이지에 쓰지 않는다.
- 바탈스톤은 작게만 (제호, 소설 실적, WEB 줄). 채널처럼 크게 내세우지 않는다.
- 로컬헌터는 "제작 · 운영 참여" 실적으로만 (2026년 6월부터 운영 중). 채널 영상을 끌어다 붙이지 않는다.
- 업체 사이트 링크와 새 기관·업체 이름은 **지숙이 확인한 뒤** 넣는다. 영상 속 사람도 동의를 받은 뒤에 올린다.
- 막사발 문법은 핵심 문장만. 내레이션 규칙이나 세부 항목 이름 같은 방법은 공개하지 않는다.
- 아직 공개하지 않은 사업은 지숙이 말하기 전에는 넣지 않는다.
- 가격, 폼 주소, 프롬프트, 문서 ID는 넣지 않는다.
- 디자인: 종이색·먹색에 빨강 하나, 쪽빛은 "잇다"에만. 진한 띠는 숫자 띠 하나. 3D 모형은 쓰지 않는다 (로고는 실제 그림 그대로).
- 푸터 문구 `JsisOn OÜ (Estonia, 2025)` / `한국 독점 라이선스 운영: 상상고리`는 그대로 둔다.

## 상상고리 업로더: 페이지에 약속한 것

구글 심사관이 보는 글이라, 업로더를 만들 때 아래를 **꼭 그대로** 지킨다. 다르게 만들면 페이지부터 고친다.

- 앱 이름은 어디서나 `상상고리 업로더`
- 권한은 `youtube.upload` 하나. 이 권한으로는 채널 이름·목록 읽기, 재생목록, 자막, 설명 고치기를 할 수 없다. 채널 이름은 생산자에게 받아 적는다
- 토큰은 암호화해 보관
- 연결을 끊거나 요청하면 즉시, 늦어도 7일 안에 토큰과 관련 정보를 삭제
- 생산자 본인이 구글 화면에서 직접 허락. 비밀번호를 받지 않는다

## 변경 기록

공장(이 사이트)을 바꾸면 여기 맨 아래에 날짜와 한 줄을 남긴다.

- 11/23 첫 버전, GitHub Pages + sangsanggori.com 연결
- 11/24 연락 메일을 contact@sangsanggori.com으로 (워드프레스 메일 전달)
- 11/24 「나의 이름은」 세 분 영상을 사이트 안 파일로, 페이지 안 플레이어
- 11/24 리뉴얼 적용: 살아 있는 로고, 생산자 집짓기 페이지 분리 (예전 판은 태그 `v1-landing`)
- 11/24 로컬헌터: 2026년 6월부터 운영 중 표기
- 12/1 설명서 정리, 점검표·자동 점검(`tools/check.py`)·CLAUDE.md 추가
- 12/1 자동 점검: CDN 캐시·줄바꿈 때문에 생기던 헛경보 고침
- 12/10 개인정보처리방침 `/privacy/` 추가 (숏폼공장 구글 앱용), 첫 페이지·생산자 페이지 아래 링크
- 12/10 자동 점검: 반영을 먼저 기다린 뒤 주소들을 확인하도록 순서 바꿈
- 12/16 **사업자등록번호 바로잡음**: 327 → 427-52-00878 (사업자등록증 기준)
- 12/16 상상고리 업로더 구글 검증 준비: `/privacy/` 새로 씀, `/terms/`, `/uploader/` 추가(한국어+영문), 첫 페이지·생산자 페이지 아래에 링크. 새 시안보다 먼저 올림
