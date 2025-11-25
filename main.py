import flet as ft
from view import MainView
from viewmodel import MainViewModel


def main(page: ft.Page):
    # 1. Window 설정
    page.title = "MOBIS DB Manager"
    page.window.width = 400
    page.window.height = 500
    page.window.resizable = False  # 작은 메인창 고정
    page.theme_mode = ft.ThemeMode.LIGHT
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # 2. MVVM 인스턴스 생성 및 연결
    view_model = MainViewModel()
    main_view = MainView(page, view_model)

    # 3. Page에 View 추가
    page.add(main_view)


if __name__ == "__main__":
    ft.app(target=main)