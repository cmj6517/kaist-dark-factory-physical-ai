# 다크 팩토리 & 피지컬 AI 10강 — 불을 끄고 돌아가는 공장의 공학과 경제학 (10강 × 12장 = 120장)

KAIST 창업원 **최명재 교수**의 「다크 팩토리 & 피지컬 AI 10강」을 슬라이드 · 나레이션 · 자막 싱크로 듣는 정적 웹 강의 포털입니다.
강의마다 **10분 남짓 통짜 오디오 한 트랙**(`audio/lec{N}-full.mp3`)이라 **재생 버튼을 한 번 누르면 강의 끝까지 끊김 없이 연속 재생**되며, 12장 슬라이드와 자막·사이드바·진행 막대가 `audio.currentTime` 하나로 자동 동기화됩니다.

- **Vercel 프로덕션:** https://kaist-dark-factory-physical-ai.vercel.app/
- **GitHub Pages(백업):** https://cmj6517.github.io/kaist-dark-factory-physical-ai/
- **저장소:** https://github.com/cmj6517/kaist-dark-factory-physical-ai (public · `main` 푸시 시 자동 배포)
- **목소리:** 최명재 님 본인 목소리 클론 — **`1번 아나운서형`** 참조음성 `tmp/cmj_ref3.wav` + Fish Audio **`s3-pro-free`** (`language="ko"`, 1.0x) + 방송용 EQ·컴프레서 체인. 모든 슬라이드 나레이션이 같은 목소리입니다.
- **템플릿:** 기존 `projects/kaist-ai-literacy-3/`의 구조·디자인을 그대로 재사용·확장 (화이트 바탕 · KAIST 블루 `#004191` · 우측 상단 KAIST 공식 로고 · 강사 표기 `KAIST 창업원 최명재 교수`).

## 강의 구성 (10강 × 12장 = 120장)

| 강의 | 주제 | 길이(통짜 트랙) | 슬라이드 | PDF |
|---|---|---|---|---|
| 제1강 | **다크 팩토리의 개념과 역사** — 자동화→스마트 팩토리→라이트아웃 진화 · 3기둥(자동화·연결·지능) · Fanuc·Xiaomi 창핑·Tesla 기가팩토리 · 성숙도 5단계 | **10분 30.1초** (630.07s) | 12장 | `pdf/lec1.pdf` 5.49MB |
| 제2강 | **피지컬 AI(Physical AI)의 원리** — 디지털 AI vs 피지컬 AI · LLM→VLM→VLA→월드 모델 · 인지-추론-행동 폐루프 · 모라벡의 역설 · 데이터 피라미드 · VLA 모델 지도 · 도입 체크리스트 | **10분 42.5초** (642.47s) | 12장 | `pdf/lec2.pdf` 5.18MB |
| 제3강 | **핵심 하드웨어: 휴머노이드·협동로봇·AMR** — 5대 부품 · 액추에이터·감속기 · 힘·토크·촉각 센서 · 그리퍼 · 엣지 AI 칩 · 협동로봇과 ISO 10218:2025 · AMR/AGV · 휴머노이드 파일럿 · 공정별 배치 | **10분 32.7초** (632.66s) | 12장 | `pdf/lec3.pdf` 5.37MB |
| 제4강 | **센서 융합과 공간 지능** — 센서 지도 · LiDAR vs 3D 비전 · 캘리브레이션·시간 동기화·칼만 필터 · SLAM · 6D 자세·빈 공간 · 실시간 결함 검출 · 과탐/미검 · 예지보전(RUL) · 음향·촉각 · 파이프라인 | **10분 44.0초** (643.95s) | 12장 | `pdf/lec4.pdf` 5.21MB |
| 제5강 | **디지털 트윈과 물리 시뮬레이션** — 모델→섀도→트윈 · 활용 5가지(HMGICS) · NVIDIA Omniverse · Isaac Sim·Isaac Lab·Newton · 시뮬레이터 비교 · 합성 데이터·도메인 랜덤화 · Sim-to-Real 갭 · 가상 공장 5단계 · 투자 판단 | **10분 45.9초** (645.85s) | 12장 | `pdf/lec5.pdf` 5.44MB |
| 제6강 | **로봇 파운데이션 모델과 학습 전략** — 모방학습(ACT·Diffusion Policy)·강화학습·파운데이션 모델 · 텔레오퍼레이션 파이프라인 · Open X-Embodiment·DROID · 모델 지도(RT-2→GR00T N1) · 멀티태스크 전이 · 전략 선택 · 안전한 배포 · 데이터 플라이휠 | **10분 20.4초** (620.41s) | 12장 | `pdf/lec6.pdf` 5.36MB |
| 제7강 | **OT/IT 통합과 엣지-클라우드 아키텍처** — ISA-95 5계층 · OT vs IT · 산업용 프로토콜 · OPC UA·MQTT · 엣지-클라우드 3층 · 초저지연 추론 · AI 에이전트·MES/ERP · 오케스트레이션(ROS 2·VDA 5050) · IEC 62443 보안 · 통합 로드맵 4단계 | **10분 34.2초** (634.18s) | 12장 | `pdf/lec7.pdf` 5.41MB |
| 제8강 | **다크 팩토리 경제학과 투자·ROI 분석** — CAPEX·OPEX · 로봇 셀 1기 비용 계산(가상 예시) · OEE · 불량률의 가치 · BEP 3시나리오 · 민감도 분석 · 숨은 비용 · TCO·NPV·IRR · RaaS · 투자 심사 7문항 | **10분 55.1초** (655.06s) | 12장 | `pdf/lec8.pdf` 5.14MB |
| 제9강 | **글로벌 선도 사례와 국내 제조업 AX 전략** — 미·중·유럽·일본·한국 지형 · Tesla·Figure×BMW·Agility×GXO·Amazon · Xiaomi·BYD·UBTech · Siemens·BMW·EU 규제 · 현대차 HMGICS·삼성·LG·포스코 · 국내 로봇 생태계 · 중소기업 3대 장벽 · AX 4단계 로드맵 · 정부 지원 | **10분 51.0초** (650.98s) | 12장 | `pdf/lec9.pdf` 5.28MB |
| 제10강 | **피지컬 AI 창업·투자 기회와 미래 전망** — 밸류체인 5층 · 기회 3곳(부품·두뇌/SW·버티컬 RaaS) · VC 심사 10문항 · LP 시선 · 유닛 이코노미 · 안전·규제(ISO 10218:2025·EU 기계규정 2027·AI Act) · 인력 재교육 · 2030 시나리오 · 10강 총정리 | **10분 52.7초** (652.73s) | 12장 | `pdf/lec10.pdf` 5.62MB |
| 합계 | | **106분 48.4초** (6,408.4s) | **120장** | 10종 (각 12쪽) |

강의별 길이는 슬라이드 사이 0.35초 무음을 포함한 통짜 트랙(`audio/lec{N}-full.mp3`, 모노 44.1kHz 64kbps MP3, 약 4.7~5.0MB)의 실측 길이입니다(나레이션 순수 합계는 626.2 / 638.6 / 628.8 / 640.1 / 642.0 / 616.5 / 630.3 / 651.2 / 647.1 / 648.9s). 라우드니스는 약 −17.1 LUFS, True Peak −1.4~−1.6 dBFS입니다.

> 슬라이드별 원본 MP3 120개(`audio/lec{N}/s01..12.mp3`)는 재생성용으로 작업 폴더에 보관하지만, 저장소·배포 용량을 줄이기 위해 **git에는 통짜 트랙만 포함**합니다(`.gitignore`의 `audio/lec*/`).

## 기능

- **강의 뷰어:** 16:9 슬라이드 PNG(1280×720) + 슬라이드별 나레이션 + 실시간 한국어 자막(문장 단위 큐)
- **10분 통짜 연속 재생:** 강의 뷰어에 들어가면 `<audio id="narration-audio">`에 해당 강의의 `audio/lec{N}-full.mp3` 한 개만 로드. 재생 한 번으로 0:00 → 10분 5x초까지 `audio.src` 교체 없이 끊김 없이 재생되고, `timeupdate`의 `currentTime` 하나로 슬라이드 이미지 · 자막 · 사이드바 활성/완료 ✓ · 지금/다음 · 시간 표시가 실시간 동기화됨
- **재생 제어:** 재생/일시정지, 이전·다음 슬라이드(해당 `startSec`으로 즉시 점프), ↺ 처음부터, 배속 1.0x / 1.25x / 1.5x, **강의 전체 길이 진행 막대(드래그 즉시 점프 + 12장 경계 눈금 11개)**, 자막 표시/숨기기, 전체 화면(버튼 · `F`), 키보드(←/→, Space, `F`, `Esc`), `navigator.mediaSession`(잠금 화면 · 이어폰 제어)
- **슬라이드 바로가기 칩(1~12):** 뷰어 하단에 12개 번호 칩 — 현재 장 표시 · 들은 장 초록색 · 클릭 즉시 해당 장으로 점프
- **강의 내 검색:** 사이드바 검색창에 단어를 입력하면 12장의 제목·나레이션 문장에서 필터링, `Enter`로 첫 일치 장으로 바로 이동
- **전체 검색(홈):** 120장 슬라이드의 강의 제목·슬라이드 제목·나레이션을 한 번에 검색해 해당 강·장으로 바로 이동
- **전체 화면 강의 모드:** 컨트롤 바 오른쪽 `전체 화면` 버튼 또는 슬라이드 오른쪽 위 아이콘으로 진입. Fullscreen API가 없거나 거부되는 환경(iOS Safari 등)은 CSS 고정 뷰포트 폴백(`body.is-fs-fallback`)으로 동일하게 동작하며, `Esc`·종료 버튼·브라우저 종료 모두 상태가 동기화됨
- **강의 목록:** 10강 카드 · 강의 진도(`localStorage`, `kdfp_progress_v1`) · 이어서 듣기
- **강의 종료:** 마지막 장이 끝나면 완강 배너와 다음 강 링크
- **자료(PDF):** 강의별 슬라이드 PDF 10종(`pdf/lec{1..10}.pdf`, 각 12쪽 · 1280×720 · 벡터 텍스트) — `#/pdf` 자료실 · 홈 자료 섹션 · 뷰어 상단에서 내려받기
- **반응형:** 데스크톱 1440×900 / 모바일 375×812 (가로 넘침 0)
- **URL 해시 라우팅:** `#/lec1/3` ~ `#/lec10/12` 장 직접 링크 · `#/pdf` 자료실

## 폴더 구조

```
projects/kaist-dark-factory-physical-ai/
├── index.html               # 셸(상단바 · #app · <audio id="narration-audio">)
├── assets/
│   ├── styles.css / app.js  # 홈 · 강의 뷰어 · 오디오/자막 싱크 · 진도 · 검색 · 바로가기 칩 · PDF 자료실
│   ├── kaist-logo.png       # KAIST 엠블럼
│   └── fonts/PretendardVariable.woff2
├── data/course.js           # 10강 메타 · 120장 슬라이드 · 자막 큐 · 오디오 길이(자동 생성)
├── slides/lec{1..10}/s{01..12}.png   # 1280×720 슬라이드 PNG 120장
├── audio/lec{1..10}-full.mp3         # 강의별 10분 통짜 연속 재생 트랙 10개 (모노 44.1kHz 64kbps)
├── audio/lec{1..10}/s{01..12}.mp3    # 슬라이드별 나레이션 120개 (로컬 보관 · git 제외)
├── audio/durations.json     # 슬라이드별 실제 오디오 길이(초)
├── audio/full_tracks.json   # 통짜 트랙 실측 길이 · 슬라이드 startSec/endSec (build_full_audio.py)
├── pdf/lec{1..10}.pdf       # 강의별 슬라이드 PDF (12쪽 · 벡터 텍스트, build_pdf.py)
├── vercel.json · .nojekyll · .gitignore
└── src/
    ├── scripts_data.py      # 대본 로더 + TTS 발음 치환표(PRON)
    ├── scripts/lec{01..10}.py  # 120장 나레이션 대본
    ├── slide_kit.py         # 슬라이드 공통 컴포넌트(카드·표·흐름·아키텍처·KPI·콜아웃…)
    ├── slides/lec{01..10}.py   # 120장 슬라이드 정의(COVER + SLIDES)
    ├── slides.css           # 슬라이드 디자인 시스템
    ├── build_slides.py      # 슬라이드 HTML 생성 + Playwright 1280×720 PNG 렌더
    ├── build_audio_fish.py  # Fish Audio s3-pro-free + tmp/cmj_ref3.wav → MP3 (EQ·loudnorm, 이어서 생성)
    ├── build_full_audio.py  # 슬라이드 MP3 12개 → lec{N}-full.mp3 (0.35s 무음 간격) + startSec/endSec 실측
    ├── build_data.py        # durations + full_tracks → course.js (자막 큐 · startSec/endSec · pdf 경로 포함)
    ├── build_pdf.py         # 슬라이드 HTML 12장 → 강의별 PDF 10종 (벡터 텍스트)
    ├── quick.py             # 강의별 빠른 빌드 + 넘침 검사
    └── check_audio.py       # 길이 이상(잘림) 클립 점검
```

## 빌드 (재생성)

```bash
cd projects/kaist-dark-factory-physical-ai
# 1) 슬라이드 PNG (LD_LIBRARY_PATH 필요)
LD_LIBRARY_PATH=/workspace/.pw-libs/usr/lib/x86_64-linux-gnu python3 src/build_slides.py
# 2) 목소리 TTS (vault secret FISH_AUDIO_API_KEY, 참조음성 tmp/cmj_ref3.wav) — 강의별로 이어서 생성
python3 src/build_audio_fish.py --lec 1 --workers 12
# 3) 통짜 연속 트랙(10개) → 강의 데이터(자막 큐·길이·startSec/endSec) · PDF
python3 src/build_full_audio.py
python3 src/build_data.py
LD_LIBRARY_PATH=/workspace/.pw-libs/usr/lib/x86_64-linux-gnu python3 src/build_pdf.py
# 4) QA (Range 서버 자동 기동 · 데스크톱 1440×900 + 모바일 375×812)
LD_LIBRARY_PATH=/workspace/.pw-libs/usr/lib/x86_64-linux-gnu python3 /workspace/qa/kaist_dark_factory/qa_portal.py
#    라이브 QA: python3 /workspace/qa/kaist_dark_factory/qa_portal.py https://kaist-dark-factory-physical-ai.vercel.app
```

## QA

- `qa/kaist_dark_factory/slides/check_overflow.py` — 120장 슬라이드 HTML의 넘침·푸터 침범·헤더 겹침 자동 검사 (120/120 OK)
- `qa/kaist_dark_factory/slides/contact_lec{1..10}.png` — 강의별 12장 콘택트시트(육안 검수)
- `qa/kaist_dark_factory/qa_portal.py` (Playwright) — 데스크톱 1440×900 / 모바일 375×812에서 홈(10강 카드·로고·PDF·검색) · 1~10강 탭 전환(각 강의 오디오 소스·duration ≈ 실측값·슬라이드 12장·PDF 링크) · 뷰어(재생·칩 점프·사이드 검색·이전/다음·배속·자막·전체 화면 `F`/`Esc`·시크 동기화·딥링크 `#/lec10/12`) · PDF 자료실(10종) · 통짜 MP3 10개 HTTP 200(`audio/mpeg`) · 슬라이드 120장 200 · PDF 10종 200(`application/pdf`, >4MB) · Range 206 · 콘솔/페이지 오류 0 · 4xx/5xx 0 · 가로 넘침 0을 검사합니다.
- 리포트: `qa/kaist_dark_factory/report_{local,vercel,pages}.json`

## 참고

- 슬라이드·본문의 수치 예시(로봇 셀 비용, 회수 기간, 유닛 이코노미 등)와 일부 사례는 설명을 위한 가상 예시입니다.
- Vercel · GitHub는 각 사의 서비스명입니다.
- 2026-12-31 기준으로 제작했습니다.
