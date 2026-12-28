# 파일 미수록 등록 (출처·조건·취득 방법만 기록)

원본 재배포에 제한이 있어 파일은 저장하지 않고, 출처·사용 조건·취득 방법만 등록하는 자료 목록입니다.
사용 가능 자료(재배포 허용 라이선스 팩)와 분리해 관리합니다. 이 목록의 자료는 카탈로그 팩 수에 포함하지 않습니다.

## Mixamo 동작 (Adobe)

- 조건: 게임 등 직접 만든 결과물(End Use)에 포함해 사용하는 범위에서 허용. 단독 파일·애니메이션 라이브러리·에셋 팩·재사용 템플릿으로의 재배포는 금지. 파일 형식 변경이나 압축이 허가를 새로 만들지 않으며 추출을 막지도 않음.
- 근거 참조: https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html , https://www.adobe.com/cc-shared/fragments/legal/terms-existing
- 취득 방법: 각자 본인 Adobe 계정으로 Mixamo에 로그인해 카탈로그에서 검색 후 일반 UI로 다운로드. 계정·인증 정보와 원본 FBX는 공유하지 않습니다.

| 동작 | productId | 카탈로그 검색 | 첫 취득 | 비고 |
| --- | --- | --- | --- | --- |
| Sword And Shield Power Slash | c9cc522d-b96c-11e4-a802-0aaa78deedf9 | "Sword And Shield Slash" (Motion) | 2026-11-18 | Ashen Oath 후보(미사용) |
| Sword And Shield Idle | c9cc6f74-b96c-11e4-a802-0aaa78deedf9 | "Sword And Shield Idle" (Motion) | 2026-11-18 | Ashen Oath v0.1.24 사용 |
| Sword And Shield Walk | c9cc467a-b96c-11e4-a802-0aaa78deedf9 | "Sword And Shield Walk" (Motion) | 2026-11-18 | Ashen Oath v0.1.24 사용 |
| Sword And Shield Run | c9cc4740-b96c-11e4-a802-0aaa78deedf9 | "Sword And Shield Run" (Motion) | 2026-11-18 | Ashen Oath v0.1.24 사용 |
| Standing Melee Attack Horizontal | c9ced411-b96c-11e4-a802-0aaa78deedf9 | "Standing Melee Attack Horizontal" (Motion) | 2026-11-18 | Ashen Oath v0.1.24 사용 |

- 다운로드 설정 기록(재취득 시 참고): skin 없음, 30fps, keyframeReduction none, FBX Binary, overdrive 50, armSpace 50, trim 0-100, mirror 없음.
- 등록 경위: 2026-11-18 Ashen Oath 프로젝트 취득물 등록 인계(i1). 인계 자료의 sha256 기록은 인계 측(game-dev 담당)이 보관.
- 2026-12-09 참고: AItoZ 영상(도트 게임 만들기, 오크 2,000마리)이 기본 콤보와 QWER 스킬용 무료 클립 10종을 썼다고 밝혔으나 클립명은 미공개. 특정 클립이 필요하면 위 취득 방법으로 각자 검색한다.

## RPG Mega Pack (anoisek, itch.io)

- 조건: 무료·상용 게임에 사용 가능, 크레딧 불필요. 단독으로든 다른 에셋 팩 안에서든 에셋 재배포 금지(출처 페이지 License 문구, 2026-12-08 확인). CC0 아님.
- 내용: 아이콘·캐릭터·몬스터·타일셋·UI 약 1500개 (페이지 제목 기준). 페이지 AI 표기: 절차적 코드로 생성, 코드 작성에 AI 보조.
- 출처: https://anoisek.itch.io/rpg-mega-pack
- 취득 방법: itch.io 페이지에서 각자 직접 내려받아 자기 게임에만 포함. 이 저장소에는 파일을 올리지 않음.
- 등록 경위: 2026-12-08 사용자 요청으로 메타데이터만 등록(팩 수에 불포함).

## Nova Football 26 (coco3271, GitHub)

- 조건: 원 저장소에 LICENSE 파일 없음(미라이선스, 저작권 유보). THIRD_PARTY_NOTICES.txt는 제3자 출처 고지일 뿐 에셋 전체의 재사용을 허용하는 문서가 아님. 사용·재배포 권한 미확인 — 게임에 쓰기 전 원 저장소 소유자의 허락 필요. 파일은 이 저장소에 보관하지 않음.
- 출처: https://github.com/coco3271/nova-football-26 (three.js 3D 아케이드 축구 웹게임, 소스 없이 빌드 산출물만 공개), 고지문: https://github.com/coco3271/nova-football-26/blob/main/THIRD_PARTY_NOTICES.txt
- 취득 방법: 권한을 확인한 뒤 원 저장소에서 각자 직접 내려받아 사용. 이 저장소에는 파일을 올리지 않음.

등록 후보 (2026-12-15 원 저장소 파일 목록 기준):

| 항목 | 내용 | 위치 |
| --- | --- | --- |
| 사람형 동작 57종 | 애니메이션 전용 GLB(메시 없음, 사용하려면 리타깃 필요). idle·jog·sprint·walk·kick·slide·jump·turn 등 이동·킥 동작, cheer·fistpump·victory·backflip·despair 등 세리머니, 드리블 계열(anim-video-*) 18종 포함. 출처 표기 없음 | assets/anim/ |
| 선수 3D 모델 | nova-player.glb 기본·b·c·d 4종(텍스처 포함), nova-athlete.glb + Blender 원본 nova-athlete.blend | assets/ |
| 관중 효과음 7종 | crowd-applause·crowd-bed·crowd-boo·crowd-chant·crowd-goal·crowd-ooh + whistle.mp3. 출처 표기 없음 | audio/ |

등록에서 제외한 항목:

- anim-cmu-* 7종: CMU 모캡 변환물. CMU 약관(https://mocap.cs.cmu.edu/)이 변환 형태의 데이터 재배포를 금지해 후보에서도 제외.
- 실존 구단 크레스트 339종(assets/team-badges/): 고지문상 ESPN 로고 캐시 출처, 상표권 문제로 제외.
- 국기 25종: Flagpedia webp. 원천에서 직접 받는 편이 나음.
- world-clubs.json: ESPN 로스터 스냅샷(실존 선수 실명). 에셋이 아닌 데이터.
- 선수 이름·중계 음성(오디오 총 16,720개 중 대부분): Qwen3-TTS 생성(모델은 Apache-2.0)이나 축구 중계 전용이라 범용성 낮음.
- nova-trophy.glb(Tripo3D AI 생성 표기)·nova-turf.webp(사진풍 잔디 텍스처)·nova-fan.glb(관중 모델): 이번 등록 범위(선수 모델·모션·관중 효과음) 밖이라 미등록.
- 전용 앱 아이콘(icons/nova-*), 번들 JS·WASM·CSS(빌드 산출물).

- 등록 경위: 2026-12-15 사용자가 원 저장소 링크를 보내 활용 가능 에셋을 물었고("이 저장소에 활용 가능한 에셋이 있나?"), "픽셀 상점과 별개로 쓸만한 것이 있다면 에셋저장소에 추가하려함"에 따라 선수 모델·비CMU 모션·관중 효과음을 출처 항목으로 등록하는 안을 "Ok"로 승인. 메타데이터만 등록(팩 수에 불포함). Pixel Arms 프로젝트와 무관.

## 장난감 소대 (leo3duy/escuadron-de-juguete, 한글판 sigco3111)

- 조건: 원작 게임 코드에 라이선스 표기 없음(원작 README·LICENCIAS.txt 모두 "코드 라이선스 없음" 명시). 코드·모델·사운드를 재배포할 권한이 확인되지 않아 파일을 올리지 않음. 사용·재배포 전 원작자(leo3duy)의 허락 필요.
- 내용(참고): three.js로 코드 생성한 클레이풍 소품·캐릭터 키트(clay.js·kit.js·props.js), 관절 포즈표 애니메이션(actor.js), WebAudio 즉석 합성 효과음과 행진곡(snd.js), 무대 3종(set*.js). 폰트는 Jua 서브셋(OFL)만 저장소에 있고 게임에 쓰인 글자만 잘려 있어 다른 게임에 그대로 쓰기 어려움.
- 출처: https://github.com/leo3duy/escuadron-de-juguete (한글판 https://github.com/sigco3111/escuadron-de-juguete)
- 취득 방법: 원작자 허락을 확인한 뒤 원 저장소에서 각자 내려받아 사용. 이 저장소에는 파일을 올리지 않음.
- 등록 경위: 2026-12-28 사용자 요청(오늘 등록 저장소 중 활용 가능한 에셋 수집) 때 판정. 팩 수에 불포함.
