# Omnibus — 총망라 바이블

반도체 취업(AMAT PSE 등) 대비용 학습 웹. Claude Docs로 정리한 세 문서를 하나의 웹 노트로 합친 것.

- **AMAT PSE** — 회사·직무 이해, 자소서/이력, 면접 Q&A, 역량진단 문제은행
- **[렛유인] 반도체 장비** — 장비 입문~요소 기술·부품·제작·장비사
- **[렛유인] 반도체 기출** — 소자·공정·테스트/패키징·장비사

## 구조

```
site/             웹 본체 (claude.ai 아티팩트 "총망라"와 같은 파일)
  index.html      UI 전체 (HTML·CSS·JS 한 파일)
  content.json    세 문서를 변환한 본문 데이터
  img/            본문 그림 (webp)
tools/convert/    Claude Docs → content.json 변환 스크립트
tools/build_standalone.py  한 파일짜리 HTML 만들기
dist/             omnibus-standalone.html
```

## 여는 방법

- **한 파일로 열기:** `dist/omnibus-standalone.html`을 내려받아 더블클릭. 본문과 그림이 파일 안에 다 들어 있음
- **로컬 서버:** `cd site && python3 -m http.server 8000` → http://localhost:8000
- **GitHub Pages:** Settings → Pages에서 `main` 브랜치 `/ (root)`를 고르면 링크가 `site/`로 바로 넘어감. 비공개 저장소의 Pages는 GitHub Pro 이상에서만 됨

`site/index.html`만 더블클릭하면 브라우저가 옆의 `content.json` 읽기를 막아서 본문이 안 뜸. 수식은 MathJax(cdnjs)를 불러와서 렌더링하므로 인터넷이 필요함.

## claude.ai 밖에서 안 되는 것

- **AI 출제:** Claude 호출 기능이라 아티팩트 안에서만 됨. 밖에서는 버튼이 숨겨지고 일반 퀴즈·빈칸 채우기·문제은행은 그대로 됨
- **계정 동기화:** 표시·메모·퀴즈 기록·이름 바꾸기는 그 브라우저(localStorage)에만 저장되고 아티팩트 쪽과 따로 놂

## 주요 기능

- Home(주제별 5개 섹션) · Overview(전체 단원 한눈에) · 사이드바(Topics / 문서별 탭)
- 슬라이드 보기 / 문서(스크롤) 보기, 단원·섹션·문서 단위 분리
- 어려움·헷갈림·중요 표시와 메모, 퀴즈·빈칸 채우기, 문제은행 퀴즈 형식
- 목차 이름 바꾸기(더블클릭), 숨기기, 내용 없는 챕터 자동 숨김
- 인터랙티브 모델 7종 (증착 속도, MFP, 리소, Cpk, ALD, e-beam, DRAM)

## 본문 업데이트

1. 각 Claude Docs 문서를 전체 탭 docx로 내보내 `tools/convert/`에 `A_all.docx`, `B_all.docx`, `C_all.docx`로 저장
2. 탭 구조가 바뀌었으면 `split.py`의 탭 목록(id·이름·상위 탭)을 새 구조에 맞게 수정. 각 탭은 Heading 1 제목으로 시작해야 함
3. `cd tools/convert && python3 split.py` (pandoc, lxml, beautifulsoup4, Pillow 필요)
4. `out/content.json`, `out/img/`를 `site/`로 복사

## 참고

- 표시·메모·퀴즈 기록·화면 설정은 브라우저(또는 아티팩트 계정 저장소)에만 저장되고 이 저장소에는 들어가지 않음
- `site/index.html`이 UI의 기준본. 아티팩트에서 고친 UI는 이 파일을 다시 받아 덮어써서 맞춤
