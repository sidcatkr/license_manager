"""license_manager의 핵심 도메인 모델.

라이선스 한 개를 표현하는 License 클래스와, 사용자 답변으로 라이선스
순위를 매기는 recommend() 함수를 담는다.
"""


class License:
    """오픈소스 라이선스 한 개와 그 특성 태그를 표현한다.

    :ivar spdx_id: SPDX 식별자 (예: "MIT").
    :ivar name: 사람이 읽는 라이선스 이름.
    :ivar permissions: 허용되는 행동 태그 목록.
    :ivar conditions: 지켜야 하는 의무 태그 목록.
    :ivar limitations: 보장하지 않는 항목 태그 목록.
    """

    family = "license"  # 계열 이름 (자식 클래스에서 다시 지정)

    def __init__(self, spdx_id, name, permissions, conditions,
                 limitations, body_template):
        """라이선스 정보를 저장한다.

        :param spdx_id: SPDX 식별자.
        :param name: 라이선스 이름.
        :param permissions: 허용 태그 목록.
        :param conditions: 의무 태그 목록.
        :param limitations: 비보장 태그 목록.
        :param body_template: {holder}/{year}가 들어간 라이선스 원문.
        """
        self.spdx_id = spdx_id          # 라이선스 식별자
        self.name = name                # 표시 이름
        self.permissions = permissions  # 할 수 있는 것
        self.conditions = conditions    # 지켜야 하는것
        self.limitations = limitations  # 보장되지 않는 것
        self._body_template = body_template  # 원문 (render에서만 사용)

    def summary(self):
        """라이선스 태그를 보기 좋은 문자열로 정리한다.

        :return: 권한/조건/제한을 담은 여러 줄 문자열.
        """
        # 그룹마다 한 줄씩 만들어 합친다
        lines = [
            f"{self.name} ({self.spdx_id})",
            self._format_tags("Permissions", self.permissions),
            self._format_tags("Conditions", self.conditions),
            self._format_tags("Limitations", self.limitations),
        ]
        return "\n".join(lines)

    def render(self, holder, year):
        """저작권자 정보를 채운 최종 라이선스 본문을 만든다.

        :param holder: 저작권자 이름 (문자열이어야 함).
        :param year: 저작권 연도 (None 불가).
        :return: 빈칸이 채워진 라이선스 본문.
        :raises TypeError: holder가 문자열이 아니거나 year가 None일 때.
        """
        # 올바른 입력일 때만 진행하고, 아니면 예외를 던진다
        if type(holder) is str and year is not None:
            return self._fill_placeholders(holder, year)
        raise TypeError("holder는 문자열, year는 None이 아니어야 합니다")

    def _format_tags(self, label, tags):
        """태그 그룹 하나를 읽기 좋은 한 줄로 만든다 (내부용).

        :param label: 그룹 이름.
        :param tags: 태그 문자열 목록.
        :return: "  라벨: a, b, c" 형태의 한 줄.
        """
        joined = ", ".join(tags) if tags else "none"  # 비면 none 으로
        return f"  {label}: {joined}"

    def _fill_placeholders(self, holder, year):
        """원문의 {holder}/{year} 자리를 실제 값으로 바꾼다 (내부용).

        :param holder: 저작권자 이름.
        :param year: 저작권 연도.
        :return: 값이 채워진 본문.
        """
        text = self._body_template
        text = text.replace("{holder}", holder)  # 저작권자 채우기
        text = text.replace("{year}", year)      # 연도 채우기
        return text
