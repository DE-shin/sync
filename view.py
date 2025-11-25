import flet as ft
from viewmodel import MobisViewModel


class MobisView(ft.UserControl):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.view_model = MobisViewModel(page)

        # ViewModel에 UI 제어 함수 연결
        self.view_model.set_loading_state = self.set_loading
        self.view_model.show_error_dialog = self.show_error
        self.view_model.update_status_text = self.update_loading_text

        # File Picker 설정
        self.file_picker = ft.FilePicker(on_result=self.on_folder_result)
        self.page.overlay.append(self.file_picker)

    def build(self):
        # 1. 메인 콘텐츠 (중앙 아이콘, 버튼)
        self.icon_image = ft.Icon(ft.icons.STORAGE_ROUNDED, size=80, color=ft.colors.BLUE_GREY_400)
        self.status_label = ft.Text("MOBIS DB Manager", size=24, weight=ft.FontWeight.BOLD)

        self.select_btn = ft.ElevatedButton(
            "폴더 선택 (DB 경로)",
            icon=ft.icons.FOLDER_OPEN,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10), padding=20),
            on_click=lambda _: self.file_picker.get_directory_path()
        )

        main_column = ft.Column(
            [
                ft.Container(height=20),
                self.icon_image,
                ft.Container(height=20),
                self.status_label,
                ft.Container(height=40),
                self.select_btn,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

        # 2. 로딩 오버레이 (평소에는 hidden)
        self.loading_text = ft.Text("처리 중...", size=16, color=ft.colors.WHITE)
        self.loading_container = ft.Container(
            content=ft.Column(
                [
                    ft.ProgressRing(width=50, height=50, stroke_width=4, color=ft.colors.WHITE),
                    ft.Container(height=20),
                    self.loading_text
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            ),
            bgcolor=ft.colors.with_opacity(0.8, ft.colors.BLACK),  # 반투명 검정 배경
            alignment=ft.alignment.center,
            visible=False,  # 초기엔 안보임
            expand=True,
        )

        # 3. Stack으로 겹치기 (Layer 1: Main, Layer 2: Loading)
        return ft.Stack(
            [
                ft.Container(content=main_column, alignment=ft.alignment.center, expand=True),
                self.loading_container
            ],
            expand=True
        )

    # --- Event Handlers & UI Updaters ---

    def on_folder_result(self, e: ft.FilePickerResultEvent):
        """폴더 선택 완료 시 호출"""
        if e.path:
            # ViewModel의 메인 로직 실행 (비동기)
            self.page.run_task(self.view_model.process_selected_folder, e.path)

    def set_loading(self, is_loading: bool, message: str = ""):
        """로딩 화면 켜기/끄기"""
        self.loading_container.visible = is_loading
        if message:
            self.loading_text.value = message
        self.update()

    def update_loading_text(self, message: str):
        """로딩 중 텍스트만 변경"""
        self.loading_text.value = message
        self.update()

    def show_error(self, title: str, message: str):
        """임팩트 있는 에러 팝업 표시"""

        def close_dlg(e):
            self.dlg.open = False
            self.page.update()

        self.dlg = ft.AlertDialog(
            modal=True,
            title=ft.Text(title, color=ft.colors.RED_ACCENT, weight=ft.FontWeight.BOLD),
            content=ft.Row(
                [
                    ft.Icon(ft.icons.WARNING_AMBER_ROUNDED, color=ft.colors.RED, size=40),
                    ft.Container(width=10),
                    ft.Text(message, expand=True, size=16),
                ],
                vertical_alignment=ft.CrossAxisAlignment.START
            ),
            actions=[
                ft.TextButton("확인", on_click=close_dlg),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self.page.dialog = self.dlg
        self.dlg.open = True
        self.page.update()