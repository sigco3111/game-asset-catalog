# tools

## build_index.py

`catalog.csv`에서 기계 판독용 검색 색인과 점검 보고서를 만듭니다. Python 3 표준 라이브러리만 사용하며 결과는 결정적입니다(같은 입력이면 같은 출력).

### 재생성

저장소 루트에서:

```
python3 tools/build_index.py
```

- 입력: `catalog.csv` (CSV 파서 사용, 쉼표가 든 따옴표 필드 처리)
- 출력: `assets-index.json`, `docs/index-report.md`, 그리고 `assets-index.json`이 1.5MB를 넘으면 `assets-index.min.json`(같은 데이터, 공백 없음)
- `generated_from`의 커밋 해시는 `git log -1 -- catalog.csv`로 정함. 직접 지정하려면 `--commit <해시>`.
- 보고서 4장(샘플 링크 점검)은 네트워크를 쓰지 않아 스크립트가 만들지 않습니다. 기존 `docs/index-report.md`의 해당 구간(`link-check` 표식)을 그대로 유지하며, 새 결과를 넣으려면 `--link-check <마크다운 파일>`을 사용하세요.
- `catalog.csv`와 다른 기존 파일은 수정하지 않습니다.

### 자동 재생성 워크플로 (`.github/workflows/rebuild-index.yml`)

- 실행 시점: `catalog.csv`·`tools/build_index.py`·`tools/build_download_sizes.py`·`tools/build_wiki.py` push, 6시간마다 예약 실행(`schedule`), 수동 실행(`workflow_dispatch`). 예약·수동 실행은 push 때 건너뛰었거나 실패한 갱신을 나중에 맞춰 줍니다.
- `catalog.csv`가 없으면(삭제 후 이름 변경하는 짧은 순간 등) `catalog.csv가 없어 이번 실행은 건너뜁니다`를 출력하고 빌드 없이 성공으로 끝납니다.
- 변경이 없으면 `nothing to commit`만 출력하고 커밋하지 않습니다. 변경이 있으면 커밋 후 push하며, push가 경합으로 실패하면 `git pull --rebase` 후 최대 3번 시도합니다.
- `build_index.py`는 `catalog.csv`가 없거나 데이터 행이 100개 미만이면 한국어 오류 메시지를 출력하고 종료 코드 2로 끝납니다(빈 색인 커밋 방지). 이때 출력 파일은 바뀌지 않습니다.

## build_download_sizes.py

```sh
python3 tools/build_download_sizes.py
```

- 읽기: 생성된 에셋 색인, 공개 GitHub 저장소의 Git 트리 및 릴리스 파일 메타데이터. ZIP 본문은 내려받지 않습니다. 필요하면 `GITHUB_TOKEN` 환경 변수로 GitHub API 요청 한도를 늘릴 수 있습니다.
- 출력: 파일 경로별 바이트 수를 담은 `download-sizes.json`. 기존 파일은 수집이 성공한 뒤에만 교체합니다. 색인 워크플로가 이 스크립트도 실행합니다.
- 사이트는 분할 팩의 모든 다운로드 경로와 각 바이트 수가 확인된 경우에만 합계를 표시합니다. 구체적인 파트 목록이 없는 행은 용량 미확인으로 둡니다. 카드는 다운로드 기준으로 1 MB = 1,000,000바이트를 사용하고, 상세 보기는 정확한 바이트 수를 표시합니다.
