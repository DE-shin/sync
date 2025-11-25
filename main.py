import flet as ft
from view import MainView
from viewmodel import MainViewModel


def main(page: ft.Page):
    page.title = "MOBIS DB Manager"
    page.window.width = 400
    page.window.height = 500
    page.window.resizable = False
    page.theme_mode = ft.ThemeMode.LIGHT

    vm = MainViewModel()
    view = MainView(page, vm)

    page.add(view)


if __name__ == "__main__":
    ft.app(target=main)
