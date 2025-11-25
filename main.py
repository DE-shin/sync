import flet as ft
from view import MobisView


def main(page: ft.Page):
    # Window 설정
    page.title = "MOBIS DB Manager"
    page.window_width = 450
    page.window_height = 600
    page.window_resizable = False  # 작은 메인창 유지
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.LIGHT

    # View 인스턴스 생성 및 추가
    app_view = MobisView(page)
    page.add(app_view)


if __name__ == "__main__":
    ft.app(target=main)