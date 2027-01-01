# 게임 에셋 도서관 (game-asset-catalog)

재사용 가능한 게임 에셋 라이브러리의 중앙 카탈로그이자 검색 사이트입니다.
실제 파일은 유형별 저장소에 두고, 여기에 모든 에셋의 출처·라이선스·작가·장르 태그를 기록합니다.

**총 11,152팩입니다.** (catalog.csv 기준, 아래 저장소 표의 팩 수 합계와 같습니다.)

- 카탈로그 사이트: https://sigco3111.github.io/game-asset-catalog/
- 전체 목록: [catalog.csv](catalog.csv)

※ Quaternius 팩: 팩 페이지는 CC0로 표기하지만 Quaternius 사이트의 공통 라이선스(QAL)는 에셋 단독 재배포를 제한합니다. 사용 전 원 사이트(quaternius.com)에서 확인해 주세요.

## 📸 실제 실행 화면

모바일(390px 폭)에서 직접 캡처한 화면입니다.

![메인 화면: 검색창, 저장소 탭, 효과 칩](screenshot-mobile-home.jpg)

메인 화면. 전체 3,277팩을 검색어, 저장소 탭, 효과 칩으로 좁혀 찾습니다.

![에셋 카드: 라이선스 배지, 등록일, 다운로드 용량](screenshot-mobile-card.jpg)

에셋 카드. 분류·라이선스·표기 필요 여부 배지 아래에 추가일, 등록 시각, 다운로드 용량을 보여 줍니다.

![상세 패널: 표기 문구, 파일 경로, 다운로드 용량(바이트)](screenshot-mobile-detail.jpg)

상세 패널. 라이선스 전문, 표기 문구, 파일 경로, 다운로드 용량(바이트)까지 확인할 수 있습니다.

![검색 결과: 던전 + CC0 조건 41개](screenshot-mobile-search.jpg)

검색. '던전'을 한국어로 입력해도 영어 태그(dungeon)를 함께 찾습니다. 검색 조건은 주소에 저장되어 그대로 공유할 수 있습니다.

## 구성

이 저장소는 에셋의 **포털(중앙 카탈로그)** 입니다. catalog.csv, 사이트, 문서로 모든 에셋의 출처·라이선스·작가·장르 태그·저장소 위치를 기록합니다.
실제 파일은 아래 **유형별 저장소**에 들어 있습니다. 각 팩 폴더에는 zip, pack.md, 미리보기, LICENSE-SOURCE.txt, 라이선스 전문, CREDITS.txt가 함께 있습니다.

| 저장소 | 내용 | 팩 수 |
| --- | --- | ---: |
| [assets-2d-pixel](https://github.com/sigco3111/assets-2d-pixel) | 2D 픽셀 스프라이트, 타일셋, 이펙트, 텍스처 | 752 |
| [assets-2d-daily-sprites](https://github.com/sigco3111/assets-2d-daily-sprites) | 일일 스프라이트 (3D 렌더 8방향 픽셀) | 84 |
| [assets-3d-lowpoly](https://github.com/sigco3111/assets-3d-lowpoly) | 3D 로우폴리 모델 (1호, GLB·OBJ) | 516 |
| [assets-3d-lowpoly-2](https://github.com/sigco3111/assets-3d-lowpoly-2) | 3D 로우폴리 모델 (2호) | 316 |
| [assets-3d-lowpoly-3](https://github.com/sigco3111/assets-3d-lowpoly-3) | 3D 로우폴리 모델 (3호) | 347 |
| [assets-3d-lowpoly-4](https://github.com/sigco3111/assets-3d-lowpoly-4) | 3D 로우폴리 모델 (4호) | 1067 |
| [assets-3d-lowpoly-5](https://github.com/sigco3111/assets-3d-lowpoly-5) | 3D 로우폴리 모델 (5호) | 1802 |
| [assets-3d-polyfork](https://github.com/sigco3111/assets-3d-polyfork) | 3D 모델 (Polyfork 자동 수집) | 1654 |
| [assets-3d-publicax](https://github.com/sigco3111/assets-3d-publicax) | 3D 모델 (공공AX 모델링 시리즈, CC BY 4.0) | 1065 |
| [assets-3d-simready](https://github.com/sigco3111/assets-3d-simready) | 3D 모델 (NVIDIA SimReady GLB, CC BY 4.0) | 2595 |
| [assets-3d-quaternius](https://github.com/sigco3111/assets-3d-quaternius) | 3D 로우폴리 (Quaternius CC0 전용) | 1 |
| [assets-ui-icons](https://github.com/sigco3111/assets-ui-icons) | UI 키트, 아이콘 | 271 |
| [assets-audio](https://github.com/sigco3111/assets-audio) | 효과음, 배경음악 (OGG) | 607 |
| [assets-2d-portraits](https://github.com/sigco3111/assets-2d-portraits) | 2D 초상화 | 4 |
| [assets-code](https://github.com/sigco3111/assets-code) | 재사용 코드 모듈 (TypeScript·JavaScript) | 71 |
| **합계** | | **11,065** |

## 사이트 사용 방법

- **검색**: 이름·태그·제작자·메모·효과 종류를 한국어·영어로 찾습니다. 여러 단어는 모두 포함(AND)한 결과만 보여 줍니다.
- **필터**: 저장소 탭(전체·2D·텍스처·3D·UI·아이콘·오디오·초상화·코드), 분류, 라이선스 계열, 제작자, 효과 칩 14종, '표기 필요 없는 것만', 'AI 생성 제외'.
- **정렬**: 최근 추가(기본), 이름, 종류.
- **카드**: 다운로드(분할 업로드는 조각 목록), 출처 링크, '크레딧 복사'(귀속 표기 한 줄), '링크 복사'(그 에셋을 바로 여는 주소), '상세'(메모·파일 경로·표기 문구·용량·오디오 샘플).
- **초상화 탭**: 팩 안의 인물을 한국어명·한자명으로 검색하고, 한국어명 미확정 인물은 '미정'으로 모아볼 수 있습니다. 인물별 원본 개별 다운로드를 제공합니다.
- **주소 공유**: 검색 조건이 URL 파라미터에 저장되어 새로고침·공유 후에도 같은 화면이 열립니다.

### catalog.csv 열

| 열 | 내용 |
| --- | --- |
| name | 팩 이름 |
| repo | 팩이 올라간 유형별 저장소 |
| file | 저장소 안의 zip 파일 이름 |
| type | 에셋 종류 (예: 2D 타일셋, 3D 모델, 효과음) |
| tags | 장르·특징 태그 (쉼표로 구분, 검색용) |
| author | 제작자 |
| source_url | 원본 배포 페이지 |
| license | 라이선스 (원본 페이지에서 확인한 표기) |
| attribution | 귀속 표기 문구 |
| added | 카탈로그에 추가한 날짜 |
| notes | 메모 (형식, 원본 License.txt 포함 여부, 주의 문구 등) |
| preview | 미리보기 이미지 주소 |
| sample | 샘플 음원 주소 (오디오 팩) |
| split | 분할 zip 파일 목록 |

사이트 기능, 위키·llms.txt, 자동 갱신과 용량 관리 설명은 [docs/README-DETAILS.md](docs/README-DETAILS.md)에 있습니다.

## 구현된 시스템 상세

### 1. 카탈로그 데이터 파이프라인

- 원본은 `catalog.csv`(14열, 3,277행) 하나입니다. 사이트, 위키, llms.txt, 용량 색인이 모두 여기에서 파생됩니다.
- `tools/build_index.py`가 catalog.csv를 읽어 에이전트용 `assets-index.json`(전체 필드)과 사이트용 `assets-index.min.json`(공백 제거, 약 4.0MB)을 만듭니다. 색인이 1.5MB를 넘을 때만 min 파일을 씁니다.
- 색인을 만들 때 한국어 분류명을 영문 카테고리 코드 20종으로 변환하고, 이름·메모의 키워드로 효과 종류 15종을 태깅하며, notes의 'AI 생성' 표기를 읽어 `ai_generated`를 채웁니다.
- 등록 시각(`added_at`)은 catalog.csv의 git 커밋 이력(`git log -p`)을 뒤져 각 행이 처음 추가된 커밋 시각에서 복원합니다. 그래서 워크플로는 `fetch-depth: 0`으로 전체 이력을 받습니다.
- 안전 장치: 데이터 행이 100개 미만이면 색인을 만들지 않고 실패합니다(빈 색인 커밋 방지). 생성은 결정론적이며 네트워크를 쓰지 않습니다.

### 2. 검색·필터·정렬

- 검색어는 소문자화 후 공백으로 나누어 모든 단어가 포함된 에셋만 남깁니다(AND). 입력은 200ms 디바운스 후 반영됩니다.
- 한국어 낱말 54개를 영어 태그로 연결하는 동의어 사전(`SYN`)이 있어 '던전'이 'dungeon', '폭발'이 'explosion/blast'를 함께 찾습니다. 효과 칩의 한국어 이름(타격·충격 등)도 검색 문자열에 포함됩니다.
- 라이선스는 원문 표기를 계열(`cc0`, `cc-by`, `mit`, `gpl`, `other`)로 묶어 필터합니다. '표기 필요' 여부는 계열과 attribution 열에서 계산합니다(CC0이거나 'optional' 표기면 불필요).
- 정렬은 한국어 규칙 `Intl.Collator('ko', {numeric:true})`를 사용하며, 기본 '최근 추가'는 추가일 역순입니다.
- 결과는 60개씩 표시하고 '더 보기'로 이어서 봅니다. 머리글의 전체·저장소별 개수와 필터 선택지의 건수는 색인에서 그때그때 계산합니다.

### 3. 주소 상태 동기화

- 검색어·탭·분류·라이선스·효과·정렬·제작자·토글이 모두 URL 파라미터(`?q=…&repo=…&lic=…`)에 기록됩니다. 기본값은 주소에서 빼서 짧게 유지합니다.
- 초기 버전의 해시 형식 주소(`#{"q":…}`)도 읽어 새 파라미터 형식으로 해석합니다.

### 4. 에셋 카드

- 배지: 분류, 라이선스(전체 문구와 `license_note`는 툴팁·상세에서 확인), '표기 필요/불필요', 'AI 생성', '분할 파일'. 태그는 5개까지 표시합니다.
- 미리보기는 지연 로딩(`loading="lazy"`)하고 클릭하면 대화상자로 확대합니다. 이미지가 깨지면 자리표시 아이콘으로 바꿉니다. 픽셀 아트는 `image-rendering: pixelated`로 또렷하게 보여 줍니다.
- 오디오 팩은 상세 패널에서 샘플을 바로 재생합니다(`preload="none"`).
- 분할 zip은 조각 목록을 펼쳐 보여 주고, 모두 받아 합치는 방법을 안내합니다.

### 5. 다운로드 용량 표시

- 정적 테이블 `download-sizes.json`(3,929개 파일, 약 327KB)을 카탈로그와 함께 받아 카드에 '용량 1.77 MB'처럼 한 줄로 표시합니다. 받기가 3.5초를 넘기면 표시 없이 넘어가 페이지 열림을 막지 않습니다.
- 분할 팩은 조각 용량을 합산해 '합계'로 표시합니다. 상세 패널에는 바이트 단위 정확 값을 보여 줍니다.
- 틀린 숫자를 보여주지 않기 위한 검증: 다운로드 주소가 이 계정의 GitHub 주소로 시작하는지, 색인 값이 0 이상의 안전 정수인지, 분할 조각 목록이 중복 없이 2개 이상인지 확인하고, 하나라도 어긋나면 숫자 대신 '용량 미확인'을 표시합니다.
- 현재 3,277팩 중 3,261팩의 용량이 확인되고 16팩은 미확인입니다(조각 목록이 1개만 등록된 분할 팩 등).
- 수집기는 `tools/build_download_sizes.py`: zip을 내려받지 않고 GitHub 메타데이터만 읽습니다. raw 파일은 git trees API(`recursive=1`, 잘린 응답이면 서브트리를 내려가며 보완), 릴리스 파일은 releases API(페이지네이션, 자산이 30개 이상이면 릴리스별 assets API로 재조회)에서 크기를 읽습니다.
- `.gitattributes`가 있는 저장소에서 1KB 이하 파일은 LFS 포인터일 수 있어 크기를 기록하지 않습니다. draft 릴리스와 미완료(`uploaded`가 아닌) 자산도 제외합니다.
- Actions 토큰이 다른 저장소를 읽지 못할 때(403·404)는 익명 요청으로 한 번 더 시도합니다. 3개 저장소를 동시에 처리하고, 결과는 임시 파일에 쓴 뒤 한 번에 교체하며, 아무것도 못 찾으면 기존 파일을 유지한 채 실패로 끝냅니다.

### 6. 크레딧·링크 복사

- '크레딧 복사'는 `"이름" by 제작자`, 출처, 라이선스를 한 줄로 만들어 클립보드에 넣습니다. 표기가 필수가 아니면 '(표기 선택)'을 덧붙입니다.
- '링크 복사'는 그 에셋을 바로 찾는 검색 주소를 만듭니다. 같은 이름이 둘 이상이면 저장소 조건을 덧붙여 하나만 가리키게 합니다.
- `navigator.clipboard`를 우선 쓰고, 안 되면 textarea 선택 후 `execCommand('copy')`로 대체합니다. 완료는 토스트와 버튼 문구 변경으로 알립니다.

### 7. 초상화 인물 검색

- 초상화 탭을 열 때만 `assets-2d-portraits` 저장소의 `people-index.json`을 추가로 불러옵니다.
- 한국어명·한자명 부분 일치로 찾고, 한국어명이 확정되지 않은 인물은 이름을 추측하지 않고 '미정'으로 표시해 '미정' 검색으로 모아볼 수 있습니다.
- 인물별 썸네일을 60명씩 보여 주고 원본 이미지 개별 다운로드를 제공합니다.

### 8. 색인 폴백과 오류 처리

- 사이트는 `assets-index.min.json`을 먼저 읽고, 실패하면 `catalog.csv`를 브라우저에서 직접 파싱해 표시합니다(자체 CSV 파서: 따옴표·이스케이프·BOM 처리). 이 경우 분류·효과 필터가 일부만 동작한다는 경고 상자를 띄웁니다.
- 둘 다 실패하면 오류 안내와 '다시 시도' 버튼을 보여 줍니다.

### 9. 색인 자동 갱신 (GitHub Actions)

- `catalog.csv` 또는 `tools/build_*.py`가 main에 올라가면 `.github/workflows/rebuild-index.yml`이 색인, `docs/index-report.md`, 위키(`docs/wiki/`), `llms.txt`, `download-sizes.json`을 다시 만들고, 달라진 파일이 있을 때만 커밋합니다. 6시간마다 한 번씩도 돌아 놓친 갱신을 맞추고, Actions 탭에서 수동 실행도 가능합니다.
- catalog.csv가 삭제·이름 변경 중인 순간에는 빌드 없이 성공으로 끝냅니다. 용량 갱신이 실패해도(`continue-on-error`) 마지막 용량 색인을 유지합니다.
- GITHUB_TOKEN으로 한 push는 다른 워크플로를 다시 부르지 않으므로 자기 자신을 재실행하지 않습니다. push는 rebase 후 최대 3회 재시도합니다.
- 주의: Actions의 커밋은 Pages 재배포를 바로 트리거하지 않는 경우가 있어, 사이트 반영이 늦으면 수동 실행이나 빈 커밋이 필요할 수 있습니다.

### 10. 저장소 용량 점검

- `.github/workflows/capacity-check.yml`이 매주 월요일(한국 09:00) `tools/check_sizes.py`를 돌려 에셋 저장소들의 용량을 GitHub API로 읽어 `docs/capacity-report.md`를 갱신합니다.
- 판정: 700MB 미만 양호, 700MB 이상 주의, 850MB 이상 분리 준비, 900MB 이상 추가 중단. API 실패 저장소는 '확인 실패'로 적고 작업은 성공으로 끝냅니다.

### 11. 접근성·모바일

- 외부 라이브러리·CDN·추적기 없는 바닐라 JS 단일 페이지입니다. 키보드로 모든 기능을 쓸 수 있고, 스크린리더용 라벨과 상태 안내(`aria-live`)를 갖췄으며, 360px 폭까지 한 열로 맞춥니다.
## 기술 상세

- **프론트엔드**: HTML·CSS·바닐라 JavaScript, 프레임워크·빌드 단계·외부 CDN 없음. `index.html`(89줄), `style.css`(104줄), `app.js`(366줄) 3개 파일이 전부입니다.
- **데이터**: `catalog.csv`(1.7MB)가 원본, 파생물은 `assets-index.json` / `assets-index.min.json`(4.0MB) / `download-sizes.json`(327KB) / `docs/wiki/` / `llms.txt`.
- **빌드 스크립트**: Python 3 표준 라이브러리만 사용(`tools/build_index.py`, `build_wiki.py`, `build_download_sizes.py`, `check_sizes.py`). 별도 설치가 없어 Actions에서 바로 돕니다.
- **배포**: GitHub Pages가 main 브랜치를 그대로 서빙합니다. 스크립트·스타일은 쿼리 버전(`style.css?v=2`, `app.js?v=download-size-2`)을 올려 Pages의 캐시를 무효화합니다.
- **에이전트 접점**: `llms.txt`가 색인 주소·검색 방법·라이선스 규칙을 안내하고, `assets-index.json`을 읽으면 에이전트도 같은 목록을 검색할 수 있습니다.

## 검증 상태

### 코드·실행으로 확인된 것

- catalog.csv 데이터 행 3,277 = 저장소 표 팩 수 합계 3,277 (직접 합산).
- 사이트 머리글 숫자(전체 3,277 · 2D 744 · 3D 516 · UI 268 · 오디오 600 · 초상화 3 · 코드 61)가 색인 집계와 일치함을 라이브 사이트에서 확인.
- 용량 표시: 카드 '용량 1.77 MB'와 상세 '1,770,466바이트'를 라이브에서 확인. 색인 값 2건을 실제 HTTP `Content-Length`와 대조해 일치 확인(1,770,466 / 11,824,471바이트).
- 용량 집계: 3,277팩 중 3,261팩 확인, 16팩 미확인, 색인 파일 3,929개(스크립트 출력과 같은 방식으로 로컬 재계산).
- 검색 동작: '던전' + CC0 조건 41개 결과를 라이브에서 확인.
- 위 스크린샷 4장은 라이브 사이트를 모바일 뷰포트로 직접 캡처한 것입니다.

### 확인되지 않은 것·알려진 문제

- 'Voxel Dungeon Kit (Free Core)' 팩의 zip이 2바이트 자리표시자로 올라가 있어 다운로드가 되지 않습니다(원본은 itch.io, CC0). 재업로드가 필요하며, 용량 표시에는 '2 B'로 잘못 읽힙니다.
- 용량 미확인 16팩은 분할 조각 목록이 불완전하거나 메타데이터를 못 찾은 경우입니다.
- 오디오 샘플은 샘플 주소의 응답만 확인했고 실제 재생은 팩마다 검증하지 않았습니다.
- 저장소 탭의 '3D'는 1호 저장소(assets-3d-lowpoly) 기준이라 2~4호·Polyfork·Quaternius 팩은 전체 탭이나 검색으로 찾습니다.
## 라이선스

### 허용 (기본 수집 대상)

| 라이선스 | 설명 |
| --- | --- |
| CC0 | 저작권을 포기한 공개 자료. 귀속 표기 없이 쓸 수 있지만 카탈로그에는 출처를 기록합니다. |
| CC-BY | 귀속 표기(작가·출처·라이선스)가 필요합니다. catalog.csv attribution 열에 표기 문구를 적습니다. |
| MIT | 저작권·허가 고지를 유지하면 사용할 수 있습니다. 라이선스 전문 파일을 팩에 함께 둡니다. |
| GPL 2.0 / 3.0 | 원본 GPL 라이선스를 그대로 유지합니다. 재배포할 때는 GPL 조건(라이선스 고지, 소스 공개 등)을 따릅니다. |
| OGA-BY | OpenGameArt의 CC-BY 계열 표기 조건으로, 출처와 작가 표기가 필요합니다. |
| Apache-2.0 | 저작권·라이선스 고지와 변경 표기를 유지하면 사용할 수 있습니다. LICENSE·NOTICE 전문을 팩에 함께 둡니다. (2026-11-20 추가) |
| OFL 1.1 | SIL 폰트 라이선스. 폰트 단독 판매는 금지, 수정 폰트는 같은 라이선스로 배포해야 합니다. OFL 전문을 팩에 함께 둡니다. (2026-11-20 추가) |
| ISC | 저작권·허가 고지를 유지하면 사용할 수 있습니다. Lucide 등 아이콘용. 라이선스 전문 파일을 팩에 함께 둡니다. (2026-12-03 추가) |

### 수록하되 사용 주의

소유자 지시(2026-11-20, "라이선스가 없어도 수집해. 사용할 수 없다고 명시하지 않으면 모두 수집해")로 아래 팩도 수록합니다. 위험을 감수하고 수록하는 것이므로 사용 전에 확인하세요.

| 라이선스 | 설명 |
| --- | --- |
| NC | 비영리 한정. 상업적 사용 불가. |
| ND | 변경 금지. 수정·파생물 제작 불가. |
| 불명확 | 출처 페이지에 라이선스 표기가 없거나 모호함. 사용 전 원작자 확인 필요. 불명확 팩은 허용 라이선스로 적지 않습니다. |

NC·ND·불명확 팩은 catalog.csv 라이선스 열에 있는 그대로 표기하고, notes 열에 주의 문구를 적습니다. 2026-11-20 기준 '알 수 없음' 팩 9건이 수록돼 있습니다 (everyday-game 3, 게임 10종 수집 6; catalog.csv 라이선스 열).

### 수록하지 않음

| 대상 | 이유 |
| --- | --- |
| CC-BY-SA 단독 | 허용 목록에 없음 |
| 구매 에셋 (Unity Asset Store, Epic/Fab 등) | 재배포가 금지되는 경우가 많음 |
| 로그인·결제 후 얻는 자료 | 공개 재배포 대상이 아님 |
| 약관이 재배포를 명시적으로 금지한 자료 | 재배포 불가 |

> NC·ND·불명확 라이선스 팩이 포함될 수 있습니다. 라이선스 열을 확인하고, 불명확 팩은 사용 전에 원작자 허락을 확인하세요. 권리자가 삭제를 요청하면 즉시 내립니다. 삭제 요청은 이 저장소의 Issues에 등록해 주세요.

### 설명

- CC-BY·MIT·GPL 팩은 귀속·저작권 표기와 조건을 catalog.csv의 attribution·notes 열에 함께 기록합니다.
- 카피레프트 안내: GPL 에셋은 원본 GPL 라이선스를 그대로 유지합니다. 에셋을 가져다 쓰는 사람이 재배포할 때는 GPL 조건(라이선스 고지, 소스 공개 등)을 따라야 합니다.

### 규칙 변경 기록

- 2026-11-08 (A15): GPL·MIT 허용. 이전에는 CC0·CC-BY만 허용.
- 2026-11-17: OGA-BY 허용.
- 2026-11-17: NC·ND·불명확 수집 허용 (희정님 결정).

## 수집 원칙

- 허용 라이선스는 위 허용 표(CC0, CC-BY, MIT, GPL 2.0/3.0, OGA-BY, OFL 1.1, ISC)입니다. 수록 주의 팩과 수록하지 않는 대상은 라이선스 섹션을 따릅니다.
- 팩 폴더에는 zip, pack.md, 미리보기, LICENSE-SOURCE.txt, 라이선스 전문, CREDITS.txt를 둡니다. AI 생성물은 pack.md에 AI 생성 여부와 도구, 출처 조건을 적습니다.
- 용량: 5MB 초과 zip은 해당 저장소의 Releases에 올립니다. 파일은 25MB 이하, 커밋은 40MB 이하로 합니다. 저장소별 용량은 docs/capacity-report.md를 봅니다.

## 출처 검증 상태

Kenney, KayKit, Quaternius 등의 출처 검증 상태와 추가 확장 기록은 [docs/SOURCE-VERIFICATION.md](docs/SOURCE-VERIFICATION.md)에 있습니다.

## 삭제 요청

저작권자가 자료 삭제를 요청하면 [Issues](https://github.com/sigco3111/game-asset-catalog/issues)에 등록해 주세요. 확인 후 즉시 내립니다.

## 수집 이력

라운드별 상세 기록은 [docs/COLLECTION-HISTORY.md](docs/COLLECTION-HISTORY.md)에 있습니다. 최근 3개 라운드:

- 2026-11-20 KOASSET-2 추가 (11팩, 총 2140팩)
- 2026-11-20 KOASSET 추가 (8팩, 총 2129팩)
- 2026-11-20 AUTO-20261120-14 추가 (3팩, 총 2121팩)
- 2026-11-20 EG-20261120 추가 (3팩, 총 2118팩)

## 문서 관리

- 새 라운드의 상세 기록은 docs/COLLECTION-HISTORY.md 맨 위에 추가하고, README는 총 팩 수와 저장소 표의 팩 수만 갱신합니다.
