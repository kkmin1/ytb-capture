# YouTube 캡처 도구

Python CLI 및 Chrome 확장 프로그램 2가지 버전 제공

## 설치

```bash
pip install yt-dlp opencv-python
```

## 사용 방법

```bash
python ytb-capture-cli.py
```

실행 후 다음 정보를 입력합니다:
1. **YouTube URL**: 캡처할 영상 주소
2. **캡처 간격(초)**: 몇 초마다 캡처할지 (기본값: 60)
3. **저장 폴더 이름**: 이미지를 저장할 폴더명

## 결과

- `captures/{폴더이름}/` 폴더에 `capture_{초}s.jpg` 형식으로 저장됩니다
- 예: `capture_0s.jpg`, `capture_30s.jpg`, `capture_60s.jpg`

---

## Chrome 확장 프로그램

1. `chrome://extensions` 접속
2. 개발자 모드 켜기 → "압축해제된 확장 프로그램 로드"
3. `extension/` 폴더 선택
4. YouTube 영상 페이지에서 확장 프로그램 실행
5. 간격/속도/폴더명 입력 후 시작

**참고**: 재생 속도는 유튜브 공식 제한(최대 3배속)까지 지원됩니다.

---

## 웹 서버 버전

```bash
pip install flask yt-dlp opencv-python
python web/server.py
```

브라우저에서 `http://localhost:5000` 접속 → URL/간격/압축파일명 입력 후 다운로드