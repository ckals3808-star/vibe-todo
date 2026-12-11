# 할 일 관리 프로그램
# 할 일 하나는 {"제목": "...", "완료": True/False} 모양의 딕셔너리로 기억합니다.
# 목록은 todos.json 파일에 저장되어서, 프로그램을 껐다 켜도 남아 있습니다.

import json  # 파이썬에 기본으로 들어 있는 JSON 도구 (따로 설치할 필요 없음)
from pathlib import Path  # 파일 경로를 다루는 기본 도구

from rich.console import Console  # 색깔 있는 글자를 출력하는 도구 (uv add rich로 설치)
from rich.table import Table  # 표를 그리는 도구
from rich.text import Text  # 글자에 색을 입히는 도구

console = Console()  # 화면 출력을 담당하는 rich 객체

# 저장 파일 위치: main.py와 같은 폴더의 todos.json
TODO_FILE = Path(__file__).parent / "todos.json"


def load_todos():
    """todos.json 파일에서 할 일 목록을 불러옵니다.
    파일이 없으면 빈 목록을 돌려줍니다."""
    if not TODO_FILE.exists():
        return []

    # encoding="utf-8"은 한글이 깨지지 않게 해 줍니다.
    with open(TODO_FILE, encoding="utf-8") as file:
        return json.load(file)


def save_todos(todos):
    """할 일 목록을 todos.json 파일에 저장합니다."""
    with open(TODO_FILE, "w", encoding="utf-8") as file:
        # ensure_ascii=False: 한글을 그대로 저장 (안 쓰면 할 같은 글자로 바뀜)
        # indent=2: 사람이 읽기 쉽게 줄을 바꿔서 저장
        json.dump(todos, file, ensure_ascii=False, indent=2)


def show_menu():
    """메뉴를 화면에 보여 줍니다."""
    print()
    print("===== 할 일 관리 =====")
    print("1. 목록 보기")
    print("2. 추가")
    print("3. 완료")
    print("4. 삭제")
    print("5. 종료")
    print("6. 검색")


def show_todos(todos, title="할 일 목록", numbers=None):
    """할 일 목록을 번호와 함께 보여 줍니다.
    numbers를 주면 1, 2, 3… 대신 그 번호들을 보여 줍니다.
    (검색 결과에서 원래 목록의 번호를 그대로 보여 줄 때 씁니다.)"""
    if not todos:
        print("할 일이 없습니다.")
        return

    # 번호를 따로 주지 않았으면 1번부터 차례대로 붙입니다.
    if numbers is None:
        numbers = range(1, len(todos) + 1)

    # 표를 만들고 칸(열) 3개를 정합니다.
    table = Table(title=title)
    table.add_column("번호", justify="right")  # 숫자는 오른쪽 정렬
    table.add_column("상태", justify="center")  # 상태는 가운데 정렬
    table.add_column("할 일")

    # zip()은 번호 목록과 할 일 목록을 하나씩 짝지어 줍니다.
    for number, todo in zip(numbers, todos):
        # 완료했으면 초록색 "완료", 아직이면 기본 색 "미완료"
        if todo["완료"]:
            status = Text("완료", style="green")
        else:
            status = Text("미완료")

        # 제목을 Text로 감싸면 제목에 [ ] 같은 글자가 있어도
        # rich가 색깔 명령으로 착각하지 않고 그대로 보여 줍니다.
        table.add_row(str(number), status, Text(todo["제목"]))

    console.print(table)


def add_todo(todos):
    """새 할 일을 입력받아 목록에 추가합니다."""
    title = input("할 일 제목: ").strip()  # strip()은 앞뒤 공백을 지웁니다.
    if not title:
        print("제목이 비어 있어서 추가하지 않았습니다.")
        return

    todos.append({"제목": title, "완료": False})
    save_todos(todos)  # 바뀐 내용을 바로 파일에 저장
    print(f"'{title}'을(를) 추가했습니다.")


def choose_todo(todos, action):
    """할 일 번호를 입력받아 목록 안의 위치(0부터 시작)를 돌려줍니다.
    잘못 입력하면 None을 돌려줍니다."""
    if not todos:
        print("할 일이 없습니다.")
        return None

    show_todos(todos)
    answer = input(f"{action}할 번호: ").strip()

    # 숫자가 아닌 값을 입력한 경우
    if not answer.isdigit():
        print("숫자를 입력해 주세요.")
        return None

    number = int(answer)
    # 목록에 없는 번호를 입력한 경우
    if number < 1 or number > len(todos):
        print("없는 번호입니다.")
        return None

    # 화면의 번호는 1부터, 파이썬 목록의 위치는 0부터 시작하므로 1을 뺍니다.
    return number - 1


def complete_todo(todos):
    """고른 할 일을 완료로 표시합니다."""
    index = choose_todo(todos, "완료")
    if index is None:
        return

    todos[index]["완료"] = True
    save_todos(todos)  # 바뀐 내용을 바로 파일에 저장
    print(f"'{todos[index]['제목']}'을(를) 완료했습니다.")


def delete_todo(todos):
    """고른 할 일을 목록에서 지웁니다."""
    index = choose_todo(todos, "삭제")
    if index is None:
        return

    # pop()은 목록에서 꺼내면서 지우고, 꺼낸 값을 돌려줍니다.
    removed = todos.pop(index)
    save_todos(todos)  # 바뀐 내용을 바로 파일에 저장
    print(f"'{removed['제목']}'을(를) 삭제했습니다.")


def search_todos(todos):
    """검색어를 입력받아, 제목에 검색어가 들어간 할 일만 보여 줍니다."""
    keyword = input("검색어: ").strip()
    if not keyword:
        print("검색어가 비어 있어서 검색하지 않았습니다.")
        return

    # 찾은 할 일과 그 할 일의 원래 번호를 따로 모읍니다.
    # 원래 번호를 보여 줘야 완료·삭제할 때 같은 번호를 쓸 수 있습니다.
    found = []
    numbers = []
    for number, todo in enumerate(todos, 1):
        # lower()로 영어 대소문자를 구분하지 않고 찾습니다. (한글에는 영향 없음)
        if keyword.lower() in todo["제목"].lower():
            found.append(todo)
            numbers.append(number)

    if not found:
        print(f"'{keyword}'이(가) 들어간 할 일이 없습니다.")
        return

    # 검색어에 [ ] 같은 글자가 있어도 그대로 보이도록 Text로 감쌉니다.
    show_todos(found, title=Text(f"'{keyword}' 검색 결과"), numbers=numbers)


def main():
    todos = load_todos()  # 시작할 때 파일에서 할 일 목록을 불러옵니다.

    # 5번(종료)을 고를 때까지 계속 반복합니다.
    while True:
        show_menu()
        choice = input("메뉴 번호를 고르세요: ").strip()

        if choice == "1":
            show_todos(todos)
        elif choice == "2":
            add_todo(todos)
        elif choice == "3":
            complete_todo(todos)
        elif choice == "4":
            delete_todo(todos)
        elif choice == "5":
            print("프로그램을 종료합니다.")
            break  # 반복을 멈춥니다.
        elif choice == "6":
            search_todos(todos)
        else:
            print("1부터 6 사이의 번호를 입력해 주세요.")


# 이 파일을 직접 실행했을 때만 main()을 부릅니다.
if __name__ == "__main__":
    main()
