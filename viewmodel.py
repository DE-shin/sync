import flet as ft
from model import MobisModel


class MainViewModel:
    def __init__(self):
        self.model = MobisModel()
        # View의 콜백 함수들을 저장할 변수
        self.set_loading: callable = None
        self.show_error: callable = None
        self.show_success: callable = None
        self.update_status: callable = None
        self.selected_path: str = None

    def bind(self, set_loading, show_error, show_success, update_status):
        """View의 함수들을 VM에 연결"""
        self.set_loading = set_loading
        self.show_error = show_error
        self.show_success = show_success
        self.update_status = update_status

    def process_folder_selection(self, path: str):
        """
        전체 로직 흐름 제어:
        폴더체크 -> 엑셀읽기 -> DB체크 순차 실행
        """
        if not path:
            return

        self.selected_path = path
        self.set_loading(True, "폴더 무결성 확인 중...")

        try:
            # 1. 폴더 검사
            res_folder = self.model.check_folder_path(path)
            if not res_folder.success:
                self.set_loading(False)
                self.show_error("폴더 오류", res_folder.message)
                return

            # 2. 엑셀 읽기
            self.update_status("MOBIS 라이브러리 읽는 중...")
            res_excel = self.model.read_excel(path)
            if not res_excel.success:
                self.set_loading(False)
                self.show_error("엑셀 오류", res_excel.message)
                return

            # 3. DB 내용 검사
            self.update_status("DB 데이터 검증 중...")
            res_db = self.model.check_mobis_db(res_excel.data)
            if not res_db.success:
                self.set_loading(False)
                self.show_error("데이터 오류", res_db.message)
                return

            # 모든 과정 성공
            self.set_loading(False)
            self.show_success("성공", "모든 검사가 완료되었습니다. DB가 정상입니다.")

        except Exception as e:
            self.set_loading(False)
            self.show_error("치명적 오류", str(e))