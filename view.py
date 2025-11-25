import flet as ft
from viewmodel import MainViewModel


class MainView(ft.Column):
    def __init__(self, page: ft.Page, view_model: MainViewModel):
        super().__init__()
        self.page = page
        self.vm = view_model
        self.expand = True

        # ViewModel 상태 이벤트 연결
        self.vm.bind(self.refresh_ui)

        # File Picker
        self.file_picker = ft.FilePicker(on_result=self.on_folder_result)
        self.page.overlay.append(self.file_picker)

        # Main UI
        self.status_text = ft.Text("폴더를 선택해주세요", size=16, color=ft.colors.GREY_500)

        self.main_content = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Icon(ft.icons.FOLDER_SPECIAL, size=80, color=ft.colors.BLUE_GREY_400),
                    ft.Text("MOBIS DB Manager", size=24, weight=ft.FontWeight.BOLD),

                    ft.Container(height=20),

                    ft.ElevatedButton(
                        "폴더 선택",
                        icon=ft.icons.FOLDER_OPEN,
                        on_click=lambda _: self.file_picker.get_directory_path()
                    ),

                    ft.Container(height=10),
                    self.status_text
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            expand=True,
            alignment=ft.alignment.center
        )

        # Loading Layer
        self.loading_text = ft.Text("처리 중...", color=ft.colors.WHITE)

        self.loading_overlay = ft.Container(
            content=ft.Column(
                controls=[
                    ft.ProgressRing(),
                    ft.Container(height=20),
                    self.loading_text
                ],
                alignment=ft.MainAxisAlignment.CENTER
            ),
            bgcolor=ft.colors.with_opacity(0.7, ft.colors.BLACK),
            alignment=ft.alignment.center,
            visible=False,
            expand=True
        )

        self.controls = [
            ft.Stack([
                self.main_content,
                self.loading_overlay
            ], expand=True)
        ]

    def on_folder_result(self, e: ft.FilePickerResultEvent):
        if e.path:
            self.vm.process_folder_selection(e.path)

    def refresh_ui(self):
        """ViewModel 상태에 따라 UI 갱신"""

        # 로딩 상태
        self.loading_overlay.visible = self.vm.is_loading
        self.loading_text.value = self.vm.loading_message

        # Status 텍스트
        if self.vm.status_message:
            self.status_text.value = self.vm.status_message

        # 에러 발생 시
        if self.vm.error_message:
            dlg = ft.AlertDialog(
                title=ft.Text("오류"),
                content=ft.Text(self.vm.error_message),
                actions=[ft.TextButton("확인", on_click=lambda _: self.page.close(dlg))]
            )
            self.page.open(dlg)
            self.vm.error_message = None  # 처리 후 초기화

        # 성공 시
        if self.vm.success_message:
            dlg = ft.AlertDialog(
                title=ft.Text("성공"),
                content=ft.Text(self.vm.success_message),
                actions=[ft.TextButton("확인", on_click=lambda _: self.page.close(dlg))]
            )
            self.page.open(dlg)
            self.vm.success_message = None

        self.page.update()
