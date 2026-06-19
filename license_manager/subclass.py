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

    def score(self, answers):
        """허용형 점수: 단순함/상업적 이용을 선호하면 가점한다.

        :param answers: 질문 키 -> 불리언 답변 딕셔너리.
        :return: 기본 점수에 허용형 가점을 더한 값.
        """
        score = super().score(answers)  # 부모의 기본 점수에서 시작
        # 단순함이나 상업적 이용을 원하면 허용형이 잘 맞는다
        if answers.get("wants_simple") or answers.get("allow_commercial"):
            score += 2
        # 특허 허여가 필요하고 그걸 제공하면 +1
        if answers.get("needs_patent_grant") and self.patent_grant:
            score += 1
        return score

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

    def score(self, answers):
        """카피레프트 점수: 파생물 공개를 원하면 가점한다.

        :param answers: 질문 키 -> 불리언 답변 딕셔너리.
        :return: 기본 점수에 카피레프트 가점을 더한 값.
        """
        score = super().score(answers)  # 부모의 기본 점수에서 시작
        # 수정본을 공개해야 하면 카피레프트가 잘 맞는다
        if answers.get("share_changes"):
            score += 2
        # 네트워크 서비스면 AGPL(network 범위)에 +1
        if (answers.get("is_network_service")
                and self.copyleft_scope == "network"):
            score += 1
        # GPL 계열은 모두 특허 허여를 제공한다
        if answers.get("needs_patent_grant"):
            score += 1
        return score

    def recommended_for(self):
        """카피레프트 라이선스가 어울리는 상황을 알려준다.

        :return: 짧은 추천 설명 문자열.
        """
        return "projects that want improvements shared back with users"
