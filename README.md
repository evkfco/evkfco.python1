# Random Music Recommender

간단한 로컬용 음악 추천 프로그램입니다. 사용자 정보를 전혀 사용하지 않고, 로컬에 저장된 노래 목록에서 완전히 랜덤으로 추천합니다.

특징
- 표준 라이브러리만 사용하여 작성되어 있어 별도 의존성 없이 실행 가능합니다.
- 처음 실행 시 `songs.csv` 파일을 생성하여 샘플 노래들을 채웁니다.
- 대화형 메뉴에서 추천(1개 또는 여러 개), 목록 보기, 추가, 삭제 기능을 제공합니다.

사용 방법
1. Python으로 실행:

```powershell
py -3 "Project_5(Music).py"
```

2. 간단한 비대화형 예시:

목록 보기:
```powershell
py -3 "Project_5(Music).py" --list
```

랜덤 추천 3곡:
```powershell
py -3 "Project_5(Music).py" --recommend 3
```

Standalone 실행 파일 만들기 (선택)
1. PyInstaller 설치:

```powershell
py -3 -m pip install pyinstaller
```

2. 단일 exe 생성 (PowerShell):

```powershell
py -3 -m PyInstaller --onefile --name MusicRecommender "Project_5(Music).py"
```

생성된 실행 파일은 `dist\MusicRecommender.exe`에 위치합니다. 아이콘이나 추가 옵션은 PyInstaller 매뉴얼을 참고하세요.

주의
- 이 프로그램은 로컬에서만 사용하세요. 인터넷 업로드나 외부 공유 전에 민감한 정보를 포함하지 않는지 확인하세요.

라이선스
- 개인 학습용으로 사용하세요.
