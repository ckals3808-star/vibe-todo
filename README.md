# vibe-todo

터미널에서 쓰는 간단한 할 일 관리 프로그램입니다.
메뉴에서 번호를 골라 할 일을 추가하고, 완료로 표시하고, 지우고, 검색할 수 있습니다.
목록은 [rich](https://github.com/Textualize/rich)로 그린 표로 보여 줍니다.

## 기능

| 번호 | 메뉴 | 하는 일 |
|---|---|---|
| 1 | 목록 보기 | 할 일을 표(번호 / 상태 / 할 일)로 보여 줍니다. 완료한 항목은 초록색으로 표시합니다. |
| 2 | 추가 | 제목을 입력하면 미완료 상태로 추가합니다. 빈 제목은 추가하지 않습니다. |
| 3 | 완료 | 목록에서 번호를 골라 완료로 표시합니다. |
| 4 | 삭제 | 목록에서 번호를 골라 지웁니다. |
| 5 | 종료 | 프로그램을 끝냅니다. |
| 6 | 검색 | 검색어가 제목에 들어간 할 일만 보여 줍니다. 번호는 원래 목록의 번호 그대로입니다. |

- 숫자가 아니거나 없는 번호를 입력하면 안내만 하고 메뉴로 돌아갑니다.
- 할 일은 `main.py`와 같은 폴더의 `todos.json`에 저장되어, 프로그램을 껐다 켜도 남아 있습니다.
  이 파일은 처음 할 일을 추가할 때 자동으로 만들어집니다.

## 설치와 실행

이 프로젝트는 [uv](https://docs.astral.sh/uv/)로 파이썬과 패키지를 관리합니다.
필요한 파이썬 버전(3.15)과 패키지(rich)는 uv가 알아서 준비하므로 따로 설치하지 않아도 됩니다.

### 1. uv 설치

이미 설치되어 있다면 건너뛰세요.

Windows (PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

macOS / Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

설치한 뒤 터미널을 새로 열고 `uv --version`을 입력해서 버전이 나오면 준비가 끝난 것입니다.

### 2. 코드 내려받기

```bash
git clone https://github.com/ckals3808-star/vibe-todo.git
cd vibe-todo
```

### 3. 실행

```bash
uv run main.py
```

처음 실행하면 uv가 가상환경(`.venv`)을 만들고 필요한 패키지를 설치한 다음 프로그램을 시작합니다.
두 번째부터는 바로 시작됩니다.

## 파일 구성

- `main.py`: 프로그램 전체 코드
- `pyproject.toml`, `uv.lock`: 필요한 파이썬 버전과 패키지 목록
- `todos.json`: 할 일 데이터 (자동으로 만들어지며 Git에는 올리지 않습니다)
