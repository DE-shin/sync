import flet as ft
from model import MobisModel
import asyncio


class MobisViewModel:
    def __init__(self, page: ft.Page):
        self.page = page
        self.model = MobisModel()

        # View의 상태를 제어하기 위한 콜백 함수들 (View에서 주입받음)
        self.set_loading_state = None
        self.show_error_dialog = None
        self.update_status_text = None

    async def process_selected_folder(self, folder_path: str):
        """
        전체 로직 흐름을 제어하는 메인 함수
        1. 폴더 확인 -> 2. 엑셀 읽기 -> 3. DB 검증
        """
        if not folder_path:
            return

        # 1. 로딩 시작 (폴더 확인 중)
        self.set_loading_state(True, "폴더 구조 확인 중...")

        # UI 렌더링을 위해 잠시 대기 (Flet 특성상 필요할 수 있음)
        await asyncio.sleep(0.5)

        # [Step 1] 폴더 경로 체크
        success, msg = self.model.check_folder_path(folder_path)
        if not success:
            self.set_loading_state(False)
            self.show_error_dialog("폴더 오류", msg)
            return

        # 2. 로딩 상태 변경 (엑셀 읽는 중)
        self.update_status_text("MOBIS Library 읽는 중...")
        await asyncio.sleep(0.5)  # 연출용 딜레이

        # [Step 2] 엑셀 읽기
        excel_path = f"{folder_path}/MOBIS_Library.xlsx"
        success, result = self.model.read_excel(excel_path)

        if not success:
            self.set_loading_state(False)
            self.show_error_dialog("엑셀 로드 오류", result)  # result에 에러메시지가 들어있음
            return

        dfs = result  # 성공 시 result는 dfs 딕셔너리

        # 3. 로딩 상태 변경 (DB 검증 중)
        self.update_status_text("DB 무결성 검증 중...")
        await asyncio.sleep(0.5)

        # [Step 3] DB 데이터 검증
        success, msg = self.model.check_MOBIS_DB(dfs, folder_path)

        if not success:
            self.set_loading_state(False)
            self.show_error_dialog("DB 검증 오류", msg)
            return

        # 모든 과정 성공
        self.set_loading_state(False)
        self.page.snack_bar = ft.SnackBar(ft.Text("모든 검증이 완료되었습니다!"), open=True)
        self.page.update()