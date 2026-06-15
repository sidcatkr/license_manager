"""라이선스 계열별 자식 클래스.

PermissiveLicense와 CopyleftLicense는 License를 상속하고, super()로
부모를 재사용하면서 계열을 구분하는 속성 하나씩만 더 가진다.
"""

from license_manager.core import License


class PermissiveLicense(License):
    """MIT, BSD, Apache-2.0 같은 허용형(permissive) 라이선스.

    :ivar patent_grant: 특허 사용권을 명시적으로 주는지 여부.
    """

    family = "permissive"

    def __init__(self, spdx_id, name, permissions, conditions,
                 limitations, body_template, patent_grant=False):
        """허용형 라이선스를 만든다.

        :param patent_grant: 특허 허여가 있으면 True.
        """
        # 공통 정보는 부모 생성자에 그대로 맡긴다
        super().__init__(spdx_id, name, permissions, conditions,
                         limitations, body_template)
        self.patent_grant = patent_grant  # 허용형만 갖는 추가 속셩

    def summary(self):
        """부모 요약에 허용형 표시를 한 줄 덧붙인다.

        :return: 여러 줄 요약 문자열.
        """
        base = super().summary()  # 부모 요약을 그대로 재사용
        patent = "yes" if self.patent_grant else "no"  # 특허 여부 표시
        return f"{base}\n  Family: permissive (patent grant: {patent})"

    def recommended_for(self):
        """허용형 라이선스가 어울리는 상황을 알려준다.

        :return: 짧은 추천 설명 문자열.
        """
        return "libraries and projects that want maximum adoption"


class CopyleftLicense(License):
    """GPL, LGPL, MPL, AGPL 같은 카피레프트(copyleft) 라이선스.

    :ivar copyleft_scope: "weak", "strong", "network" 중 하나.
    """

    family = "copyleft"

    def __init__(self, spdx_id, name, permissions, conditions,
                 limitations, body_template, copyleft_scope="strong"):
        """카피레프트 라이선스를 만든다.

        :param copyleft_scope: 공유(share-alike) 의무의 강도.
        """
        # 공통 정보는 부모 생성자에 그대로 맡긴다
        super().__init__(spdx_id, name, permissions, conditions,
                         limitations, body_template)
        self.copyleft_scope = copyleft_scope  # 카피레프트만 갖는 추가 속성

    def summary(self):
        """부모 요약에 카피레프트 표시를 한 줄 덧붙인다.

        :return: 여러 줄 요약 문자열.
        """
        base = super().summary()  # 부모 요약을 그대로 재사용
        return f"{base}\n  Family: copyleft (scope: {self.copyleft_scope})"

    def recommended_for(self):
        """카피레프트 라이선스가 어울리는 상황을 알려준다.

        :return: 짧은 추천 설명 문자열.
        """
        return "projects that want improvements shared back with users"
