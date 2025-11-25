import pandas as pd
from dataclasses import dataclass
from typing import Any, Dict


@dataclass
class ServiceResult:
    success: bool
    message: str = ""
    data: Any = None


class MobisModel:
    """
    UI와 완전히 분리된 순수 비즈니스 로직
    """

    def check_folder_path(self, path: str) -> ServiceResult:
        # TODO: 실제 폴더 검증 로직 작성
        if not path:
            return ServiceResult(False, "폴더 경로가 비어 있습니다.")

        return ServiceResult(True, "폴더 검증 완료", data=path)

    def read_excel(self, path: str) -> ServiceResult:
        # TODO: 실제 엑셀 로딩 로직 작성
        dummy_dfs = {
            "Capacitors": pd.DataFrame(),
            "Inductors": pd.DataFrame()
        }
        return ServiceResult(True, "엑셀 로드 완료", data=dummy_dfs)

    def check_mobis_db(self, dfs: Dict[str, pd.DataFrame]) -> ServiceResult:
        # TODO: DB 무결성 검사 로직
        if not dfs:
            return ServiceResult(False, "엑셀 데이터가 없습니다.")

        return ServiceResult(True, "DB 데이터 무결성 확인 완료")
