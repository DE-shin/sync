from model import MobisModel


class MainViewModel:
    def __init__(self):
        self.model = MobisModel()

        # 상태 (View가 관찰)
        self.is_loading = False
        self.loading_message = ""
        self.status_message = ""
        self.error_message = None
        self.success_message = None

        # View가 등록하는 상태 변경 콜백
        self.on_state_changed = None

    def bind(self, on_state_changed):
        """
        View에서 상태 변경 감지용 콜백 등록
        """
        self.on_state_changed = on_state_changed

    def notify(self):
        """상태 변경 시 View에 알림"""
        if self.on_state_changed:
            self.on_state_changed()

    def process_folder_selection(self, path: str):
        if not path:
            return

        self._set_loading(True, "폴더 무결성 확인 중...")

        # 1. 폴더 검사
        res_folder = self.model.check_folder_path(path)
        if not res_folder.success:
            self._set_error(res_folder.message)
            return

        # 2. 엑셀 읽기
        self._update_loading_text("MOBIS 라이브러리 읽는 중...")
        res_excel = self.model.read_excel(path)
        if not res_excel.success:
            self._set_error(res_excel.message)
            return

        # 3. DB 검사
        self._update_loading_text("DB 데이터 검증 중...")
        res_db = self.model.check_mobis_db(res_excel.data)
        if not res_db.success:
            self._set_error(res_db.message)
            return

        # 성공
        self._set_success("모든 검사가 완료되었습니다. DB가 정상입니다.")

    # 내부 상태 제어 함수들

    def _set_loading(self, is_loading: bool, message: str):
        self.is_loading = is_loading
        self.loading_message = message
        self.notify()

    def _update_loading_text(self, message: str):
        self.loading_message = message
        self.notify()

    def _set_error(self, message: str):
        self.is_loading = False
        self.error_message = message
        self.notify()

    def _set_success(self, message: str):
        self.is_loading = False
        self.success_message = message
        self.notify()
