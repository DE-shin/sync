import flet as ft
from viewmodel import MainViewModel


class MainView(ft.Column):
    def __init__(self, page: ft.Page, view_model: MainViewModel):
        super().__init__()
        self.page = page
        self.vm = view_model
        self.expand = True

        # VM에 UI 제어 함수들 연결 (Binding)
        self.vm.bind(
            set_loading=self.set_loading_state,
            show_error=self.show_error_dialog,
            show_success=self.show_success_dialog,
            update_status=self.update_loading_text
        )

        # --- UI Components ---

        # 1. File Picker (화면에 보이지 않음, 기능만 존재)
        self.file_picker = ft.FilePicker(on_result=self.on_folder_result)
        self.page.overlay.append(self.file_picker)

        # 2. Main Content (중앙 정렬)
        self.status_text = ft.Text("폴더를 선택해주세요", size=16, color=ft.colors.GREY_500)

        self.main_content = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Icon(ft.icons.FOLDER_SPECIAL, size=80, color=ft.colors.BLUE_GREY_400),
                    ft.Text("MOBIS DB Manager", size=24, weight=ft.FontWeight.BOLD),
                    ft.Container(height=20),  # Spacer
                    ft.ElevatedButton(
                        "폴더 선택",
                        icon=ft.icons.FOLDER_OPEN,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8), padding=20),
                        on_click=lambda _: self.file_picker.get_directory_path()
                    ),
                    ft.Container(height=10),
                    self.status_text
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            alignment=ft.alignment.center,
            expand=True
        )

        # 3. Loading Overlay (평소엔 숨김, 전체 화면 덮음)
        self.loading_text = ft.Text("처리 중...", color=ft.colors.WHITE, size=16, weight=ft.FontWeight.BOLD)
        self.loading_overlay = ft.Container(
            content=ft.Column(
                controls=[
                    ft.ProgressRing(width=50, height=50, stroke_width=4, color=ft.colors.WHITE),
                    ft.Container(height=20),
                    self.loading_text
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            ),
            bgcolor=ft.colors.with_opacity(0.7, ft.colors.BLACK),  # 반투명 검정 배경
            alignment=ft.alignment.center,
            visible=False,  # 기본값 숨김
            expand=True,
        )

        # Stack으로 겹치기 (Main 위에 Loading)
        self.controls = [
            ft.Stack(
                controls=[
                    self.main_content,
                    self.loading_overlay
                ],
                expand=True
            )
        ]

    def on_folder_result(self, e: ft.FilePickerResultEvent):
        if e.path:
            # VM에게 경로 전달하여 로직 시작
            self.vm.process_folder_selection(e.path)

    # --- VM에서 호출하는 콜백 함수들 ---

    def set_loading_state(self, is_loading: bool, text: str = "로딩 중..."):
        self.loading_overlay.visible = is_loading
        self.loading_text.value = text
        self.page.update()

    def update_loading_text(self, text: str):
        self.loading_text.value = text
        self.loading_overlay.update()

    def show_error_dialog(self, title: str, message: str):
        # 세련된 AlertDialog (SnackBar 대신 사용)
        dlg = ft.AlertDialog(
            title=ft.Text(title, color=ft.colors.RED),
            content=ft.Text(message),
            actions=[
                ft.TextButton("확인", on_click=lambda e: self.page.close(dlg))
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self.page.open(dlg)

    def show_success_dialog(self, title: str, message: str):
        dlg = ft.AlertDialog(
            title=ft.Text(title, color=ft.colors.GREEN),
            content=ft.Text(message),
            actions=[
                ft.TextButton("확인", on_click=lambda e: self.page.close(dlg))
            ],
        )
        self.page.open(dlg)